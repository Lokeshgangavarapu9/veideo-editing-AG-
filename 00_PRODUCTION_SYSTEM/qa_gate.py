"""Automated numeric QA Gate for EquityPoint Shorts/Reels.

Computes deterministic video/audio quality metrics via ffmpeg + ffprobe + numpy,
writes `qa_gate.json`, and exits 0 (PASS) or 1 (FAIL) so defective renders are
blocked before export or Gate 2 sign-off.

Usage:
    python 00_PRODUCTION_SYSTEM/qa_gate.py <video.mp4> [--draft] [--out qa_gate.json]
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

import numpy as np

STUDIO_DIR = Path(__file__).resolve().parent
CONFIG_PATH = STUDIO_DIR / "studio_config.json"


def load_config() -> dict[str, Any]:
    if CONFIG_PATH.exists():
        return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    return {}


def resolve_binary(name: str, env_var: str, fallback_globs: list[str]) -> str:
    env_val = os.environ.get(env_var)
    if env_val and Path(env_val).exists():
        return env_val
    found = shutil.which(name)
    if found:
        return found
    for pattern in fallback_globs:
        matches = sorted(glob.glob(pattern, recursive=True))
        if matches:
            return matches[-1]
    raise FileNotFoundError(
        f"Could not locate '{name}'. Add it to PATH or set {env_var}."
    )


def run_cmd(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="replace",
    )


def probe_streams(ffprobe: str, video_path: Path) -> dict[str, Any]:
    res = run_cmd([
        ffprobe, "-v", "error", "-print_format", "json",
        "-show_format", "-show_streams", str(video_path),
    ])
    if res.returncode != 0:
        raise RuntimeError(f"ffprobe failed: {res.stderr.strip()}")
    data = json.loads(res.stdout)
    v_stream = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), None)
    a_stream = next((s for s in data.get("streams", []) if s.get("codec_type") == "audio"), None)
    if not v_stream:
        raise RuntimeError("No video stream found.")

    fps_str = v_stream.get("avg_frame_rate") or v_stream.get("r_frame_rate") or "0/1"
    num, _, den = fps_str.partition("/")
    fps = float(num) / float(den) if den and float(den) != 0 else float(num or 0)
    duration = float(data.get("format", {}).get("duration") or v_stream.get("duration") or 0.0)

    return {
        "width": int(v_stream.get("width", 0)),
        "height": int(v_stream.get("height", 0)),
        "fps": round(fps, 3),
        "duration_s": round(duration, 3),
        "pix_fmt": v_stream.get("pix_fmt", ""),
        "color_space": v_stream.get("color_space", ""),
        "color_primaries": v_stream.get("color_primaries", ""),
        "color_transfer": v_stream.get("color_transfer", ""),
        "color_range": v_stream.get("color_range", ""),
        "has_audio": a_stream is not None,
        "size_mb": round(video_path.stat().st_size / (1024 * 1024), 2),
    }


def detect_black_and_freeze(
    ffmpeg: str, video_path: Path, noise_db: float, freeze_dur: float
) -> dict[str, Any]:
    vf = f"blackdetect=d=0.1:pix_th=0.08,freezedetect=n={noise_db}dB:d={freeze_dur}"
    res = run_cmd([ffmpeg, "-hide_banner", "-i", str(video_path), "-vf", vf, "-f", "null", "-"])
    stderr = res.stderr
    black_starts = re.findall(r"black_start:([\d.]+)", stderr)
    freeze_starts = re.findall(r"freeze_start:\s*([\d.]+)", stderr)
    freeze_durs = re.findall(r"freeze_duration:\s*([\d.]+)", stderr)
    return {
        "black_events": len(black_starts),
        "black_timestamps_s": [round(float(x), 3) for x in black_starts],
        "freeze_events": len(freeze_starts),
        "freeze_timestamps_s": [round(float(x), 3) for x in freeze_starts],
        "freeze_durations_s": [round(float(x), 3) for x in freeze_durs],
    }


def measure_motion_energy(
    ffmpeg: str,
    video_path: Path,
    sample_fps: int,
    w: int,
    h: int,
    near_static_thresh: float,
    low_motion_thresh: float,
) -> dict[str, Any]:
    cmd = [
        ffmpeg, "-hide_banner", "-loglevel", "error", "-i", str(video_path),
        "-vf", f"fps={sample_fps},scale={w}:{h},format=gray",
        "-f", "rawvideo", "-pix_fmt", "gray", "-",
    ]
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if proc.returncode != 0:
        raise RuntimeError(f"Motion sampling failed: {proc.stderr.decode(errors='replace')}")

    frame_bytes = w * h
    raw = proc.stdout
    n_frames = len(raw) // frame_bytes
    if n_frames < 2:
        return {
            "sampled_frames": n_frames,
            "mean_diff": 0.0,
            "near_static_pct": 100.0,
            "low_motion_pct": 100.0,
            "longest_low_motion_run_s": 0.0,
            "first_1s_mean_diff": 0.0,
            "first_2s_mean_diff": 0.0,
        }

    arr = np.frombuffer(raw[: n_frames * frame_bytes], dtype=np.uint8).reshape((n_frames, h, w))
    diffs = np.abs(arr[1:].astype(np.float32) - arr[:-1].astype(np.float32)).mean(axis=(1, 2))

    near_static_pct = float((diffs < near_static_thresh).mean() * 100.0)
    low_motion_mask = diffs < low_motion_thresh
    low_motion_pct = float(low_motion_mask.mean() * 100.0)

    longest_run = 0
    cur_run = 0
    for is_low in low_motion_mask:
        if is_low:
            cur_run += 1
            if cur_run > longest_run:
                longest_run = cur_run
        else:
            cur_run = 0

    first_1s = diffs[:sample_fps]
    first_2s = diffs[: sample_fps * 2]

    return {
        "sampled_frames": int(n_frames),
        "mean_diff": round(float(diffs.mean()), 3),
        "near_static_pct": round(near_static_pct, 2),
        "low_motion_pct": round(low_motion_pct, 2),
        "longest_low_motion_run_s": round(longest_run / float(sample_fps), 2),
        "first_1s_mean_diff": round(float(first_1s.mean()) if len(first_1s) else 0.0, 3),
        "first_2s_mean_diff": round(float(first_2s.mean()) if len(first_2s) else 0.0, 3),
    }


def measure_audio_loudness(ffmpeg: str, video_path: Path) -> dict[str, Any]:
    res = run_cmd([
        ffmpeg, "-hide_banner", "-i", str(video_path),
        "-af", "ebur128=peak=true", "-f", "null", "-",
    ])
    stderr = res.stderr
    i_matches = re.findall(r"I:\s*(-?[\d.]+)\s*LUFS", stderr)
    lra_matches = re.findall(r"LRA:\s*(-?[\d.]+)\s*LU", stderr)
    tp_matches = re.findall(r"Peak:\s*(-?[\d.]+)\s*dBFS", stderr)
    return {
        "integrated_lufs": float(i_matches[-1]) if i_matches else None,
        "lra_lu": float(lra_matches[-1]) if lra_matches else None,
        "true_peak_dbtp": float(tp_matches[-1]) if tp_matches else None,
    }


def evaluate_checks(
    streams: dict[str, Any],
    bf: dict[str, Any],
    motion: dict[str, Any],
    audio: dict[str, Any],
    thresholds: dict[str, Any],
    is_draft: bool,
) -> tuple[bool, list[dict[str, Any]], list[str]]:
    checks: list[dict[str, Any]] = []
    warnings: list[str] = []

    def add(name: str, passed: bool, actual: Any, expected: str) -> None:
        checks.append({
            "check": name,
            "status": "PASS" if passed else "FAIL",
            "actual": actual,
            "expected": expected,
        })

    expected_w, expected_h = (540, 960) if is_draft else (1080, 1920)
    add(
        "resolution",
        streams["width"] == expected_w and streams["height"] == expected_h,
        f"{streams['width']}x{streams['height']}",
        f"{expected_w}x{expected_h}",
    )

    expected_fps = 30 if is_draft else 60
    add(
        "frame_rate",
        abs(streams["fps"] - expected_fps) <= 0.5,
        streams["fps"],
        f"{expected_fps} fps",
    )

    if thresholds.get("require_yuv420p", True):
        add("pix_fmt", streams["pix_fmt"] == "yuv420p", streams["pix_fmt"], "yuv420p")

    if not is_draft and thresholds.get("require_bt709_on_final", True):
        bt709_ok = (
            streams["color_space"] == "bt709"
            and streams["color_primaries"] == "bt709"
            and streams["color_transfer"] == "bt709"
        )
        add(
            "bt709_color",
            bt709_ok,
            f"{streams['color_space']}/{streams['color_primaries']}/{streams['color_transfer']}",
            "bt709/bt709/bt709",
        )

    add(
        "black_frames",
        bf["black_events"] <= int(thresholds.get("max_black_events", 0)),
        bf["black_events"],
        f"<= {thresholds.get('max_black_events', 0)}",
    )
    add(
        "freeze_frames",
        bf["freeze_events"] <= int(thresholds.get("max_freeze_events", 0)),
        bf["freeze_events"],
        f"<= {thresholds.get('max_freeze_events', 0)}",
    )

    max_near_static = float(thresholds.get("max_near_static_pct", 20.0))
    add(
        "near_static_pct",
        motion["near_static_pct"] <= max_near_static,
        f"{motion['near_static_pct']}%",
        f"<= {max_near_static}%",
    )

    max_low_motion = float(thresholds.get("max_low_motion_pct", 45.0))
    add(
        "low_motion_pct",
        motion["low_motion_pct"] <= max_low_motion,
        f"{motion['low_motion_pct']}%",
        f"<= {max_low_motion}%",
    )

    max_run = float(thresholds.get("max_longest_low_motion_run_s", 2.5))
    add(
        "longest_low_motion_run_s",
        motion["longest_low_motion_run_s"] <= max_run,
        f"{motion['longest_low_motion_run_s']}s",
        f"<= {max_run}s",
    )

    min_hook_diff = float(thresholds.get("min_first_1s_mean_diff", 1.0))
    add(
        "hook_first_1s_motion",
        motion["first_1s_mean_diff"] >= min_hook_diff,
        motion["first_1s_mean_diff"],
        f">= {min_hook_diff}",
    )

    if streams["has_audio"]:
        lufs = audio["integrated_lufs"]
        tp = audio["true_peak_dbtp"]
        lra = audio["lra_lu"]
        lufs_min = float(thresholds.get("lufs_min", -15.5))
        lufs_max = float(thresholds.get("lufs_max", -13.0))
        tp_max = float(thresholds.get("true_peak_max_dbtp", -0.9))
        lra_rec = float(thresholds.get("recommended_lra_min_lu", 2.5))

        add(
            "loudness_lufs",
            lufs is not None and lufs_min <= lufs <= lufs_max,
            lufs,
            f"[{lufs_min}, {lufs_max}] LUFS",
        )
        add(
            "true_peak_dbtp",
            tp is not None and tp <= tp_max,
            tp,
            f"<= {tp_max} dBTP",
        )
        if lra is not None and lra < lra_rec:
            warnings.append(
                f"Low audio dynamic contrast: LRA={lra} LU (recommended >= {lra_rec} LU — add 2-3 intentional 0.25-0.35s drops/risers)."
            )
    else:
        add("audio_stream", False, "missing", "present")

    passed = all(c["status"] == "PASS" for c in checks)
    return passed, checks, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description="Automated numeric QA Gate for EquityPoint Reels.")
    parser.add_argument("video", type=Path, help="Path to MP4 file to inspect")
    parser.add_argument("--draft", action="store_true", help="Evaluate against 540x960 30fps draft proxy rules")
    parser.add_argument("--out", type=Path, default=None, help="Output JSON path (default: <video_dir>/qa_gate.json)")
    args = parser.parse_args()

    if not args.video.exists():
        print(f"ERROR: Video not found: {args.video}", file=sys.stderr)
        return 2

    cfg = load_config()
    bins = cfg.get("binaries", {})
    thresholds = cfg.get("qa_thresholds", {})

    ffmpeg = resolve_binary("ffmpeg", bins.get("ffmpeg_env", "STUDIO_FFMPEG_EXE"), bins.get("ffmpeg_fallback_globs", []))
    ffprobe = resolve_binary("ffprobe", bins.get("ffprobe_env", "STUDIO_FFPROBE_EXE"), bins.get("ffprobe_fallback_globs", []))

    streams = probe_streams(ffprobe, args.video)
    bf = detect_black_and_freeze(
        ffmpeg,
        args.video,
        float(thresholds.get("freeze_noise_db", -60)),
        float(thresholds.get("freeze_duration_s", 0.4)),
    )
    motion = measure_motion_energy(
        ffmpeg,
        args.video,
        int(thresholds.get("motion_sample_fps", 10)),
        int(thresholds.get("motion_sample_width", 90)),
        int(thresholds.get("motion_sample_height", 160)),
        float(thresholds.get("near_static_diff_threshold", 0.3)),
        float(thresholds.get("low_motion_diff_threshold", 0.8)),
    )
    audio = measure_audio_loudness(ffmpeg, args.video) if streams["has_audio"] else {}

    passed, checks, warnings = evaluate_checks(streams, bf, motion, audio, thresholds, args.draft)
    report = {
        "video": str(args.video.resolve()),
        "mode": "draft" if args.draft else "final",
        "verdict": "PASS" if passed else "FAIL",
        "streams": streams,
        "black_and_freeze": bf,
        "motion": motion,
        "audio": audio,
        "checks": checks,
        "warnings": warnings,
    }

    out_path = args.out or (args.video.parent / "qa_gate.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print(f"QA GATE: {report['verdict']} ({args.video.name})")
    for c in checks:
        print(f"  [{c['status']}] {c['check']}: {c['actual']} (expected {c['expected']})")
    for w in warnings:
        print(f"  [WARN] {w}")
    print(f"Wrote {out_path}")

    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
