"""Render deterministic 1080x1920 60fps MP4 (or --proof 12s MP4) via Playwright lossless PNG pipes -> FFmpeg."""

import argparse
import base64
import concurrent.futures
import functools
import http.server
import socketserver
import subprocess
import tempfile
import threading
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

PROJECT_DIR = Path(__file__).resolve().parent
DEFAULT_OUT = (
    PROJECT_DIR.parent.parent
    / "05_exports"
    / "shorts"
    / "2026-12-18_06"
    / "2026-12-18-gemini-helium-speed-cost-shock.mp4"
)
FFMPEG_EXE = Path(
    r"C:\Users\LOKESH\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin\ffmpeg.exe"
)


class QuietHTTPHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


class ThreadedHTTPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True


def start_local_server(root_dir: Path):
    handler = functools.partial(QuietHTTPHandler, directory=str(root_dir))
    server = ThreadedHTTPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, port


def render_chunk(args_tuple):
    worker_id, start_f, end_f, fps, chunk_path_str = args_tuple
    srv, port = start_local_server(PROJECT_DIR)
    url = f"http://127.0.0.1:{port}/index.html"
    chunk_path = Path(chunk_path_str)

    ffmpeg_cmd = [
        str(FFMPEG_EXE),
        "-y",
        "-f", "image2pipe",
        "-vcodec", "png",
        "-r", str(fps),
        "-i", "-",
        "-c:v", "libx264rgb",
        "-preset", "ultrafast",
        "-crf", "0",
        str(chunk_path),
    ]
    proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    t0 = time.time()
    count = end_f - start_f

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=["--no-sandbox", "--enable-gpu"])
        page = browser.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        cdp = page.context.new_cdp_session(page)
        page.on("pageerror", lambda err: print(f"[Worker {worker_id} PAGEERROR] {err}", flush=True))
        page.goto(url, wait_until="load")
        page.wait_for_function("() => window.__sceneReady === true", timeout=60000)

        for idx, f in enumerate(range(start_f, end_f), 1):
            t = f / fps
            page.evaluate("(ts) => window.renderAt(ts)", t)
            res = cdp.send("Page.captureScreenshot", {"format": "png", "optimizeForSpeed": True})
            proc.stdin.write(base64.b64decode(res["data"]))
            if idx % 100 == 0 or idx == count:
                print(f"[Worker {worker_id}] {idx}/{count} frames ({time.time() - t0:.1f}s)", flush=True)

        browser.close()

    proc.stdin.close()
    _, err = proc.communicate()
    if proc.returncode != 0:
        raise RuntimeError(f"Worker {worker_id} ffmpeg failed:\n{err.decode(errors='ignore')}")
    return str(chunk_path)


def main() -> int:
    parser = argparse.ArgumentParser(description="Render 9:16 60fps MP4 via parallel Playwright lossless PNG pipes.")
    parser.add_argument("--out", type=Path, default=None)
    parser.add_argument("--fps", type=int, default=60)
    parser.add_argument("--duration", type=float, default=44.300)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--proof", action="store_true", help="Render 12.0s Gate 2 proof MP4")
    args = parser.parse_args()

    dur = 12.000 if args.proof else args.duration
    out_path = args.out or (PROJECT_DIR / "proof_12s.mp4" if args.proof else DEFAULT_OUT)

    audio_path = PROJECT_DIR / "assets" / "audio" / "master_audio.wav"
    if not audio_path.exists():
        raise FileNotFoundError(f"Missing audio track: {audio_path}")
    if not FFMPEG_EXE.exists():
        raise FileNotFoundError(f"Missing ffmpeg: {FFMPEG_EXE}")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    total_frames = int(round(dur * args.fps))

    t0 = time.time()
    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp = Path(tmp_dir)
        n_workers = max(1, min(args.workers, total_frames))
        chunk_size = (total_frames + n_workers - 1) // n_workers
        tasks = []
        for w in range(n_workers):
            s_f = w * chunk_size
            e_f = min(total_frames, s_f + chunk_size)
            if s_f >= e_f:
                break
            chunk_file = tmp / f"chunk_{w:02d}.mkv"
            tasks.append((w, s_f, e_f, args.fps, str(chunk_file)))

        print(f"Rendering {total_frames} frames ({dur:.2f}s @ {args.fps} fps) across {len(tasks)} workers...", flush=True)
        with concurrent.futures.ProcessPoolExecutor(max_workers=len(tasks)) as ex:
            chunk_paths = list(ex.map(render_chunk, tasks))

        concat_txt = tmp / "concat.txt"
        concat_txt.write_text("\n".join(f"file '{p}'" for p in chunk_paths), encoding="utf-8")

        final_cmd = [
            str(FFMPEG_EXE),
            "-y",
            "-f", "concat",
            "-safe", "0",
            "-i", str(concat_txt),
            "-i", str(audio_path),
            "-map", "0:v:0",
            "-map", "1:a:0",
            "-vf", "scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv",
            "-color_range", "tv",
            "-colorspace", "bt709",
            "-color_primaries", "bt709",
            "-color_trc", "bt709",
            "-c:v", "libx264",
            "-preset", "slow",
            "-crf", "19",
            "-pix_fmt", "yuv420p",
            "-c:a", "aac",
            "-b:a", "160k",
            "-ar", "48000",
            "-t", f"{dur:.3f}",
            "-movflags", "+faststart",
            str(out_path),
        ]
        print("Encoding final BT.709 yuv420p CRF-19 slow MP4...", flush=True)
        subprocess.run(final_cmd, check=True)

    print(f"Render complete in {time.time() - t0:.1f}s -> {out_path}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
