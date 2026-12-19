"""Render 1080x1920 clean neutral cream #F6F1EA thumbnail.png for Video 10 (OpenAI Skydive vs Freefall)."""

import functools
import http.server
import socketserver
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

PROJ = Path(__file__).resolve().parent
OUT_PNG = PROJ.parent.parent / "05_exports" / "shorts" / "2026-12-19_02" / "thumbnail.png"

HTML = """<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8" />
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 1080px; height: 1920px; overflow: hidden;
    background: #F6F1EA; font-family: 'Inter', 'Segoe UI', system-ui, sans-serif; color: #1F1B18;
  }
  .cream-bg { position: absolute; inset: 0; background: #F6F1EA; z-index: 0; }
  .dot-grid {
    position: absolute; inset: 0; opacity: 0.24; z-index: 0;
    background-image: radial-gradient(rgba(120, 108, 96, 0.26) 1.5px, transparent 1.5px);
    background-size: 40px 40px;
  }
  .grain {
    position: absolute; inset: 0; opacity: 0.14; z-index: 0; mix-blend-mode: multiply;
    background-image: url("assets/img/paper_grain.png"); background-repeat: repeat;
  }
  .wrap {
    position: relative; z-index: 10; height: 1240px; margin: 330px 56px 0;
    display: flex; flex-direction: column; align-items: center; justify-content: space-between; text-align: center;
  }
  .kicker {
    padding: 12px 28px; border-radius: 999px; background: rgba(251, 191, 36, 0.60);
    font-size: 24px; font-weight: 800; letter-spacing: 0.12em; color: #1F1B18; text-transform: uppercase;
  }
  .title {
    font-size: 76px; font-weight: 900; line-height: 1.08; letter-spacing: -0.028em; color: #1F1B18;
  }
  .title mark {
    background: #86EFAC; color: #1F1B18; padding: 2px 18px; border-radius: 10px;
  }
  .hero-card {
    width: 968px; height: 610px; border-radius: 26px; overflow: hidden;
    background: #1A1816;
    box-shadow: 0 28px 60px rgba(31, 27, 24, 0.18), 0 4px 14px rgba(31, 27, 24, 0.10);
    border: 2px solid rgba(31, 27, 24, 0.10);
  }
  .hero-card img {
    width: 100%; height: 100%; object-fit: cover; object-position: center center; display: block;
  }
  .sub-stats {
    display: flex; gap: 18px; justify-content: center; width: 100%;
  }
  .pill {
    flex: 1; padding: 18px 14px; border-radius: 18px; background: #FFFFFF;
    border: 1.5px solid rgba(31, 27, 24, 0.08);
    box-shadow: 0 8px 24px rgba(31, 27, 24, 0.06);
  }
  .pill strong { display: block; font-size: 40px; font-weight: 900; color: #1F1B18; letter-spacing: -0.02em; }
  .pill span { font-size: 20px; font-weight: 700; color: #6B625A; text-transform: uppercase; letter-spacing: 0.06em; }
  .bottom-tag {
    padding: 14px 30px; border-radius: 14px; background: rgba(125, 211, 252, 0.65);
    font-size: 28px; font-weight: 900; letter-spacing: -0.01em; color: #1F1B18;
  }
</style>
</head>
<body>
  <div class="cream-bg"></div>
  <div class="dot-grid"></div>
  <div class="grain"></div>
  <div class="wrap">
    <div class="kicker">OPENAI SKYDIVE · OPEN-SOURCE FREEFALL</div>
    <div class="title">
      Mac Voice AI.<br/><mark>Cloned</mark> in 30 Min.
    </div>
    <div class="hero-card">
      <img src="assets/clips/demo_orbs/frame_0120.jpg" />
    </div>
    <div class="sub-stats">
      <div class="pill"><strong>26×</strong><span>Skydive Speed</span></div>
      <div class="pill"><strong>$500</strong><span>Pro / Month</span></div>
      <div class="pill"><strong>~30K</strong><span>Freefall Stars</span></div>
    </div>
    <div class="bottom-tag">MIT OPEN SOURCE · ANY MODEL · $0/MO</div>
  </div>
</body>
</html>
"""


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


class ThreadedServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True


def main():
    OUT_PNG.parent.mkdir(parents=True, exist_ok=True)
    tmp_html = PROJ / "_thumb_tmp.html"
    tmp_html.write_text(HTML, encoding="utf-8")
    try:
        handler = functools.partial(QuietHandler, directory=str(PROJ))
        srv = ThreadedServer(("127.0.0.1", 0), handler)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        url = f"http://127.0.0.1:{srv.server_address[1]}/_thumb_tmp.html"
        with sync_playwright() as p:
            b = p.chromium.launch(headless=True, args=["--no-sandbox"])
            page = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
            page.goto(url, wait_until="load")
            page.wait_for_timeout(400)
            page.screenshot(path=str(OUT_PNG), type="png")
            b.close()
    finally:
        if tmp_html.exists():
            tmp_html.unlink()
    print(f"Saved thumbnail -> {OUT_PNG}")


if __name__ == "__main__":
    main()
