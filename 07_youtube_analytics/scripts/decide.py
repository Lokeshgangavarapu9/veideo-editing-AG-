#!/usr/bin/env python3
"""
Unified Decision Engine (Phases 1–3) for Elora (@eliora-h2z)

Reads:
- 07_youtube_analytics/config/settings.json
- 07_youtube_analytics/data/videos.json
- 07_youtube_analytics/data/analytics.db
- 07_youtube_analytics/data/studio_manual.csv (optional Studio-only Viewed% / CTR)
- 07_youtube_analytics/data/experiments.json (Phase 3 active single-variable A/B test)
- 07_youtube_analytics/reports/benchmarks.md (Phase 2 ephemeral live benchmark snapshot, if present)

Outputs:
- 07_youtube_analytics/reports/next_video.md (single Stage 0 pre-flight brief for Antigravity)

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
EXPERIMENTS_PATH = ANALYTICS_DIR / "data" / "experiments.json"
DB_PATH = ANALYTICS_DIR / "data" / "analytics.db"
MANUAL_CSV_PATH = ANALYTICS_DIR / "data" / "studio_manual.csv"
BENCHMARKS_REPORT_PATH = ANALYTICS_DIR / "reports" / "benchmarks.md"
EXPERIMENTS_REPORT_PATH = ANALYTICS_DIR / "reports" / "experiments.md"
REPORT_PATH = ANALYTICS_DIR / "reports" / "next_video.md"


def load_settings() -> Dict[str, Any]:
    return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))


def load_videos() -> List[Dict[str, Any]]:
    if not VIDEOS_PATH.exists():
        return []
    return json.loads(VIDEOS_PATH.read_text(encoding="utf-8")).get("videos", [])


def load_experiments() -> List[Dict[str, Any]]:
    if not EXPERIMENTS_PATH.exists():
        return []
    return json.loads(EXPERIMENTS_PATH.read_text(encoding="utf-8")).get("experiments", [])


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


def read_benchmark_takeaways() -> List[str]:
    if not BENCHMARKS_REPORT_PATH.exists():
        return []
    text = BENCHMARKS_REPORT_PATH.read_text(encoding="utf-8")
    marker = "## 5. Structural Comparison Takeaways for Stage 1 Research"
    idx = text.find(marker)
    if idx == -1:
        return []
    section = text[idx + len(marker) :].strip().splitlines()
    return [line.strip() for line in section if line.strip().startswith("- ")][:3]


def main() -> None:
    settings = load_settings()
    videos = load_videos()
    experiments = load_experiments()
    manual = load_manual_studio()
    thresholds = settings["thresholds"]
    min_engaged = int(thresholds["min_engaged_views_for_signal"])
    target_apv = float(thresholds["target_avg_view_pct"])
    cliff_pct = float(thresholds["retention_cliff_drop_pct"])
    min_qa_n = int(thresholds["min_shorts_for_qa_correlation"])
    py_cmd = settings.get("python_cmd", "py -3.11")

    now_str = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines: List[str] = [
        f"# Next Video Analytics Brief — Elora (`{settings['channel_handle']}`)",
        "",
        f"_Generated: {now_str} · Phases 1–3 Active · Signal Guard: `>= {min_engaged}` engagedViews_",
        "",
    ]

    snaps: List[Any] = []
    conn: Optional[sqlite3.Connection] = None
    if videos and DB_PATH.exists():
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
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

    lines.append(
        f"- **Registered Shorts:** `{len(videos)}` · **Snapshots Logged:** `{len(snaps)}` · "
        f"**Signal-Qualified (`>= {min_engaged}` engagedViews):** `{qualifying_count}`"
    )
    lines.append(
        f"- **QA Correlation Readiness (Phase 3):** `{qualifying_count} / {min_qa_n}` comparable Shorts "
        f"({'READY FOR HYPOTHESIS CHECK' if qualifying_count >= min_qa_n else 'LOCKED — do not infer QA causality yet'})"
    )
    lines.append(
        f"- **YPP Monetization Scope:** `{'ENABLED' if settings.get('monetary_enabled') else 'DISABLED (until YPP approved)'}`"
    )
    lines.append("")

    # Section 1: Phase 1 Own-Channel Snapshots
    lines.append("## 1. Phase 1 — Own-Channel Retention & Snapshots")
    lines.append("")
    actions: List[str] = []
    if not videos:
        lines.append(
            f"- **Decision Status:** `NO_DATA_YET` — Run `{py_cmd} 07_youtube_analytics/scripts/own_report.py --sync-channel` "
            "to pull your existing `@eliora-h2z` Shorts, or register a new upload with `--register`, then run `--check-pending`."
        )
        lines.append(
            "- **Studio-Only Metrics (`Viewed vs. Swiped Away`, `CTR`):** `Studio only — unavailable` until entered in `07_youtube_analytics/data/studio_manual.csv`."
        )
    elif not snaps:
        lines.append(
            f"- **Registered (`{len(videos)}`), 0 snapshots yet.** Run `{py_cmd} 07_youtube_analytics/scripts/own_report.py --check-pending` "
            "(Analytics API lags 48–72h after publish)."
        )
    else:
        lines.append("| Video | Checkpoint | Hook | Engaged Views | Avg % Viewed | Subs (+/-) | Shares | Viewed % (Studio) | Status & Signal |")
        lines.append("|---|---|---|---|---|---|---|---|---|")
        for s in snaps:
            vid = s["video_id"]
            meta = video_map.get(vid, {})
            slug = meta.get("slug", vid)
            hook = meta.get("hook_variant", "—")
            engaged = s["engaged_views"]
            apv = s["average_view_percentage"]
            subs_g = s["subscribers_gained"] or 0
            subs_l = s["subscribers_lost"] or 0
            shares = s["shares"] or 0

            man = manual.get(vid, {})
            viewed_str = f"{man['viewed_pct']}%" if man.get("viewed_pct") else "Studio only — unavailable"
            cliff = find_biggest_retention_cliff(conn, vid, s["checkpoint"], cliff_pct) if conn else None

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
                f"| `{slug}` | `{s['checkpoint']}` | `{hook}` | {eng_str} | {apv_str} | +{subs_g}/-{subs_l} | {shares} | {viewed_str} | {status} |"
            )
    lines.append("")

    # Section 2: Phase 2 Live Benchmarks Snapshot
    lines.append("## 2. Phase 2 — Live Reference & Competitor Benchmarks")
    lines.append("")
    bench_lines = read_benchmark_takeaways()
    if bench_lines:
        lines.extend(bench_lines)
        lines.append("- Full ephemeral snapshot: `07_youtube_analytics/reports/benchmarks.md`")
    else:
        lines.append(
            f"- No live benchmark snapshot generated yet. Run `{py_cmd} 07_youtube_analytics/scripts/benchmarks.py --all` before Stage 1 research."
        )
    lines.append("")

    # Section 3: Phase 3 Active Single-Variable Experiment
    lines.append("## 3. Phase 3 — Active Single-Variable Experiment")
    lines.append("")
    active_exps = [e for e in experiments if e.get("status") == "active"]
    if active_exps:
        exp = active_exps[0]
        lines.append(
            f"- **Active Test:** `{exp['id']}` — Variable: `{exp['variable']}` · Variants: `{', '.join(exp['variants'])}`"
        )
        lines.append(f"- **Hypothesis:** {exp['hypothesis']}")
        lines.append(
            f"- Full scorecard: `07_youtube_analytics/reports/experiments.md` (refresh via `{py_cmd} 07_youtube_analytics/scripts/experiments.py --evaluate`)."
        )
    else:
        lines.append(
            f"- No active experiment. Create one via `{py_cmd} 07_youtube_analytics/scripts/experiments.py --new ...`."
        )
    lines.append("")

    # Section 4: Next-Video Decision
    lines.append("## 4. Next-Video Decision (Stage 0 -> Stage 1 Handoff)")
    lines.append("")
    if actions:
        lines.append("- **One Concrete Retention Fix (from `SIGNAL` videos):** " + actions[0])
        lines.append(
            "- **Learning Memory Gate:** Promote to `01_channel_brand/LEARNING_MEMORY.md` ONLY if the same root cause repeats across multiple signal-qualified Shorts."
        )
    else:
        lines.append(
            f"- **Log Only (`LOW_SAMPLE`):** Current videos are below `{min_engaged}` `engagedViews` (or have healthy retention). "
            "Do **not** edit `LEARNING_MEMORY.md` yet—keep publishing consistently and tag each new Short into the active Phase 3 experiment."
        )

    if conn:
        conn.close()

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"REPORT_WRITTEN: {REPORT_PATH} (videos={len(videos)}, snaps={len(snaps)})")


if __name__ == "__main__":
    main()
