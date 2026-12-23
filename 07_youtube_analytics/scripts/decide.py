#!/usr/bin/env python3
"""
Phase 1 Decision Engine for Elora (@eliora-h2z)

Reads:
- 07_youtube_analytics/config/settings.json
- 07_youtube_analytics/data/videos.json
- 07_youtube_analytics/data/analytics.db
- 07_youtube_analytics/data/studio_manual.csv (optional Studio-only Viewed% / CTR)

Outputs:
- 07_youtube_analytics/reports/next_video.md

Strict Rules:
- Never treat engagedViews / views as Viewed-vs-Swiped-Away.
- Mark missing Studio-only metrics as "Studio only — unavailable" (never guess).
- Below min_engaged_views_for_signal (default 100): emit LOW_SAMPLE (log only, block LEARNING_MEMORY writes).
- Do not claim QA-to-retention causality until >= min_shorts_for_qa_correlation (30) comparable Shorts exist.
"""

from __future__ import annotations

import csv
import datetime as dt
import json
import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Optional

ANALYTICS_DIR = Path(__file__).resolve().parents[1]
CONFIG_PATH = ANALYTICS_DIR / "config" / "settings.json"
VIDEOS_PATH = ANALYTICS_DIR / "data" / "videos.json"
DB_PATH = ANALYTICS_DIR / "data" / "analytics.db"
MANUAL_CSV_PATH = ANALYTICS_DIR / "data" / "studio_manual.csv"
REPORT_PATH = ANALYTICS_DIR / "reports" / "next_video.md"


def load_settings() -> Dict[str, Any]:
    return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))


def load_videos() -> List[Dict[str, Any]]:
    if not VIDEOS_PATH.exists():
        return []
    return json.loads(VIDEOS_PATH.read_text(encoding="utf-8")).get("videos", [])


