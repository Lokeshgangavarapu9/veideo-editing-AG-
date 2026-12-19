"""Render 1080x1920 warm editorial thumbnail.png inside 05_exports/shorts/2026-12-18_05/."""

import functools
import http.server
import socketserver
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

PROJ = Path(__file__).resolve().parent
OUT_PNG = PROJ.parent.parent / "05_exports" / "shorts" / "2026-12-18_05" / "thumbnail.png"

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
  /* 1:1 Center Safe Band: y=410..1510 */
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
    background: rgba(251, 191, 36, 0.48);
    font-size: 24px;
    font-weight: 800;
    letter-spacing: 0.14em;
    color: #1F1B18;
    text-transform: uppercase;
  }
  .title {
    font-size: 82px;
    font-weight: 900;
    line-height: 1.04;
    letter-spacing: -0.025em;
    color: #1F1B18;
  }
  .title mark {
    background: rgba(251, 146, 160, 0.54);
    color: #1F1B18;
    padding: 2px 16px;
    border-radius: 10px;
  }
  .hero-scan {
    width: 920px;
    height: 430px;
    overflow: hidden;
    border-radius: 18px;
    box-shadow: 0 20px 50px rgba(31, 27, 24, 0.16);
  }
  .hero-scan img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
  }
  .bottom-tag {
    padding: 12px 28px;
    border-radius: 12px;
    background: rgba(125, 211, 252, 0.52);
    font-size: 32px;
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
    <div class="kicker">GPT-6.3 ASTRA · REAL TESTS</div>
    <div class="title">
      Shredded Docs<br/><mark>Recovered in 20m</mark>
    </div>
    <div class="hero-scan">
      <img src="assets/img/real/thijs_scan_clean.png" />
    </div>
    <div class="bottom-tag">+ DICE PHYSICS &amp; ENGINE AUDIO</div>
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
    (PROJ / "_thumb.html").write_text(HTML, encoding="utf-8")
    OUT_PNG.parent.mkdir(parents=True, exist_ok=True)
    handler = functools.partial(QuietHandler, directory=str(PROJ))
    srv = ThreadedServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{srv.server_address[1]}/_thumb.html"

    with sync_playwright() as p:
        b = p.chromium.launch(headless=True, args=["--no-sandbox"])
        page = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        page.goto(url, wait_until="load")
        page.wait_for_timeout(400)
        page.screenshot(path=str(OUT_PNG), type="png")
        b.close()
    (PROJ / "_thumb.html").unlink(missing_ok=True)
    print(f"Saved thumbnail: {OUT_PNG}")


if __name__ == "__main__":
    main()
