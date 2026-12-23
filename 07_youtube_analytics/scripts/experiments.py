#!/usr/bin/env python3
"""
Phase 3 Controlled Single-Variable A/B Experiment & QA-Hypothesis Engine (Elora / @eliora-h2z)

Features:
- Tracks controlled single-variable experiments in 07_youtube_analytics/data/experiments.json.
- Enforces strict sample-size guards before declaring any provisional winner:
  * Each video must have >= min_engaged_views_per_video (default 100)
  * Each variant must have >= min_videos_per_variant (default 3) qualifying Shorts
  * Winner requires >= min_apv_delta_pct_for_winner (default 5.0% Average % Viewed spread)
- Runs Phase 3 QA-to-Retention Hypothesis Check ONLY when >= min_shorts_for_qa_correlation (30)
  comparable Shorts exist (never hallucinates causality from 6-7 videos).
- Reports YPP Monetization readiness (remains disabled until monetary_enabled=true in settings.json).
- Outputs 07_youtube_analytics/reports/experiments.md.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sqlite3
import statistics
from pathlib import Path
from typing import Any, Dict, List, Optional

ANALYTICS_DIR = Path(__file__).resolve().parents[1]
CONFIG_PATH = ANALYTICS_DIR / "config" / "settings.json"
VIDEOS_PATH = ANALYTICS_DIR / "data" / "videos.json"
EXPERIMENTS_PATH = ANALYTICS_DIR / "data" / "experiments.json"
DB_PATH = ANALYTICS_DIR / "data" / "analytics.db"
REPORT_PATH = ANALYTICS_DIR / "reports" / "experiments.md"


def load_json(path: Path, default: Dict[str, Any]) -> Dict[str, Any]:
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def save_json(path: Path, payload: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def get_latest_snapshots() -> Dict[str, Dict[str, Any]]:
    if not DB_PATH.exists():
        return {}
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        """
        SELECT s.*
        FROM snapshots s
        INNER JOIN (
            SELECT video_id, MAX(fetched_at) AS max_fetched
            FROM snapshots
            GROUP BY video_id
        ) latest ON s.video_id = latest.video_id AND s.fetched_at = latest.max_fetched
        """
    ).fetchall()
    conn.close()
    return {r["video_id"]: dict(r) for r in rows}


def cmd_new(args: argparse.Namespace) -> None:
    data = load_json(EXPERIMENTS_PATH, {"schema_version": "1.0", "experiments": []})
    variants = [v.strip() for v in args.variants.split(",") if v.strip()]
    if len(variants) < 2:
        raise ValueError("--variants must contain at least 2 comma-separated values (e.g. A,B)")
    exp = {
        "id": args.id,
        "status": "active",
        "variable": args.variable,
        "variants": variants,
        "hypothesis": args.hypothesis,
        "created_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "assignments": {},
    }
    data["experiments"] = [e for e in data["experiments"] if e["id"] != args.id]
    data["experiments"].append(exp)
    save_json(EXPERIMENTS_PATH, data)
    print(f"EXPERIMENT_CREATED: {args.id} (variable={args.variable}, variants={variants})")


def cmd_assign(args: argparse.Namespace) -> None:
    data = load_json(EXPERIMENTS_PATH, {"schema_version": "1.0", "experiments": []})
    exp = next((e for e in data["experiments"] if e["id"] == args.experiment_id), None)
    if not exp:
        raise ValueError(f"Experiment '{args.experiment_id}' not found in {EXPERIMENTS_PATH}")
    if args.variant not in exp["variants"]:
        raise ValueError(
            f"Variant '{args.variant}' not in allowed variants {exp['variants']} for {args.experiment_id}"
        )
    exp.setdefault("assignments", {})[args.video_id] = args.variant
    save_json(EXPERIMENTS_PATH, data)
    print(f"ASSIGNED: {args.video_id} -> {args.experiment_id} ({args.variant})")


def resolve_video_variant(exp: Dict[str, Any], video: Dict[str, Any]) -> Optional[str]:
    vid = video["video_id"]
    if vid in exp.get("assignments", {}):
        return exp["assignments"][vid]
    if video.get("experiment_id") == exp["id"] and video.get("experiment_variant"):
        return video["experiment_variant"]
    # Auto-map hook_variant or editorial_mode if it matches an active experiment variable
    var = exp.get("variable")
    val = video.get(var)
    if val in exp.get("variants", []):
        return val
    return None


def cmd_evaluate() -> None:
    settings = load_json(CONFIG_PATH, {})
    videos_data = load_json(VIDEOS_PATH, {"videos": []})
    exp_data = load_json(EXPERIMENTS_PATH, {"experiments": []})
    snaps = get_latest_snapshots()

    p3 = settings.get("phase3_experiments", {})
    thresholds = settings.get("thresholds", {})
    min_per_var = int(p3.get("min_videos_per_variant", 3))
    min_eng = int(p3.get("min_engaged_views_per_video", thresholds.get("min_engaged_views_for_signal", 100)))
    min_delta = float(p3.get("min_apv_delta_pct_for_winner", 5.0))
    min_qa_n = int(thresholds.get("min_shorts_for_qa_correlation", 30))

    videos = videos_data.get("videos", [])
    qualifying_videos = [
        v for v in videos
        if (snaps.get(v["video_id"], {}).get("engaged_views") or 0) >= min_eng
    ]

    now_str = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines: List[str] = [
        f"# Phase 3 Experiments & QA Hypothesis Report — Elora (`{settings.get('channel_handle', '@eliora-h2z')}`)",
        "",
        f"_Generated: {now_str} · Guardrails: `>= {min_per_var}` Shorts/variant, `>= {min_eng}` engagedViews/Short, `>= {min_delta:.1f}%` APV delta_",
        "",
        f"- **Registered Shorts:** `{len(videos)}` · **Signal-Qualified (`>= {min_eng}` engagedViews):** `{len(qualifying_videos)}`",
        f"- **YPP Monetization Scope:** `{'ENABLED' if settings.get('monetary_enabled') else 'DISABLED (enable only after YouTube Partner Program approval)'}`",
        "",
        "## 1. Controlled Single-Variable Experiments",
        "",
    ]

    experiments = exp_data.get("experiments", [])
    if not experiments:
        lines.append("_No experiments configured yet. Create one with `experiments.py --new`._")
        lines.append("")
    else:
        for exp in experiments:
            lines.append(f"### `{exp['id']}` (`{exp['status']}`) — Variable: `{exp['variable']}`")
            lines.append(f"- **Hypothesis:** {exp['hypothesis']}")
            lines.append("")
            lines.append("| Variant | Total Tagged | Qualifying (`>=100` engViews) | Median Engaged Views | Median Avg % Viewed | Verdict |")
            lines.append("|---|---:|---:|---:|---:|---|")

            variant_medians: Dict[str, float] = {}
            ready_variants = 0
            for var in exp["variants"]:
                tagged = [v for v in videos if resolve_video_variant(exp, v) == var]
                qual = [
                    v for v in tagged
                    if (snaps.get(v["video_id"], {}).get("engaged_views") or 0) >= min_eng
                    and snaps.get(v["video_id"], {}).get("average_view_percentage") is not None
                ]
                eng_list = [snaps[v["video_id"]]["engaged_views"] for v in qual]
                apv_list = [snaps[v["video_id"]]["average_view_percentage"] for v in qual]

                med_eng = f"{statistics.median(eng_list):,.0f}" if eng_list else "—"
                med_apv = f"{statistics.median(apv_list):.1f}%" if apv_list else "—"
                if len(qual) >= min_per_var:
                    ready_variants += 1
                    variant_medians[var] = statistics.median(apv_list)
                    v_status = "READY"
                else:
                    v_status = f"NEED {min_per_var - len(qual)} MORE"

                lines.append(
                    f"| `{var}` | {len(tagged)} | {len(qual)} | {med_eng} | {med_apv} | {v_status} |"
                )

            lines.append("")
            if ready_variants >= 2:
                ranked = sorted(variant_medians.items(), key=lambda kv: kv[1], reverse=True)
                top_var, top_apv = ranked[0]
                sec_var, sec_apv = ranked[1]
                delta = top_apv - sec_apv
                if delta >= min_delta:
                    lines.append(
                        f"- **Experiment Verdict:** `PROVISIONAL_WINNER` -> Variant **`{top_var}`** "
                        f"leads `{sec_var}` by `+{delta:.1f}%` median APV (`{top_apv:.1f}%` vs `{sec_apv:.1f}%`). "
                        "Hand to `.agents/skills/learn/SKILL.md` for `LEARNING_MEMORY.md` review."
                    )
                else:
                    lines.append(
                        f"- **Experiment Verdict:** `NO_CLEAR_WINNER` — spread between `{top_var}` and `{sec_var}` is only `{delta:.1f}%` (< `{min_delta:.1f}%` threshold). Keep testing."
                    )
            else:
                lines.append(
                    f"- **Experiment Verdict:** `INSUFFICIENT_SAMPLE` — need at least `{min_per_var}` signal-qualified Shorts (`>= {min_eng}` engagedViews) in at least 2 variants before drawing conclusions. Do **not** edit `LEARNING_MEMORY.md` from this test yet."
                )
            lines.append("")

    # 2. QA-to-Retention Hypothesis Check (Strictly gated at >= 30 comparable Shorts)
    qa_pairs = [
        (v, snaps[v["video_id"]])
        for v in qualifying_videos
        if v.get("qa_gate") and snaps.get(v["video_id"], {}).get("average_view_percentage") is not None
    ]
    lines.append("## 2. QA-Gate to Retention Hypothesis Check")
    lines.append("")
    if len(qa_pairs) < min_qa_n:
        lines.append(
            f"- **Status:** `LOCKED ({len(qa_pairs)} / {min_qa_n} comparable Shorts with qa_gate.json + >= {min_eng} engagedViews)`."
        )
        lines.append(
            "- **Why:** With fewer than 30 comparable Shorts, edit-parameter correlations are statistical noise. Continue logging `qa_gate.json` on every `--register` call; this section unlocks automatically at 30."
        )
    else:
        apvs = [s["average_view_percentage"] for _, s in qa_pairs]
        med_apv = statistics.median(apvs)
        high_group = [v["qa_gate"] for v, s in qa_pairs if s["average_view_percentage"] >= med_apv]
        low_group = [v["qa_gate"] for v, s in qa_pairs if s["average_view_percentage"] < med_apv]
        lines.append(
            f"- **Status:** `HYPOTHESIS_READY ({len(qa_pairs)} Shorts)` — split at median APV (`{med_apv:.1f}%`). Treat differences below as **hypotheses to test**, never proven causality:"
        )
        for metric_key in ("first_1s_mean_diff", "near_static_pct", "low_motion_pct", "lufs"):
            hi_vals = [float(g[metric_key]) for g in high_group if isinstance(g, dict) and metric_key in g and isinstance(g[metric_key], (int, float))]
            lo_vals = [float(g[metric_key]) for g in low_group if isinstance(g, dict) and metric_key in g and isinstance(g[metric_key], (int, float))]
            if hi_vals and lo_vals:
                lines.append(
                    f"  - `{metric_key}`: top-half median `{statistics.median(hi_vals):.2f}` vs bottom-half median `{statistics.median(lo_vals):.2f}`"
                )
    lines.append("")

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"EXPERIMENTS_WRITTEN: {REPORT_PATH} (experiments={len(experiments)}, qualifying={len(qualifying_videos)})")


def main() -> None:
    parser = argparse.ArgumentParser(description="Phase 3 Controlled A/B Experiment Engine")
    parser.add_argument("--evaluate", action="store_true", help="Evaluate experiments and write reports/experiments.md")
    parser.add_argument("--new", action="store_true", help="Create a new single-variable experiment")
    parser.add_argument("--assign", action="store_true", help="Assign a registered video_id to an experiment variant")
    parser.add_argument("--id", help="Experiment ID for --new")
    parser.add_argument("--variable", help="Single variable being tested (e.g. hook_variant, editorial_mode)")
    parser.add_argument("--variants", help="Comma-separated variants (e.g. A,B,C)")
    parser.add_argument("--hypothesis", help="Clear hypothesis statement")
    parser.add_argument("--experiment-id", help="Experiment ID for --assign")
    parser.add_argument("--video-id", help="YouTube video ID for --assign")
    parser.add_argument("--variant", help="Variant label for --assign")
    args = parser.parse_args()

    if args.new:
        if not (args.id and args.variable and args.variants and args.hypothesis):
            parser.error("--new requires --id, --variable, --variants, and --hypothesis")
        cmd_new(args)
        cmd_evaluate()
    elif args.assign:
        if not (args.experiment_id and args.video_id and args.variant):
            parser.error("--assign requires --experiment-id, --video-id, and --variant")
        cmd_assign(args)
        cmd_evaluate()
    else:
        cmd_evaluate()


if __name__ == "__main__":
    main()