def load_manual_studio() -> Dict[str, Dict[str, str]]:
    out: Dict[str, Dict[str, str]] = {}
    if not MANUAL_CSV_PATH.exists():
        return out
    with open(MANUAL_CSV_PATH, "r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            vid = (row.get("video_id") or "").strip()
            if vid:
                out[vid] = row
    return out


def find_biggest_retention_cliff(
    conn: sqlite3.Connection, video_id: str, checkpoint: str, cliff_threshold_pct: float
) -> Optional[str]:
    rows = conn.execute(
        """
        SELECT elapsed_ratio, audience_watch_ratio
        FROM retention_curves
        WHERE video_id = ? AND checkpoint = ?
        ORDER BY elapsed_ratio ASC
        """,
        (video_id, checkpoint),
    ).fetchall()
    if len(rows) < 2:
        return None

    max_drop = 0.0
    max_at = 0.0
    for i in range(1, len(rows)):
        prev_r = rows[i - 1][1]
        curr_r = rows[i][1]
        if prev_r is None or curr_r is None:
            continue
        drop_pct = (prev_r - curr_r) * 100.0
        if drop_pct > max_drop:
            max_drop = drop_pct
            max_at = rows[i][0] * 100.0

    if max_drop >= cliff_threshold_pct:
        return f"-{max_drop:.1f}% drop around {max_at:.0f}% elapsed"
    return None


def main() -> None:
    settings = load_settings()
    videos = load_videos()
    manual = load_manual_studio()
    thresholds = settings["thresholds"]
    min_engaged = int(thresholds["min_engaged_views_for_signal"])
    target_apv = float(thresholds["target_avg_view_pct"])
    cliff_pct = float(thresholds["retention_cliff_drop_pct"])
    min_qa_n = int(thresholds["min_shorts_for_qa_correlation"])

    now_str = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines: List[str] = [
        f"# Next Video Analytics Brief — Elora (`{settings['channel_handle']}`)",
        "",
        f"_Generated: {now_str} · Phase 1 (Own Channel Only) · Signal Guard: `>= {min_engaged}` engagedViews_",
        "",
    ]

    if not videos or not DB_PATH.exists():
        lines.extend(
            [
                f"- **Registered Videos:** `{len(videos)}`",
                "- **Decision Status:** `NO_DATA_YET` — Publish **Video 01 (GPT-Ada)**, register its `video_id` via `own_report.py --register`, and let `72h / 7d / 28d` checkpoints collect automatically.",
                "- **Studio-Only Metrics (`Viewed vs. Swiped Away`, `CTR`):** `Studio only — unavailable` until entered in `07_youtube_analytics/data/studio_manual.csv`.",
                "- **Action for Next Short:** Focus on shipping consistently and testing one variable at a time (primarily the `0–2s` visual hook).",
            ]
        )
        REPORT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"REPORT_WRITTEN: {REPORT_PATH} (NO_DATA_YET)")
        return

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    # Latest snapshot per video
    snaps = conn.execute(
        """
        SELECT s.*
        FROM snapshots s
        INNER JOIN (
            SELECT video_id, MAX(fetched_at) AS max_fetched
            FROM snapshots
            GROUP BY video_id
        ) latest ON s.video_id = latest.video_id AND s.fetched_at = latest.max_fetched
        ORDER BY s.fetched_at DESC
        """
    ).fetchall()

    video_map = {v["video_id"]: v for v in videos}
    qualifying_count = sum(1 for s in snaps if (s["engaged_views"] or 0) >= min_engaged)

    lines.append(f"- **Registered Videos:** `{len(videos)}` · **Snapshots Logged:** `{len(snaps)}` · **Signal-Qualified (`>= {min_engaged}` engagedViews):** `{qualifying_count}`")
    lines.append(
        f"- **QA Correlation Readiness (Phase 3):** `{qualifying_count} / {min_qa_n}` comparable Shorts "
        f"({'READY FOR HYPOTHESIS CHECK' if qualifying_count >= min_qa_n else 'NOT READY — do not infer QA causality yet'})"
    )
    lines.append("")

    if not snaps:
        lines.append("No `72h / 7d / 28d` snapshots fetched yet (Analytics API lags 48–72h). Check again at Stage 0 once 72h elapses.")
    else:
        lines.append("## Latest Own-Channel Snapshots")
        lines.append("")
        lines.append("| Video | Checkpoint | Engaged Views | Avg % Viewed | Subs (+/-) | Shares | Viewed % (Studio) | Status & Signal |")
        lines.append("|---|---|---|---|---|---|---|---|")

        actions: List[str] = []
        for s in snaps:
            vid = s["video_id"]
            meta = video_map.get(vid, {})
            slug = meta.get("slug", vid)
            engaged = s["engaged_views"]
            apv = s["average_view_percentage"]
            subs_g = s["subscribers_gained"] or 0
            subs_l = s["subscribers_lost"] or 0
            shares = s["shares"] or 0

            man = manual.get(vid, {})
            viewed_str = f"{man['viewed_pct']}%" if man.get("viewed_pct") else "Studio only — unavailable"
            cliff = find_biggest_retention_cliff(conn, vid, s["checkpoint"], cliff_pct)

            if engaged is None or engaged < min_engaged:
                status = f"`LOW_SAMPLE` (<{min_engaged}; log only)"
            else:
                notes = []
                if apv is not None and apv < target_apv:
                    notes.append(f"APV {apv:.1f}% < {target_apv:.0f}% (tighten middle)")
                if cliff:
                    notes.append(cliff)
                status = "`SIGNAL`: " + ("; ".join(notes) if notes else "Healthy retention")
                if notes:
                    actions.append(f"**{slug}** (`{vid}`): " + "; ".join(notes))

            apv_str = f"{apv:.1f}%" if apv is not None else "unavailable"
            eng_str = str(engaged) if engaged is not None else "unavailable"
            lines.append(
                f"| `{slug}` | `{s['checkpoint']}` | {eng_str} | {apv_str} | +{subs_g}/-{subs_l} | {shares} | {viewed_str} | {status} |"
            )

        lines.append("")
        lines.append("## Next-Video Decision")
        if actions:
            lines.append("- **One Concrete Test (from `SIGNAL` videos):** " + actions[0])
            lines.append("- **Learning Memory Gate:** Promote to `01_channel_brand/LEARNING_MEMORY.md` ONLY if the same root cause repeats across multiple signal-qualified Shorts.")
        else:
            lines.append(
                f"- **Log Only (`LOW_SAMPLE`):** All current videos are below `{min_engaged}` `engagedViews` (or have healthy retention). "
                "Do **not** edit `LEARNING_MEMORY.md` yet—keep publishing consistently and test one `0–2s` hook variable at a time."
            )

    conn.close()
    REPORT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"REPORT_WRITTEN: {REPORT_PATH} (snaps={len(snaps) if DB_PATH.exists() else 0})")


if __name__ == "__main__":
    main()
