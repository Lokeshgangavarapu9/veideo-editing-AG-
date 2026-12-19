"""Render 1080x1920 warm editorial thumbnail.png inside 05_exports/shorts/2026-12-18_04/."""

import functools
import http.server
import socketserver
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

PROJ = Path(__file__).resolve().parent
OUT_PNG = PROJ.parent.parent / "05_exports" / "shorts" / "2026-12-18_04" / "thumbnail.png"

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
  .mri {
    position: fixed;
    inset: 0;
    width: 1080px;
    height: 1920px;
    object-fit: cover;
    transform: translateY(110px) scale(0.90);
    mix-blend-mode: multiply;
    opacity: 0.94;
  }
  /* 1:1 Center Safe Band: y=420..1500 */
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
    background: rgba(251, 191, 36, 0.45);
    font-size: 24px;
    font-weight: 800;
    letter-spacing: 0.14em;
    color: #1F1B18;
    text-transform: uppercase;
  }
  .title {
    font-size: 86px;
    font-weight: 900;
    line-height: 1.04;
    letter-spacing: -0.025em;
    text-transform: uppercase;
    color: #1F1B18;
  }
  .title mark {
    background: rgba(125, 211, 252, 0.56);
    color: #1F1B18;
    padding: 2px 16px;
    border-radius: 10px;
  }
  .bottom-tag {
    padding: 12px 28px;
    border-radius: 12px;
    background: rgba(251, 146, 160, 0.46);
    font-size: 32px;
    font-weight: 900;
    letter-spacing: -0.01em;
    text-transform: uppercase;
    color: #1F1B18;
  }
</style>
</head>
<body>
  <div class="warm-bg"></div>
  <div class="grain"></div>
  <img class="mri" src="assets/img/ai/plate_01_mri_clean.png" />
  <div class="wrap">
    <div class="kicker">META FAIR · 113,000 BRAIN HOURS</div>
    <div class="title">
      MOVIE SCENES FROM<br/><mark>BRAIN SCANS</mark>
    </div>
    <div style="height:490px;"></div>
    <div class="bottom-tag">WHAT IT CAN (AND CAN'T) READ</div>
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
