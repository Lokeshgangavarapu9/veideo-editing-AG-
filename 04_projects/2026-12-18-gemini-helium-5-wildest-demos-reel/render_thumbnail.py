"""Render 1080x1920 warm editorial thumbnail.png inside 05_exports/shorts/2026-12-18_07/."""

import functools
import http.server
import socketserver
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

PROJ = Path(__file__).resolve().parent
OUT_PNG = PROJ.parent.parent / "05_exports" / "shorts" / "2026-12-18_07" / "thumbnail.png"

HTML = """<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8" />
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 1080px;
    height: 1920px;
    overflow: hidden;
    background: #F7EDE2;
    font-family: 'Inter', 'Segoe UI', system-ui, sans-serif;
    color: #1F1B18;
  }
  .warm-bg {
    position: fixed;
    inset: 0;
    background:
      radial-gradient(circle at 22% 28%, rgba(253,200,185,0.75), transparent 55%),
      radial-gradient(circle at 80% 72%, rgba(254,215,170,0.68), transparent 55%),
      linear-gradient(155deg, #F7EDE2 0%, #FCEEE8 48%, #FAF0E6 100%);
  }
  .grain {
    position: fixed;
    inset: 0;
    opacity: 0.34;
    background-image: url("assets/img/paper_grain.png");
    background-repeat: repeat;
  }
  .wrap {
    position: fixed;
    top: 410px;
    bottom: 410px;
    left: 72px;
    right: 72px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: space-between;
    text-align: center;
  }
  .kicker {
    padding: 10px 26px;
    border-radius: 999px;
    background: rgba(251, 191, 36, 0.52);
    font-size: 24px;
    font-weight: 800;
    letter-spacing: 0.14em;
    color: #1F1B18;
    text-transform: uppercase;
  }
  .title {
    font-size: 76px;
    font-weight: 900;
    line-height: 1.05;
    letter-spacing: -0.025em;
    color: #1F1B18;
  }
  .title mark {
    background: rgba(251, 146, 160, 0.56);
    color: #1F1B18;
    padding: 2px 16px;
    border-radius: 10px;
  }
  .hero-clip {
    width: 920px;
    height: 480px;
    overflow: hidden;
    border-radius: 20px;
    box-shadow: 0 20px 50px rgba(31, 27, 24, 0.16);
  }
  .hero-clip img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
  }
  .bottom-tag {
    padding: 12px 28px;
    border-radius: 12px;
    background: rgba(134, 239, 172, 0.56);
    font-size: 30px;
    font-weight: 900;
    letter-spacing: -0.01em;
    color: #1F1B18;
  }
</style>
</head>
<body>
  <div class="warm-bg"></div>
  <div class="grain"></div>
  <div class="wrap">
    <div class="kicker">GEMINI HELIUM · OFFICIAL DEMOS</div>
    <div class="title">
      5 Insane Builds<br/><mark>From One Model</mark>
    </div>
    <div class="hero-clip">
      <img src="assets/clips/dino/frame_0090.jpg" />
    </div>
    <div class="bottom-tag">ROBOT · 25-AGENT SWARM · 34-SLIDE FILM</div>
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
