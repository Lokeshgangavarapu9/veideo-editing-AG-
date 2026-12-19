"""Re-create ignored `assets/clips/` 60fps JPEG frame sequences from a project's `CLIPS.json`.

Keeps heavy video/frame binaries out of Git while making every reel 100% reproducible
from its verified primary source URLs, timestamps, crop boxes, and target FPS.

Usage:
    python 00_PRODUCTION_SYSTEM/rebuild_clips.py 04_projects/<slug>/assets/clips/CLIPS.json
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from qa_gate import load_config, resolve_binary


def rebuild_clip(ffmpeg: str, ytdlp: str, clip: dict, clips_dir: Path) -> None:
    clip_id = clip["id"]
    url = clip["source_url"]
    start = str(clip["start"])
    end = str(clip["end"])
    fps = int(clip.get("fps", 60))
    crop = clip.get("crop")  # optional ffmpeg crop string, e.g. "1080:1920:420:0"

    out_dir = clips_dir / clip_id
    out_dir.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        raw_mp4 = Path(tmp) / f"{clip_id}.mp4"
        dl_cmd = [
            ytdlp,
            "--no-playlist",
            "--download-sections", f"*{start}-{end}",
            "-f", "bv*[height<=1080][ext=mp4]/b[height<=1080][ext=mp4]/b",
            "-o", str(raw_mp4),
            url,
        ]
        print(f"[{clip_id}] Downloading {start}-{end} from {url}...", flush=True)
        subprocess.run(dl_cmd, check=True)

        vf_parts = [f"fps={fps}"]
        if crop:
            vf_parts.append(f"crop={crop}")
        vf = ",".join(vf_parts)

        extract_cmd = [
            ffmpeg, "-y", "-hide_banner", "-loglevel", "error",
            "-i", str(raw_mp4),
            "-vf", vf,
            "-q:v", "2",
            str(out_dir / "frame_%04d.jpg"),
        ]
        print(f"[{clip_id}] Extracting {fps} fps JPEG frames -> {out_dir}", flush=True)
        subprocess.run(extract_cmd, check=True)

    count = len(list(out_dir.glob("frame_*.jpg")))
    print(f"[{clip_id}] Done ({count} frames).", flush=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Rebuild reel clip frame sequences from CLIPS.json.")
    parser.add_argument("clips_json", type=Path, help="Path to project's assets/clips/CLIPS.json")
    args = parser.parse_args()

    if not args.clips_json.exists():
        print(f"ERROR: Not found: {args.clips_json}", file=sys.stderr)
        return 2

    cfg = load_config()
    bins = cfg.get("binaries", {})
    ffmpeg = resolve_binary("ffmpeg", bins.get("ffmpeg_env", "STUDIO_FFMPEG_EXE"), bins.get("ffmpeg_fallback_globs", []))
    ytdlp = shutil.which("yt-dlp")
    if not ytdlp:
        print("ERROR: yt-dlp not found on PATH.", file=sys.stderr)
        return 2

    data = json.loads(args.clips_json.read_text(encoding="utf-8"))
    clips = data.get("clips", [])
    if not clips:
        print("No clips listed in CLIPS.json — nothing to download.")
        return 0

    clips_dir = args.clips_json.parent
    for clip in clips:
        rebuild_clip(ffmpeg, ytdlp, clip, clips_dir)

    print(f"Rebuilt {len(clips)} clip(s) successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
