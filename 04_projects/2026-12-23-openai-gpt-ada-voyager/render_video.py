"""Portable Playwright -> FFmpeg deterministic renderer with --draft proxy mode.

Reads FFmpeg location and render profiles from `00_PRODUCTION_SYSTEM/studio_config.json`
(zero hard-coded user paths). Copy into a new project folder under `04_projects/<slug>/`.

Usage:
    # Fast Gate 2 whole-video proxy (540x960 @ 30fps, ~4-8x faster):
    python render_video.py --draft

    # Final broadcast export (1080x1920 @ 60fps, lossless PNG pipe, BT.709 yuv420p):
    python render_video.py --out ../../05_exports/shorts/YYYY-MM-DD/slug.mp4
"""

from __future__ import annotations

import argparse
import base64
import concurrent.futures
import functools
import glob
import http.server
import json
import os
import shutil
import socketserver
import subprocess
import tempfile
import threading
import time
from pathlib import Path
from typing import Any

from playwright.sync_api import sync_playwright

PROJECT_DIR = Path(__file__).resolve().parent
REPO_ROOT = PROJECT_DIR.parent.parent
CONFIG_PATH = REPO_ROOT / "00_PRODUCTION_SYSTEM" / "studio_config.json"


def load_studio_config() -> dict[str, Any]:
    if CONFIG_PATH.exists():
        return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    return {}


def resolve_ffmpeg(cfg: dict[str, Any]) -> str:
    bins = cfg.get("binaries", {})
    env_var = bins.get("ffmpeg_env", "STUDIO_FFMPEG_EXE")
    env_val = os.environ.get(env_var)
    if env_val and Path(env_val).exists():
        return env_val
    found = shutil.which("ffmpeg")
    if found:
        return found
    for pattern in bins.get("ffmpeg_fallback_globs", []):
        matches = sorted(glob.glob(pattern, recursive=True))
        if matches:
            return matches[-1]
    raise FileNotFoundError(
        f"FFmpeg not found. Add ffmpeg to PATH or set {env_var}."
    )


class QuietHTTPHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: Any) -> None:
        pass


class ThreadedHTTPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True


def start_local_server(root_dir: Path) -> tuple[ThreadedHTTPServer, int]:
    handler = functools.partial(QuietHTTPHandler, directory=str(root_dir))
    server = ThreadedHTTPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, port


def render_chunk(args_tuple: tuple[Any, ...]) -> str:
    worker_id, start_f, end_f, fps, scale_factor, ffmpeg_exe, chunk_path_str = args_tuple
    # Serve REPO_ROOT so projects can import shared /04_projects/_lib/motion.js & captions.js
    srv, port = start_local_server(REPO_ROOT)
    rel_index = PROJECT_DIR.relative_to(REPO_ROOT).as_posix() + "/index.html"
    url = f"http://127.0.0.1:{port}/{rel_index}"
    chunk_path = Path(chunk_path_str)

    ffmpeg_cmd = [
        ffmpeg_exe, "-y", "-f", "image2pipe", "-vcodec", "png", "-r", str(fps), "-i", "-",
        "-c:v", "libx264rgb", "-preset", "ultrafast", "-crf", "0", str(chunk_path),
    ]
    proc = subprocess.Popen(
        ffmpeg_cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE
    )
    t0 = time.time()
    count = end_f - start_f

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=["--no-sandbox", "--enable-gpu"])
        page = browser.new_page(
            viewport={"width": 1080, "height": 1920},
            device_scale_factor=scale_factor,
        )
        cdp = page.context.new_cdp_session(page)
        page.on("pageerror", lambda err: print(f"[Worker {worker_id} PAGEERROR] {err}", flush=True))
        page.goto(url, wait_until="load")
        page.wait_for_function("() => window.__sceneReady === true", timeout=60000)

        for idx, f in enumerate(range(start_f, end_f), 1):
            t = f / fps
            page.evaluate("(ts) => window.renderAt(ts)", t)
            res = cdp.send("Page.captureScreenshot", {"format": "png", "optimizeForSpeed": True})
            assert proc.stdin is not None
            proc.stdin.write(base64.b64decode(res["data"]))
            if idx % 100 == 0 or idx == count:
                print(f"[Worker {worker_id}] {idx}/{count} frames ({time.time() - t0:.1f}s)", flush=True)

        browser.close()

    assert proc.stdin is not None
    proc.stdin.close()
    _, err = proc.communicate()
    if proc.returncode != 0:
        raise RuntimeError(f"Worker {worker_id} ffmpeg failed:\n{err.decode(errors='ignore')}")
    return str(chunk_path)


