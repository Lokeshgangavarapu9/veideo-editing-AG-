"""Playwright QA inspector: verifies safe-zone bounds, zero overlaps, moving sequence pixel changes, and renders 18-shot contact sheet."""

import functools
import http.server
import io
import json
import socketserver
import threading
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageStat
from playwright.sync_api import sync_playwright

PROJ = Path(__file__).resolve().parent


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


class ThreadedServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True


def start_server(root: Path):
    handler = functools.partial(QuietHandler, directory=str(root))
    srv = ThreadedServer(("127.0.0.1", 0), handler)
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    return srv, srv.server_address[1]


def main():
    timings = json.loads((PROJ / "TIMINGS.json").read_text(encoding="utf-8"))
    shots = timings["shots"]

    srv, port = start_server(PROJ)
    url = f"http://127.0.0.1:{port}/index.html"

    thumbs = []
    layout_issues = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=["--no-sandbox"])
        page = browser.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        page.goto(url, wait_until="load")
        page.wait_for_function("() => window.__sceneReady === true", timeout=30000)

        motion_checks = [
            ("Shot 3 Vaibhav Hook", 5.5, 6.5),
            ("Shot 4 Anthropic Policy", 9.2, 10.2),
            ("Shot 5 ADB Terminal", 12.2, 13.2),
            ("Shot 11 Legal Download", 29.6, 30.6),
        ]
        for label, t1, t2 in motion_checks:
            page.evaluate("(ts) => window.renderAt(ts)", t1)
            b1 = page.screenshot(type="png")
            page.evaluate("(ts) => window.renderAt(ts)", t2)
            b2 = page.screenshot(type="png")
            im1 = Image.open(io.BytesIO(b1)).convert("RGB")
            im2 = Image.open(io.BytesIO(b2)).convert("RGB")
            diff = ImageChops.difference(im1, im2)
            crop_d = diff.crop((140, 500, 940, 1120))
            mean_diff = sum(ImageStat.Stat(crop_d).mean)
            print(f"MOTION CHECK [{label} {t1}s->{t2}s]: mean_rgb_diff={mean_diff:.2f}", flush=True)
            if mean_diff < 0.35:
                layout_issues.append(f"FROZEN VIDEO SUSPECTED at {label} (mean_diff={mean_diff:.2f})")

        for s in shots:
            mid = (s["start"] + s["end"]) / 2.0
            if s["id"] == 14:
                mid = 38.95  # capture revealed THE CATCH card after 0.30s dip
            page.evaluate("(ts) => window.renderAt(ts)", mid)
            png_bytes = page.screenshot(type="png")

            bounds = page.evaluate("""() => {
                const hud = document.getElementById('hud-badge').getBoundingClientRect();
                const stage = document.getElementById('stage-lane').getBoundingClientRect();
                const cap = document.getElementById('caption-box').getBoundingClientRect();
                return { hud, stage, cap };
            }""")

            hud = bounds["hud"]
            cap = bounds["cap"]
            if hud["top"] < 350 or hud["left"] < 90 or hud["right"] > 990:
                layout_issues.append(f"Shot {s['id']} HUD outside safe zone: {hud}")
            if cap["bottom"] > 1455 or cap["left"] < 90 or cap["right"] > 990:
                layout_issues.append(f"Shot {s['id']} Caption outside safe zone: {cap}")
            if hud["bottom"] > bounds["stage"]["top"]:
                layout_issues.append(f"Shot {s['id']} HUD overlaps stage!")
            if bounds["stage"]["bottom"] > cap["top"]:
                layout_issues.append(f"Shot {s['id']} Stage overlaps caption!")

            im = Image.open(io.BytesIO(png_bytes)).convert("RGB")
            im.thumbnail((270, 480), Image.Resampling.LANCZOS)
            draw = ImageDraw.Draw(im)
            draw.rectangle([4, 4, 150, 26], fill=(11, 15, 23))
            draw.text((8, 7), f"S{s['id']:02d} {mid:.2f}s", fill=(245, 158, 11))
            thumbs.append(im)

        browser.close()

    cols, rows = 6, 3
    w, h = 270, 480
    sheet = Image.new("RGB", (cols * w, rows * h), (11, 15, 23))
    for idx, th in enumerate(thumbs[:18]):
        r = idx // cols
        c = idx % cols
        sheet.paste(th, (c * w, r * h))

    out_sheet = PROJ / "qa_contact_sheet.png"
    sheet.save(out_sheet)
    print(f"Saved QA contact sheet: {out_sheet} ({sheet.size})")
    if layout_issues:
        print("LAYOUT ISSUES FOUND:")
        for issue in layout_issues:
            print(" -", issue)
        raise SystemExit(1)
    print("ALL 18 SHOTS PASSED BOUNDING-BOX SAFE-ZONE & MOTION CHECKS!")


if __name__ == "__main__":
    main()
