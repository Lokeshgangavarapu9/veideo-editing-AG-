"""Measure pacing, motion energy, cut cadence, and audio dynamics across videos.

Used to build:
1. `02_references/benchmark_metrics.json` (from reference Shorts of @VarunMayya,
   @vaibhavsisinty, @manavgolecha) — measured once and reused.
2. `06_learn_audits/BASELINE.md` (measured baseline of our own exported Shorts).

Usage:
    python 00_PRODUCTION_SYSTEM/measure_benchmarks.py <path_or_dir> [...]
        [--out-json 02_references/benchmark_metrics.json]
        [--out-md 06_learn_audits/BASELINE.md]
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from pathlib import Path
from typing import Any

from qa_gate import (
    load_config,
    measure_audio_loudness,
    measure_motion_energy,
    probe_streams,
    resolve_binary,
    run_cmd,
)


def detect_scene_cuts(ffmpeg: str, video_path: Path, threshold: float = 0.28) -> dict[str, Any]:
    res = run_cmd([
        ffmpeg, "-hide_banner", "-i", str(video_path),
        "-vf", f"select='gt(scene,{threshold})',showinfo",
        "-fps_mode", "vfr", "-f", "null", "-",
    ])
    pts_times = [round(float(x), 3) for x in re.findall(r"pts_time:\s*([\d.]+)", res.stderr)]
    intervals = [round(b - a, 3) for a, b in zip(pts_times, pts_times[1:])]
    return {
        "hard_cut_events": len(pts_times),
        "cut_timestamps_s": pts_times,
        "median_shot_interval_s": round(statistics.median(intervals), 2) if intervals else None,
    }


def collect_mp4s(inputs: list[Path]) -> list[Path]:
    found: list[Path] = []
    for p in inputs:
        if p.is_file() and p.suffix.lower() == ".mp4":
            found.append(p)
        elif p.is_dir():
            found.extend(sorted(p.rglob("*.mp4")))
    return found


def measure_one(ffmpeg: str, ffprobe: str, video_path: Path, thresholds: dict[str, Any]) -> dict[str, Any]:
    streams = probe_streams(ffprobe, video_path)
    motion = measure_motion_energy(
        ffmpeg,
        video_path,
        int(thresholds.get("motion_sample_fps", 10)),
        int(thresholds.get("motion_sample_width", 90)),
        int(thresholds.get("motion_sample_height", 160)),
        float(thresholds.get("near_static_diff_threshold", 0.3)),
        float(thresholds.get("low_motion_diff_threshold", 0.8)),
    )
    cuts = detect_scene_cuts(ffmpeg, video_path)
    audio = measure_audio_loudness(ffmpeg, video_path) if streams["has_audio"] else {}
    dur = streams["duration_s"] or 1.0

    return {
        "name": video_path.name,
        "path": str(video_path),
        "duration_s": streams["duration_s"],
        "fps": streams["fps"],
        "resolution": f"{streams['width']}x{streams['height']}",
        "hard_cut_events": cuts["hard_cut_events"],
        "cuts_per_10s": round((cuts["hard_cut_events"] / dur) * 10.0, 2),
        "median_shot_interval_s": cuts["median_shot_interval_s"],
        "mean_motion_diff": motion["mean_diff"],
        "near_static_pct": motion["near_static_pct"],
        "low_motion_pct": motion["low_motion_pct"],
        "longest_low_motion_run_s": motion["longest_low_motion_run_s"],
        "first_1s_mean_diff": motion["first_1s_mean_diff"],
        "first_2s_mean_diff": motion["first_2s_mean_diff"],
        "integrated_lufs": audio.get("integrated_lufs"),
        "true_peak_dbtp": audio.get("true_peak_dbtp"),
        "lra_lu": audio.get("lra_lu"),
    }


def summarize_group(rows: list[dict[str, Any]]) -> dict[str, Any]:
    if not rows:
        return {}

    def med(key: str) -> float | None:
        vals = [r[key] for r in rows if r.get(key) is not None]
        return round(statistics.median(vals), 2) if vals else None

    return {
        "video_count": len(rows),
        "median_duration_s": med("duration_s"),
        "median_cuts_per_10s": med("cuts_per_10s"),
        "median_near_static_pct": med("near_static_pct"),
        "median_low_motion_pct": med("low_motion_pct"),
        "median_longest_low_motion_run_s": med("longest_low_motion_run_s"),
        "median_first_1s_mean_diff": med("first_1s_mean_diff"),
        "median_lufs": med("integrated_lufs"),
        "median_lra_lu": med("lra_lu"),
    }


def render_markdown(rows: list[dict[str, Any]], summary: dict[str, Any]) -> str:
    lines = [
        "# Measured Video Pacing, Motion & Audio Baseline",
        "",
        "> Generated automatically by `00_PRODUCTION_SYSTEM/measure_benchmarks.py` using `10 fps`, `90x160` grayscale frame-difference energy, FFmpeg scene-cut detection (`scene > 0.28`), and `ebur128` loudness.",
        "",
        "| Video | Dur (s) | Cuts (/10s) | Near-Static (<0.3) | Low-Motion (<0.8) | Max Low-Motion Run | 0-1s Hook Diff | LUFS / dBTP / LRA |",
        "|---|---:|---:|---:|---:|---:|---:|---|",
    ]
    for r in rows:
        audio_str = f"{r['integrated_lufs']} / {r['true_peak_dbtp']} / {r['lra_lu']} LU"
        lines.append(
            f"| `{r['name']}` | {r['duration_s']} | {r['hard_cut_events']} ({r['cuts_per_10s']}) "
            f"| {r['near_static_pct']}% | {r['low_motion_pct']}% | {r['longest_low_motion_run_s']}s "
            f"| {r['first_1s_mean_diff']} | {audio_str} |"
        )
    if summary:
        lines.extend([
            "",
            "## Group Medians",
            f"- **Videos measured:** {summary['video_count']}",
            f"- **Near-static frames (`<0.3`):** {summary['median_near_static_pct']}% (target `<= 20%`)",
            f"- **Low-motion frames (`<0.8`):** {summary['median_low_motion_pct']}% (target `<= 45%`)",
            f"- **Longest low-motion run:** {summary['median_longest_low_motion_run_s']}s (target `<= 2.5s`)",
            f"- **0-1s hook motion diff:** {summary['median_first_1s_mean_diff']} (target `>= 1.0`)",
            f"- **Loudness / LRA:** {summary['median_lufs']} LUFS / {summary['median_lra_lu']} LU (recommended LRA `>= 2.5 LU`)",
        ])
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Measure motion, pacing, and audio metrics on MP4 files.")
    parser.add_argument("inputs", nargs="+", type=Path, help="MP4 files or directories to scan")
    parser.add_argument("--out-json", type=Path, default=None, help="Optional JSON output path")
    parser.add_argument("--out-md", type=Path, default=None, help="Optional Markdown summary path")
    args = parser.parse_args()

    mp4s = collect_mp4s(args.inputs)
    if not mp4s:
        print("No .mp4 files found.", file=sys.stderr)
        return 1

    cfg = load_config()
    bins = cfg.get("binaries", {})
    thresholds = cfg.get("qa_thresholds", {})
    ffmpeg = resolve_binary("ffmpeg", bins.get("ffmpeg_env", "STUDIO_FFMPEG_EXE"), bins.get("ffmpeg_fallback_globs", []))
    ffprobe = resolve_binary("ffprobe", bins.get("ffprobe_env", "STUDIO_FFPROBE_EXE"), bins.get("ffprobe_fallback_globs", []))

    rows = []
    for mp4 in mp4s:
        print(f"Measuring {mp4.name}...", flush=True)
        rows.append(measure_one(ffmpeg, ffprobe, mp4, thresholds))

    summary = summarize_group(rows)
    payload = {"summary": summary, "videos": rows}

    if args.out_json:
        args.out_json.parent.mkdir(parents=True, exist_ok=True)
        args.out_json.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        print(f"Wrote {args.out_json}")

    if args.out_md:
        args.out_md.parent.mkdir(parents=True, exist_ok=True)
        args.out_md.write_text(render_markdown(rows, summary), encoding="utf-8")
        print(f"Wrote {args.out_md}")

    if not args.out_json and not args.out_md:
        print(json.dumps(payload, indent=2))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
