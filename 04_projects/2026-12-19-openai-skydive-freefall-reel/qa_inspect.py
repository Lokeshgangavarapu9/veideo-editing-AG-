"""QA inspector for Video 10: checks safe zones + saves 16-frame qa_contact_sheet.png."""

import functools
import http.server
import io
import json
import socketserver
import threading
from pathlib import Path

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

PROJ = Path(__file__).resolve().parent


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


class ThreadedServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True


def main():
    dur = float(json.loads((PROJ / "TIMINGS.json").read_text(encoding="utf-8"))["duration"])
    sample_times = [round(dur * (i + 0.35) / 16.0, 2) for i in range(16)]

    handler = functools.partial(QuietHandler, directory=str(PROJ))
    srv = ThreadedServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{srv.server_address[1]}/index.html"

    thumbs = []
    issues = []

    with sync_playwright() as p:
        b = p.chromium.launch(headless=True, args=["--no-sandbox"])
        page = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        page.on("pageerror", lambda err: issues.append(f"PAGEERROR: {err}"))
        page.goto(url, wait_until="load")
        page.wait_for_function("() => window.__sceneReady === true", timeout=45000)

        for idx, ts in enumerate(sample_times, 1):
            page.evaluate("(t) => window.renderAt(t)", ts)
            r = page.evaluate("() => document.getElementById('pro-cap-wrap').getBoundingClientRect()")
            if r["top"] < 340 or r["bottom"] > 1520 or r["left"] < 70 or r["right"] > 1010:
                issues.append(f"Sample {idx} ({ts}s) caption outside safe zone: {r}")
            png = page.screenshot(type="png")
            im = Image.open(io.BytesIO(png)).convert("RGB")
            im.thumbnail((270, 480), Image.Resampling.LANCZOS)
            draw = ImageDraw.Draw(im)
            draw.rectangle([4, 4, 128, 26], fill=(31, 27, 24))
            draw.text((8, 7), f"S{idx:02d} {ts:05.2f}s", fill=(255, 255, 255))
            thumbs.append(im)

        b.close()

    sheet = Image.new("RGB", (4 * 270, 4 * 480), (246, 241, 234))
    for i, th in enumerate(thumbs[:16]):
        sheet.paste(th, ((i % 4) * 270, (i // 4) * 480))
    out_sheet = PROJ / "qa_contact_sheet.png"
    sheet.save(out_sheet)
    print(f"Saved QA contact sheet: {out_sheet} ({sheet.size})")
    if issues:
        print("ISSUES FOUND:", issues)
        raise SystemExit(1)
    print("ALL 16 PRO-CAPTION & VISUAL SAMPLES PASSED SAFE-ZONE QA!")


if __name__ == "__main__":
    main()
