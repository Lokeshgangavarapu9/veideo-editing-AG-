"""QA & render 12s Gate 2 Proof MP4 + contact sheet (proof_look.png) cleanly for user review."""

import base64
import functools
import http.server
import io
import socketserver
import subprocess
import tempfile
import threading
import time
from pathlib import Path

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

PROJ = Path(__file__).resolve().parent
FFMPEG = Path(r"C:\Users\LOKESH\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin\ffmpeg.exe")
AUDIO_WAV = PROJ / "assets" / "audio" / "proof_audio.wav"
OUT_MP4 = PROJ / "proof_12s.mp4"
OUT_LOOK = PROJ / "proof_look.png"


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


class ThreadedServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True


def main():
    handler = functools.partial(QuietHandler, directory=str(PROJ))
    srv = ThreadedServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{srv.server_address[1]}/proof_12s.html"

    fps = 60
    dur = 12.000
    total_frames = int(round(dur * fps))
    sample_times = [0.6, 1.8, 3.6, 5.2, 6.1, 7.2, 8.2, 9.5, 10.6, 11.7]
    thumbs = []
    issues = []

    with tempfile.TemporaryDirectory() as tmp:
        raw_mkv = Path(tmp) / "proof_raw.mkv"
        ff_cmd = [
            str(FFMPEG), "-y",
            "-f", "image2pipe", "-vcodec", "png", "-r", str(fps), "-i", "-",
            "-c:v", "libx264rgb", "-preset", "ultrafast", "-crf", "0", str(raw_mkv)
        ]
        proc = subprocess.Popen(ff_cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        t0 = time.time()

        with sync_playwright() as p:
            b = p.chromium.launch(headless=True, args=["--no-sandbox", "--enable-gpu"])
            page = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
            cdp = page.context.new_cdp_session(page)
            page.goto(url, wait_until="load")
            page.wait_for_function("() => window.__sceneReady === true", timeout=30000)

            # Check caption bounds at key times first
            for st in sample_times:
                page.evaluate("(ts) => window.renderAt(ts)", st)
                r = page.evaluate("() => document.getElementById('editorial-cap-wrap').getBoundingClientRect()")
                if r["top"] < 355 or r["bottom"] > 1450 or r["left"] < 90 or r["right"] > 990:
                    issues.append(f"Caption out of safe zone at {st}s: {r}")
                png = page.screenshot(type="png")
                im = Image.open(io.BytesIO(png)).convert("RGB")
                im.thumbnail((270, 480), Image.Resampling.LANCZOS)
                draw = ImageDraw.Draw(im)
                draw.rectangle([4, 4, 108, 26], fill=(17, 24, 39))
                draw.text((8, 7), f"{st:05.2f}s", fill=(255, 255, 255))
                thumbs.append(im)

            # Save 5x2 contact sheet before video encode
            sheet = Image.new("RGB", (5 * 270, 2 * 480), (248, 247, 244))
            for i, th in enumerate(thumbs):
                sheet.paste(th, ((i % 5) * 270, (i // 5) * 480))
            sheet.save(OUT_LOOK)
            print(f"Saved {OUT_LOOK} ({sheet.size})", flush=True)
            if issues:
                print("ISSUES:", issues)
                raise SystemExit(1)

            # Render all 720 frames
            for f in range(total_frames):
                t = f / fps
                page.evaluate("(ts) => window.renderAt(ts)", t)
                res = cdp.send("Page.captureScreenshot", {"format": "png", "optimizeForSpeed": True})
                proc.stdin.write(base64.b64decode(res["data"]))
                if (f + 1) % 180 == 0:
                    print(f"[Proof] {f+1}/{total_frames} frames ({time.time()-t0:.1f}s)", flush=True)
            b.close()

        proc.stdin.close()
        _, err = proc.communicate()
        if proc.returncode != 0:
            raise RuntimeError(err.decode(errors="ignore"))

        final_cmd = [
            str(FFMPEG), "-y",
            "-i", str(raw_mkv), "-i", str(AUDIO_WAV),
            "-map", "0:v:0", "-map", "1:a:0",
            "-vf", "scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p",
            "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
            "-t", "12.000", "-movflags", "+faststart", str(OUT_MP4)
        ]
        subprocess.run(final_cmd, check=True)
        print(f"Proof rendered cleanly in {time.time()-t0:.1f}s -> {OUT_MP4}", flush=True)


if __name__ == "__main__":
    main()
