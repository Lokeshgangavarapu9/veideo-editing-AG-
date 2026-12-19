"""Render 1080x1920 high-CTR cover thumbnail.png inside 05_exports/shorts/2026-12-18_03/ using Playwright."""

import functools
import http.server
import socketserver
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

PROJ = Path(__file__).resolve().parent
OUT_PNG = PROJ.parent.parent / "05_exports" / "shorts" / "2026-12-18_03" / "thumbnail.png"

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
    background: #0B0F17;
    font-family: 'Inter', 'Segoe UI', system-ui, sans-serif;
    color: #F8FAFC;
  }
  .bg {
    position: fixed;
    inset: 0;
    width: 1080px;
    height: 1920px;
    object-fit: cover;
    filter: brightness(0.60) contrast(1.08);
  }
  .vignette {
    position: fixed;
    inset: 0;
    background:
      linear-gradient(180deg, rgba(6,9,15,0.90) 0%, rgba(11,15,23,0.34) 26%, rgba(11,15,23,0.34) 72%, rgba(6,9,15,0.94) 100%),
      radial-gradient(circle at 50% 48%, rgba(11,15,23,0.12) 30%, rgba(6,9,15,0.84) 100%);
  }
  /* Center 1:1 safe zone: y=420..1500 */
  .wrap {
    position: fixed;
    top: 420px;
    bottom: 420px;
    left: 72px;
    right: 72px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: space-between;
    text-align: center;
  }
  .kicker {
    display: inline-flex;
    align-items: center;
    gap: 12px;
    padding: 12px 28px;
    border-radius: 999px;
    background: rgba(11,15,23,0.90);
    border: 2px solid rgba(239,68,68,0.75);
    font-size: 25px;
    font-weight: 800;
    letter-spacing: 0.14em;
    color: #EF4444;
    text-transform: uppercase;
    box-shadow: 0 12px 36px rgba(0,0,0,0.65);
  }
  .title {
    font-size: 94px;
    font-weight: 900;
    line-height: 1.0;
    letter-spacing: -0.025em;
    text-transform: uppercase;
    text-shadow: 0 8px 34px rgba(0,0,0,0.94);
  }
  .title .red { color: #EF4444; }
  .title .cyan { color: #38BDF8; }
  .hero-frame {
    width: 820px;
    height: 460px;
    border-radius: 28px;
    overflow: hidden;
    border: 2.5px solid rgba(56,189,248,0.70);
    box-shadow: 0 28px 68px rgba(0,0,0,0.85), 0 0 42px rgba(239,68,68,0.22);
    position: relative;
  }
  .hero-frame img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: 32% 20%;
  }
  .badge-bottom {
    padding: 16px 34px;
    border-radius: 18px;
    background: rgba(11,15,23,0.90);
    border: 1.5px solid rgba(56,189,248,0.58);
    font-size: 32px;
    font-weight: 800;
    letter-spacing: 0.04em;
    color: #F8FAFC;
    box-shadow: 0 14px 40px rgba(0,0,0,0.72);
  }
  .badge-bottom span { color: #F59E0B; }
</style>
</head>
<body>
  <img class="bg" src="assets/img/ai/ai_abliteration_cut.png" />
  <div class="vignette"></div>
  <div class="wrap">
    <div class="kicker">ABLITERATED AI · NO RULES</div>
    <div class="title">
      <span class="red">ZERO GUARDRAILS</span><br/>
      <span class="cyan">100% OFFLINE</span>
    </div>
    <div class="hero-frame">
      <img src="assets/img/real/vaibhav_hero_frame.png" />
    </div>
    <div class="badge-bottom">1 VECTOR DELETED &rarr; <span>3 HIDDEN TRAPS</span></div>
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