def main() -> int:
    cfg = load_studio_config()
    profiles = cfg.get("render_profiles", {})
    ffmpeg_exe = resolve_ffmpeg(cfg)

    timings_file = PROJECT_DIR / "TIMINGS.json"
    default_dur = 45.000
    if timings_file.exists():
        default_dur = float(json.loads(timings_file.read_text(encoding="utf-8"))["duration"])

    parser = argparse.ArgumentParser(description="Portable Playwright -> FFmpeg deterministic renderer.")
    parser.add_argument("--draft", action="store_true", help="Fast 540x960 30fps proxy for Gate 2 review")
    parser.add_argument("--out", type=Path, default=None, help="Output MP4 path")
    parser.add_argument("--fps", type=int, default=None)
    parser.add_argument("--duration", type=float, default=default_dur)
    parser.add_argument("--workers", type=int, default=None)
    args = parser.parse_args()

    profile_name = "draft" if args.draft else "final"
    profile = profiles.get(profile_name, {})
    fps = args.fps or int(profile.get("fps", 30 if args.draft else 60))
    scale_factor = float(profile.get("device_scale_factor", 0.5 if args.draft else 1.0))
    crf = str(profile.get("crf", 23 if args.draft else 19))
    preset = str(profile.get("preset", "veryfast" if args.draft else "slow"))
    workers = args.workers or int(profile.get("workers", 4 if args.draft else 6))

    if args.out is not None:
        out_path = args.out
    elif args.draft:
        out_path = PROJECT_DIR / "draft_proxy.mp4"
    else:
        out_path = PROJECT_DIR / f"{PROJECT_DIR.name}.mp4"

    audio_path = PROJECT_DIR / "assets" / "audio" / "master_audio.wav"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    total_frames = int(round(args.duration * fps))

    t0 = time.time()
    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp = Path(tmp_dir)
        n_workers = max(1, min(workers, total_frames))
        chunk_size = (total_frames + n_workers - 1) // n_workers
        tasks = []
        for w in range(n_workers):
            s_f = w * chunk_size
            e_f = min(total_frames, s_f + chunk_size)
            if s_f >= e_f:
                break
            tasks.append((w, s_f, e_f, fps, scale_factor, ffmpeg_exe, str(tmp / f"chunk_{w:02d}.mkv")))

        print(
            f"Rendering [{profile_name.upper()}] {total_frames} frames "
            f"({args.duration:.2f}s @ {fps} fps, scale {scale_factor}x) across {len(tasks)} workers...",
            flush=True,
        )
        with concurrent.futures.ProcessPoolExecutor(max_workers=len(tasks)) as ex:
            chunk_paths = list(ex.map(render_chunk, tasks))

        concat_txt = tmp / "concat.txt"
        concat_txt.write_text("\n".join(f"file '{p}'" for p in chunk_paths), encoding="utf-8")

        scale_vf = "scale=540:960:flags=lanczos," if args.draft else ""
        final_cmd = [
            ffmpeg_exe, "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-i", str(audio_path),
            "-map", "0:v:0", "-map", "1:a:0",
            "-vf", f"{scale_vf}scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv",
            "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-c:v", "libx264", "-preset", preset, "-crf", crf, "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-t", f"{args.duration:.3f}", "-movflags", "+faststart",
            str(out_path),
        ]
        print(f"Encoding {profile_name} BT.709 yuv420p MP4 (CRF {crf}, {preset})...", flush=True)
        subprocess.run(final_cmd, check=True)

    print(f"Render complete in {time.time() - t0:.1f}s -> {out_path}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
