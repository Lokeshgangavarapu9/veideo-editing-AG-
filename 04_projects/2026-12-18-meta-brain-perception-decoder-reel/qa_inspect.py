"""Playwright QA inspector for full 53.20s Meta Brain Perception Decoder Short: checks caption safe-zone across all 16 caption windows & generates 4x4 contact sheet."""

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
    data = json.loads((PROJ / "TIMINGS.json").read_text(encoding="utf-8"))
    caps = data["captions"]

    handler = functools.partial(QuietHandler, directory=str(PROJ))
    srv = ThreadedServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{srv.server_address[1]}/index.html"

    thumbs = []
    issues = []

    with sync_playwright() as p:
        b = p.chromium.launch(headless=True, args=["--no-sandbox"])
        page = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        page.goto(url, wait_until="load")
        page.wait_for_function("() => window.__sceneReady === true", timeout=30000)

        for idx, c in enumerate(caps):
            mid = (c["s"] + c["e"]) / 2.0
            page.evaluate("(ts) => window.renderAt(ts)", mid)
            r = page.evaluate("() => document.getElementById('editorial-cap-wrap').getBoundingClientRect()")
            if c["l1"] and (r["top"] < 355 or r["bottom"] > 1450 or r["left"] < 90 or r["right"] > 990):
                issues.append(f"Caption {idx+1} ({mid:.2f}s) outside safe zone: {r}")
            png = page.screenshot(type="png")
            im = Image.open(io.BytesIO(png)).convert("RGB")
            im.thumbnail((270, 480), Image.Resampling.LANCZOS)
            draw = ImageDraw.Draw(im)
            draw.rectangle([4, 4, 128, 26], fill=(31, 27, 24))
            draw.text((8, 7), f"B{idx+1:02d} {mid:05.2f}s", fill=(255, 255, 255))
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
    print("ALL 16 BEATS PASSED SAFE-ZONE QA!")


if __name__ == "__main__":
    main()
