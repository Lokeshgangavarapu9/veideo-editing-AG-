"""Generate unified 47.200s 3-Mode Vertical index.html with exact Kokoro word_timings.json captions."""

import json
from pathlib import Path

PROJ = Path(__file__).resolve().parent
VO_TIMING = json.loads((PROJ / "assets" / "audio" / "vo_timing.json").read_text(encoding="utf-8"))
WORD_TIMINGS = json.loads((PROJ / "assets" / "audio" / "vo" / "word_timings.json").read_text(encoding="utf-8"))

# Build absolute pro_captions list aligned to trimmed vo_timing.json segment starts
seg_starts = {s["id"]: s["start"] for s in VO_TIMING["segments"] if s["id"] != "SILENCE_DIP"}
abs_captions = []
for seg in WORD_TIMINGS:
    sid = seg["id"]
    base = seg_starts[sid]
    for cap in seg["pro_captions"]:
        words = [
            {
                "word": w["word"],
                "start": round(base + w["start"], 3),
                "end": round(base + w["end"], 3),
            }
            for w in cap["words"]
        ]
        abs_captions.append({
            "seg": sid,
            "start": round(base + cap["start"], 3),
            "end": round(base + cap["end"], 3),
            "words": words,
        })

CAPTIONS_JSON = json.dumps(abs_captions)

HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1080px; height: 1920px; overflow: hidden;
    background: #F6F1EA;
    font-family: 'Inter', 'Segoe UI', system-ui, -apple-system, sans-serif;
    color: #1F1B18;
    -webkit-font-smoothing: antialiased;
  }}

  /* Shared clean warm cream background (#F6F1EA) — ZERO stark #FFFFFF flash */
  .paper-bg {{
    position: absolute; inset: 0; z-index: 0;
    background: #F6F1EA;
  }}
  .dot-grid {{
    position: absolute; inset: 0; z-index: 1; opacity: 0.25;
    background-image: radial-gradient(rgba(110, 98, 86, 0.28) 1.5px, transparent 1.5px);
    background-size: 40px 40px;
  }}
  .paper-grain {{
    position: absolute; inset: 0; z-index: 2; opacity: 0.13;
    mix-blend-mode: multiply;
    background-image: url("assets/img/paper_grain.png");
    background-repeat: repeat;
    pointer-events: none;
  }}

  /* Scene container */
  .scene {{
    position: absolute; inset: 0; z-index: 10;
    opacity: 0; visibility: hidden;
    overflow: hidden;
    will-change: opacity, transform;
  }}

  /* ===== MODE A: Full-Bleed Vertical Cinema + Follow-Cam ===== */
  .mode-a-video {{
    position: absolute; inset: 0; width: 1080px; height: 1920px;
    overflow: hidden; background: #1B1917;
  }}
  .mode-a-video img {{
    position: absolute; top: 0; left: 0;
    height: 1920px; width: auto; min-width: 1080px;
    max-width: none;
    object-fit: cover;
    transform-origin: center center;
    will-change: transform;
  }}
  .mode-a-scrim-top {{
    position: absolute; left: 0; right: 0; top: 0; height: 420px; z-index: 12;
    background: linear-gradient(180deg, rgba(16,14,12,0.72) 0%, rgba(16,14,12,0.22) 65%, rgba(16,14,12,0) 100%);
  }}
  .mode-a-scrim-bot {{
    position: absolute; left: 0; right: 0; bottom: 0; height: 760px; z-index: 12;
    background: linear-gradient(0deg, rgba(16,14,12,0.88) 0%, rgba(16,14,12,0.58) 55%, rgba(16,14,12,0) 100%);
  }}
  .mode-a-kicker {{
    position: absolute; top: 188px; left: 68px; z-index: 16;
    display: inline-flex; align-items: center; gap: 10px;
    padding: 12px 24px; border-radius: 999px;
    background: rgba(255, 255, 255, 0.94); color: #1F1B18;
    font-size: 22px; font-weight: 800; letter-spacing: 0.11em; text-transform: uppercase;
    box-shadow: 0 10px 28px rgba(0,0,0,0.24);
  }}
  .mode-a-kicker .dot {{
    width: 12px; height: 12px; border-radius: 50%; background: #EF4444;
  }}
  .mode-a-badge {{
    position: absolute; top: 266px; left: 68px; z-index: 16;
    font-size: 86px; font-weight: 900; line-height: 1.0; letter-spacing: -0.03em;
    color: #FFFFFF; text-shadow: 0 6px 26px rgba(0,0,0,0.46);
  }}
  .mode-a-badge mark {{
    background: #FDE047; color: #1F1B18; padding: 0 16px; border-radius: 12px;
  }}

  /* Close CTA End Card inside Mode A #s7 */
  .close-cta-wrap {{
    position: absolute; left: 68px; right: 68px; top: 196px; z-index: 18;
    display: flex; flex-direction: column; gap: 18px;
  }}
  .close-title {{
    font-size: 68px; font-weight: 900; line-height: 1.06; letter-spacing: -0.028em;
    color: #FFFFFF; text-shadow: 0 6px 26px rgba(0,0,0,0.52);
  }}
  .vs-pills {{
    display: flex; gap: 16px; margin-top: 8px;
  }}
  .vs-pill {{
    flex: 1; padding: 20px 22px; border-radius: 20px;
    background: rgba(255,255,255,0.95); color: #1F1B18;
    box-shadow: 0 12px 30px rgba(0,0,0,0.25);
  }}
  .vs-pill.alt {{
    background: #10B981; color: #FFFFFF;
  }}
  .vs-pill strong {{ display: block; font-size: 36px; font-weight: 900; letter-spacing: -0.02em; }}
  .vs-pill span {{ font-size: 20px; font-weight: 700; opacity: 0.86; text-transform: uppercase; letter-spacing: 0.05em; }}

  /* ===== MODE B: 55/45 Full-Width Editorial Split-Stage ===== */
  .mode-b-top {{
    position: absolute; top: 0; left: 0; width: 1080px; height: 1030px;
    overflow: hidden; background: #1B1917; z-index: 10;
  }}
  .mode-b-top img {{
    width: 100%; height: 100%; object-fit: cover; object-position: center center;
    transform-origin: center center; will-change: transform;
  }}
  .mode-b-divider {{
    position: absolute; top: 1026px; left: 0; width: 1080px; height: 10px; z-index: 15;
    background: linear-gradient(90deg, #0EA5E9 0%, #10B981 55%, #F59E0B 100%);
  }}
  .mode-b-bot {{
    position: absolute; top: 1036px; left: 0; width: 1080px; height: 884px; z-index: 11;
    background: #F6F1EA;
    padding: 46px 68px 0;
  }}
  .step-pills {{
    display: flex; gap: 12px; margin-bottom: 24px;
  }}
  .step-pill {{
    padding: 9px 20px; border-radius: 999px;
    font-size: 20px; font-weight: 800; letter-spacing: 0.07em; text-transform: uppercase;
    background: rgba(31, 27, 24, 0.08); color: #6B625A;
  }}
  .step-pill.active {{
    background: #1F1B18; color: #FFFFFF;
  }}
  .mode-b-hero {{
    font-size: 98px; font-weight: 900; line-height: 0.98; letter-spacing: -0.032em;
    color: #1F1B18; margin-bottom: 14px;
  }}
  .mode-b-hero .hl-blue {{ background: #BAE6FD; padding: 0 14px; border-radius: 12px; }}
  .mode-b-hero .hl-amber {{ background: #FDE68A; padding: 0 14px; border-radius: 12px; }}
  .mode-b-sub {{
    font-size: 34px; font-weight: 700; line-height: 1.24; color: #4A433D;
    max-width: 920px;
  }}

  /* ===== MODE C: Full-Canvas Kinetic Editorial ===== */
  .mode-c-wrap {{
    position: absolute; inset: 0; z-index: 12;
    padding: 230px 68px 470px;
    display: flex; flex-direction: column; justify-content: center; gap: 30px;
  }}
  .c-kicker {{
    align-self: flex-start;
    padding: 10px 24px; border-radius: 999px;
    font-size: 22px; font-weight: 800; letter-spacing: 0.12em; text-transform: uppercase;
    color: #1F1B18; background: #FDE68A;
  }}
  .c-kicker.green {{ background: #A7F3D0; }}
  .c-kicker.sky {{ background: #BAE6FD; }}

  /* Editorial Quote Card (#s4 VoiceOS) */
  .quote-card {{
    background: #FFFFFF; border-radius: 28px; padding: 44px 46px;
    border-left: 12px solid #EF4444;
    box-shadow: 0 24px 56px rgba(31, 27, 24, 0.10), 0 4px 12px rgba(31, 27, 24, 0.05);
  }}
  .quote-mark {{
    font-size: 28px; font-weight: 900; color: #EF4444; letter-spacing: 0.08em;
    text-transform: uppercase; margin-bottom: 14px;
  }}
  .quote-text {{
    font-size: 56px; font-weight: 900; line-height: 1.12; letter-spacing: -0.025em;
    color: #111111;
  }}
  .quote-text mark {{
    background: #FECACA; color: #111111; padding: 2px 10px; border-radius: 8px;
    mix-blend-mode: multiply;
  }}
  .quote-meta {{
    margin-top: 22px; font-size: 26px; font-weight: 700; color: #57504A;
  }}
  .fund-callout {{
    display: flex; align-items: center; justify-content: space-between;
    background: #1F1B18; color: #FFFFFF; border-radius: 22px; padding: 28px 36px;
    box-shadow: 0 18px 40px rgba(31,27,24,0.16);
  }}
  .fund-callout .num {{
    font-size: 68px; font-weight: 900; color: #FDE047; letter-spacing: -0.03em;
  }}
  .fund-callout .lbl {{
    font-size: 28px; font-weight: 700; line-height: 1.25; text-align: right; max-width: 520px;
  }}

  /* Freefall Stats (#s5) */
  .hero-stat-row {{
    display: flex; align-items: baseline; justify-content: space-between; gap: 20px;
  }}
  .giant-num {{
    font-size: 132px; font-weight: 900; line-height: 0.94; letter-spacing: -0.04em;
    color: #1F1B18;
  }}
  .giant-num.green {{ color: #059669; }}
  .giant-unit {{
    font-size: 36px; font-weight: 800; color: #57504A; line-height: 1.15; max-width: 440px;
  }}
  .bar-stack {{
    display: flex; flex-direction: column; gap: 22px; margin-top: 10px;
  }}
  .bar-item {{ display: flex; flex-direction: column; gap: 10px; }}
  .bar-hdr {{
    display: flex; justify-content: space-between;
    font-size: 28px; font-weight: 800; color: #1F1B18;
  }}
  .bar-track {{
    width: 944px; height: 52px; border-radius: 16px;
    background: rgba(31, 27, 24, 0.08); overflow: hidden;
  }}
  .bar-fill {{
    height: 100%; border-radius: 16px; transform-origin: left center;
  }}
  .bar-fill.skydive {{ background: #1F1B18; width: 0%; }}
  .bar-fill.freefall {{ background: linear-gradient(90deg, #10B981, #059669); width: 0%; }}

  /* 3-row Comparison Card (#s6) */
  .cmp-card {{
    background: #FFFFFF; border-radius: 28px; overflow: hidden;
    box-shadow: 0 22px 54px rgba(31, 27, 24, 0.10);
    border: 1.5px solid rgba(31, 27, 24, 0.08);
  }}
  .cmp-hdr {{
    display: grid; grid-template-columns: 1.1fr 1fr 1fr;
    padding: 24px 32px; background: #1F1B18; color: #FFFFFF;
    font-size: 24px; font-weight: 800; letter-spacing: 0.06em; text-transform: uppercase;
  }}
  .cmp-row {{
    display: grid; grid-template-columns: 1.1fr 1fr 1fr; align-items: center;
    padding: 32px 32px; border-bottom: 1.5px solid rgba(31,27,24,0.08);
    font-size: 32px; font-weight: 800;
  }}
  .cmp-row:last-child {{ border-bottom: none; }}
  .cmp-row .k {{ color: #57504A; font-size: 26px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.04em; }}
  .cmp-row .v-bad {{ color: #1F1B18; }}
  .cmp-row .v-good {{ color: #059669; font-weight: 900; }}

  /* ===== PRO WORD-SYNCED CAPTIONS (Strict Safe Zone: bottom 430px → y ~1360-1490) ===== */
  #pro-cap-wrap {{
    position: absolute; left: 90px; right: 90px; bottom: 445px; z-index: 40;
    display: flex; justify-content: center; align-items: center;
    min-height: 92px; pointer-events: none;
  }}
  #pro-cap {{
    display: flex; flex-wrap: wrap; justify-content: center; align-items: center; gap: 10px 14px;
    padding: 14px 28px; border-radius: 22px;
    font-size: 48px; font-weight: 900; line-height: 1.12; letter-spacing: -0.02em;
    text-align: center;
    transition: none;
  }}
  #pro-cap.on-dark {{
    background: rgba(16, 14, 12, 0.80);
    color: rgba(255, 255, 255, 0.72);
    box-shadow: 0 12px 32px rgba(0, 0, 0, 0.34);
  }}
  #pro-cap.on-light {{
    background: rgba(255, 255, 255, 0.90);
    color: rgba(31, 27, 24, 0.44);
    box-shadow: 0 10px 26px rgba(31, 27, 24, 0.10);
    border: 1.5px solid rgba(31, 27, 24, 0.06);
  }}
  #pro-cap .w {{
    display: inline-block; padding: 0 4px; border-radius: 8px;
    transform-origin: center center;
  }}
  #pro-cap.on-dark .w.active {{
    color: #1F1B18; background: #FDE047; transform: scale(1.06);
  }}
  #pro-cap.on-dark .w.done {{
    color: #FFFFFF;
  }}
  #pro-cap.on-light .w.active {{
    color: #1F1B18; background: #FDE68A; transform: scale(1.06);
  }}
  #pro-cap.on-light .w.done {{
    color: #1F1B18;
  }}
  /* Top progress bar */
  .prog-track {{
    position: absolute; top: 0; left: 0; right: 0; height: 8px; z-index: 50;
    background: rgba(31,27,24,0.10);
  }}
  #prog-bar {{
    height: 100%; width: 0%;
    background: linear-gradient(90deg, #F59E0B, #10B981, #0EA5E9);
  }}
</style>
</head>
<body>
  <div class="paper-bg"></div>
  <div class="dot-grid"></div>
  <div class="paper-grain"></div>
  <div class="prog-track"><div id="prog-bar"></div></div>

  <!-- SCENE 1: Mode A Hook (0.000 - 6.254s) -->
  <div id="s1" class="scene">
    <div class="mode-a-video">
      <img id="img-s1" src="assets/clips/hook_cal/frame_0001.jpg" />
    </div>
    <div class="mode-a-scrim-top"></div>
    <div class="mode-a-scrim-bot"></div>
    <div class="mode-a-kicker"><span class="dot"></span>OPENAI · SKYDIVE MAC</div>
    <div class="mode-a-badge"><mark>26×</mark> Faster<br/>Voice Control</div>
  </div>

  <!-- SCENE 2: Mode B Split-Stage (6.254 - 12.829s) -->
  <div id="s2" class="scene">
    <div class="mode-b-top">
      <img id="img-s2" src="assets/clips/demo_mac/frame_0001.jpg" />
    </div>
    <div class="mode-b-divider"></div>
    <div class="mode-b-bot">
      <div class="step-pills">
        <div class="step-pill active">01 · LIVE VIDEO</div>
        <div class="step-pill">02 · GPT-6</div>
        <div class="step-pill">03 · 300 CLICKS</div>
      </div>
      <div class="mode-b-hero"><span class="hl-blue">300/min</span></div>
      <div class="mode-b-sub">Continuous live desktop video + raw audio straight into GPT-6. Zero slow screenshots.</div>
    </div>
  </div>

  <!-- SCENE 3: Mode B Split-Stage (12.829 - 18.640s) -->
  <div id="s3" class="scene">
    <div class="mode-b-top">
      <img id="img-s3" src="assets/clips/demo_map/frame_0001.jpg" />
    </div>
    <div class="mode-b-divider"></div>
    <div class="mode-b-bot">
      <div class="step-pills">
        <div class="step-pill">01 · LIVE VIDEO</div>
        <div class="step-pill active">02 · CTRL+SPACE</div>
        <div class="step-pill active">03 · PRO TIER</div>
      </div>
      <div class="mode-b-hero"><span class="hl-amber">$500</span>/mo</div>
      <div class="mode-b-sub">Shortcut over any Mac app — gated behind ChatGPT Pro ($100–$500/mo) & Business Premium.</div>
    </div>
  </div>

  <!-- SCENE 4: Mode C VoiceOS Quote Card + OpenAI $400M Fund (18.640 - 29.129s) -->
  <div id="s4" class="scene">
    <div class="mode-c-wrap">
      <div class="c-kicker">STARTUP SHOCK · DEC 14, 2026</div>
      <div class="quote-card" id="s4-quote">
        <div class="quote-mark">VoiceOS Co-Founder · Live Keynote</div>
        <div class="quote-text">“<mark>6 months of work</mark> vanishes overnight.”</div>
        <div class="quote-meta">Record cancellations · panic VC calls · viral clip</div>
      </div>
      <div class="fund-callout" id="s4-fund">
        <div class="num">$400M</div>
        <div class="lbl">OpenAI’s own 2nd startup fund — backing AI apps while competing head-on.</div>
      </div>
    </div>
  </div>

  <!-- SCENE 5: Mode C Freefall Twist (29.129 - 37.192s) -->
  <div id="s5" class="scene">
    <div class="mode-c-wrap">
      <div class="c-kicker green">THE PLOT TWIST · OPEN SOURCE</div>
      <div class="hero-stat-row">
        <div class="giant-num green" id="s5-min">30m</div>
        <div class="giant-unit">1 developer used Skydive itself to clone it</div>
      </div>
      <div class="bar-stack">
        <div class="bar-item">
          <div class="bar-hdr"><span>OpenAI Skydive (Pro)</span><span>$100–$500/mo</span></div>
          <div class="bar-track"><div class="bar-fill skydive" id="bar-sky"></div></div>
        </div>
        <div class="bar-item">
          <div class="bar-hdr"><span>Freefall (MIT GitHub)</span><span id="s5-stars">~30,000 ★</span></div>
          <div class="bar-track"><div class="bar-fill freefall" id="bar-free"></div></div>
        </div>
      </div>
      <div class="mode-b-sub" style="margin-top:6px;">Repo: <strong>walidboulanouar/freefall</strong> · macOS + Win/Linux preview</div>
    </div>
  </div>

  <!-- SCENE 6: Mode C 3-Row Comparison Card (37.192 - 42.279s) -->
  <div id="s6" class="scene">
    <div class="mode-c-wrap">
      <div class="c-kicker sky">HEAD-TO-HEAD</div>
      <div class="cmp-card" id="s6-card">
        <div class="cmp-hdr">
          <div>Feature</div>
          <div>Skydive</div>
          <div>Freefall</div>
        </div>
        <div class="cmp-row">
          <div class="k">License</div>
          <div class="v-bad">Closed</div>
          <div class="v-good">MIT Open</div>
        </div>
        <div class="cmp-row">
          <div class="k">Models</div>
          <div class="v-bad">OpenAI Only</div>
          <div class="v-good">Any + Ollama</div>
        </div>
        <div class="cmp-row">
          <div class="k">Cost</div>
          <div class="v-bad">$100–$500/mo</div>
          <div class="v-good">$0 Free</div>
        </div>
      </div>
    </div>
  </div>

  <!-- SCENE 7: Mode A Close + Animated CTA (42.279 - 47.200s) -->
  <div id="s7" class="scene">
    <div class="mode-a-video">
      <img id="img-s7" src="assets/clips/demo_orbs/frame_0001.jpg" />
    </div>
    <div class="mode-a-scrim-top"></div>
    <div class="mode-a-scrim-bot"></div>
    <div class="close-cta-wrap" id="s7-cta">
      <div class="close-title">Which one are you running?</div>
      <div class="vs-pills">
        <div class="vs-pill"><strong>Skydive</strong><span>Fastest Cloud</span></div>
        <div class="vs-pill alt"><strong>Freefall</strong><span>Free & Open</span></div>
      </div>
    </div>
  </div>

  <!-- PRO WORD-SYNCED CAPTIONS -->
  <div id="pro-cap-wrap">
    <div id="pro-cap" class="on-dark"></div>
  </div>

<script>
  const DURATION = 47.200;
  const CLIP_FRAMES = 195;
  const CAPTIONS = {CAPTIONS_JSON};

  const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
  const lerp = (a, b, t) => a + (b - a) * t;
  const easeOut = t => 1 - Math.pow(1 - clamp(t, 0, 1), 3);

  function frameSrc(dir, tLocal, fps=30) {{
    const idx = Math.min(CLIP_FRAMES, Math.max(1, Math.floor(tLocal * fps) + 1));
    return `assets/clips/${{dir}}/frame_${{String(idx).padStart(4, '0')}}.jpg`;
  }}

  const scenes = [
    {{ id: 's1', start: 0.000, end: 6.254, darkCap: true }},
    {{ id: 's2', start: 6.254, end: 12.829, darkCap: false }},
    {{ id: 's3', start: 12.829, end: 18.640, darkCap: false }},
    {{ id: 's4', start: 18.640, end: 29.129, darkCap: false }},
    {{ id: 's5', start: 29.129, end: 37.192, darkCap: false }},
    {{ id: 's6', start: 37.192, end: 42.279, darkCap: false }},
    {{ id: 's7', start: 42.279, end: 47.200, darkCap: true }},
  ];

  // Preload helper so frames never flicker white
  const imgEls = {{
    s1: document.getElementById('img-s1'),
    s2: document.getElementById('img-s2'),
    s3: document.getElementById('img-s3'),
    s7: document.getElementById('img-s7'),
  }};
  const lastSrc = {{}};
  function setImg(key, src) {{
    if (lastSrc[key] !== src) {{
      imgEls[key].src = src;
      lastSrc[key] = src;
    }}
  }}

  function updateCaption(t, darkMode) {{
    const capEl = document.getElementById('pro-cap');
    capEl.className = darkMode ? 'on-dark' : 'on-light';
    let active = null;
    for (let i = 0; i < CAPTIONS.length; i++) {{
      const c = CAPTIONS[i];
      if (t >= c.start - 0.06 && t <= c.end + 0.14) {{ active = c; break; }}
    }}
    if (!active) {{
      capEl.style.opacity = '0';
      return;
    }}
    capEl.style.opacity = '1';
    capEl.innerHTML = active.words.map(w => {{
      let cls = 'w';
      if (t >= w.start && t <= w.end + 0.05) cls += ' active';
      else if (t > w.end + 0.05) cls += ' done';
      return `<span class="${{cls}}">${{w.word}}</span>`;
    }}).join('');
  }}

  window.renderAt = function(tRaw) {{
    const t = clamp(tRaw, 0, DURATION);
    document.getElementById('prog-bar').style.width = `${{(t / DURATION) * 100}}%`;

    let darkCap = false;
    scenes.forEach(s => {{
      const el = document.getElementById(s.id);
      const active = (t >= s.start && t < s.end) || (s.id === 's7' && t >= s.start);
      if (!active) {{
        el.style.opacity = '0';
        el.style.visibility = 'hidden';
        return;
      }}
      el.style.visibility = 'visible';
      const local = t - s.start;
      const enter = 1;
      el.style.opacity = '1';
      if (s.darkCap) darkCap = true;

      if (s.id === 's1') {{
        // Stay on bright macOS calendar + Skydive cursor frames (42..102) from frame 0!
        const fIdx = Math.min(102, Math.max(42, 42 + Math.floor(local * 10)));
        setImg('s1', `assets/clips/hook_cal/frame_${{String(fIdx).padStart(4, '0')}}.jpg`);
        const panX = lerp(-420, -860, clamp(local / 6.2, 0, 1));
        const sc = lerp(1.02, 1.07, clamp(local / 6.2, 0, 1));
        imgEls.s1.style.transform = `translate3d(${{panX}}px, 0, 0) scale(${{sc}})`;
      }} else if (s.id === 's2') {{
        setImg('s2', frameSrc('demo_mac', local, 29));
        const sc = lerp(1.00, 1.06, clamp(local / 6.5, 0, 1));
        imgEls.s2.style.transform = `scale(${{sc}})`;
      }} else if (s.id === 's3') {{
        setImg('s3', frameSrc('demo_map', local, 30));
        const sc = lerp(1.00, 1.06, clamp(local / 5.8, 0, 1));
        imgEls.s3.style.transform = `scale(${{sc}})`;
      }} else if (s.id === 's4') {{
        const q = document.getElementById('s4-quote');
        const f = document.getElementById('s4-fund');
        const qp = easeOut(local / 0.45);
        q.style.transform = `translateY(${{lerp(42, 0, qp)}}px)`;
        q.style.opacity = String(qp);
        const fp = easeOut((local - 4.4) / 0.50);
        f.style.transform = `translateY(${{lerp(40, 0, fp)}}px)`;
        f.style.opacity = String(clamp(fp, 0, 1));
      }} else if (s.id === 's5') {{
        const mp = easeOut(local / 0.55);
        const mVal = Math.round(lerp(1, 30, mp));
        document.getElementById('s5-min').textContent = `${{mVal}}m`;
        const bSky = easeOut((local - 0.6) / 0.9);
        const bFree = easeOut((local - 2.2) / 1.4);
        document.getElementById('bar-sky').style.width = `${{lerp(0, 62, bSky)}}%`;
        document.getElementById('bar-free').style.width = `${{lerp(0, 96, bFree)}}%`;
        const stars = Math.round(lerp(100, 29800, bFree));
        document.getElementById('s5-stars').textContent = `~${{stars.toLocaleString()}} ★`;
      }} else if (s.id === 's6') {{
        const cp = easeOut(local / 0.42);
        const card = document.getElementById('s6-card');
        card.style.transform = `translateY(${{lerp(36, 0, cp)}}px) scale(${{lerp(0.97, 1.0, cp)}})`;
        card.style.opacity = String(cp);
      }} else if (s.id === 's7') {{
        setImg('s7', frameSrc('demo_orbs', local, 30));
        // Pan cleanly across the 4 glowing neon wireframe orbs (right half of 3413px wide frame)
        const panX = lerp(-1820, -2140, clamp(local / 4.9, 0, 1));
        const sc = lerp(1.01, 1.06, clamp(local / 4.9, 0, 1));
        imgEls.s7.style.transform = `translate3d(${{panX}}px, 0, 0) scale(${{sc}})`;
        const cp = easeOut(local / 0.35);
        const cta = document.getElementById('s7-cta');
        cta.style.transform = `translateY(${{lerp(24, 0, cp)}}px)`;
        cta.style.opacity = String(cp);
      }}
    }});

    updateCaption(t, darkCap);
  }};

  window.__sceneReady = true;
  window.renderAt(0.0);
</script>
</body>
</html>
"""

(PROJ / "index.html").write_text(HTML, encoding="utf-8")
print(f"Wrote index.html ({len(abs_captions)} pro captions, 47.200s unified timeline)")
