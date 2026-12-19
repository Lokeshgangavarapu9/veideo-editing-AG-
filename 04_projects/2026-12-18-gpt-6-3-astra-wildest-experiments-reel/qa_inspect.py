"""QA inspector for Video 06 (GPT-6.3 Astra): checks Pro Caption safe zones across 16 sample timestamps & builds 4x4 contact sheet."""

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
    handler = functools.partial(QuietHandler, directory=str(PROJ))
    srv = ThreadedServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{srv.server_address[1]}/index.html"

    # 16 evenly representative moments spanning all 7 shots + 0.28s drop
    sample_times = [0.6, 2.5, 4.3, 6.5, 8.8, 11.5, 16.0, 19.8, 23.2, 26.8, 30.5, 34.5, 36.5, 39.2, 43.0, 48.2]
    thumbs = []
    issues = []

    with sync_playwright() as p:
        b = p.chromium.launch(headless=True, args=["--no-sandbox"])
        page = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        page.goto(url, wait_until="load")
        page.wait_for_function("() => window.__sceneReady === true", timeout=30000)

        for idx, ts in enumerate(sample_times, 1):
            page.evaluate("(t) => window.renderAt(t)", ts)
            r = page.evaluate("() => document.getElementById('pro-cap-wrap').getBoundingClientRect()")
            if r["top"] < 355 or r["bottom"] > 1450 or r["left"] < 90 or r["right"] > 990:
                issues.append(f"Sample {idx} ({ts}s) outside safe zone: {r}")
            png = page.screenshot(type="png")
            im = Image.open(io.BytesIO(png)).convert("RGB")
            im.thumbnail((270, 480), Image.Resampling.LANCZOS)
            draw = ImageDraw.Draw(im)
            draw.rectangle([4, 4, 124, 26], fill=(31, 27, 24))
            draw.text((8, 7), f"S{idx:02d} {ts:05.2f}s", fill=(255, 255, 255))
            thumbs.append(im)

        b.close()

    sheet = Image.new("RGB", (4 * 270, 4 * 480), (247, 237, 226))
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
