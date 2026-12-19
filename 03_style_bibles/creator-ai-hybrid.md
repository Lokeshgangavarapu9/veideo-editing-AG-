# Style Bible: Creator Editorial (`creator-ai-hybrid`) — Default for Reels & Shorts

> **GOLDEN MASTER FORMAT (HOST-APPROVED & LOCKED — MATCH THIS EXACT FORMAT ON EVERY FUTURE REEL):**
> Model every new Short/Reel directly on our locked benchmark build **`05_exports/shorts/2026-12-19/2026-12-19-gemini-helium-agent-security.mp4`** (`04_projects/2026-12-19-gemini-helium-agent-security-reel/index.html`):
> 1. **Opening Hook (`0:00–0:06`, Mode A — 100% Full-Bleed Vertical Follow-Cam):** Live primary demo filling 100% of `1080×1920` edge-to-edge + smooth cursor/action pan + sleek lower-third dark gradient scrim behind bold hook stat & Pro Captions.
> 2. **Core Demo Beats (`0:06–0:20`, Mode B — 55/45 Full-Width Edge-to-Edge Split-Stage):** Live demo 100% edge-to-edge across the top 55% (`1080×1050px`, zero side margins) separated by a crisp colored accent divider line from the bottom 45% clean warm paper (`#F6F1EA`) holding section badge + progressive step pills + Pro Captions.
> 3. **Visual Peak (`0:20–0:25`, Mode A — Full-Bleed Showcase):** Full-screen centered product/3D/demo payoff with zero floating box borders.
> 4. **Proof Stats & Payoff (`0:25–0:45`, Mode C — Full-Canvas Kinetic Editorial):** Giant `110–140px` hero numbers, full-width `940px` animated bars, and clean 3-row summary cards breathing directly on `#F6F1EA` (zero floating white box cards, zero pink haze).
> 5. **Audio:** Sleek modern pulse (`duru-bed-rhythm-perspective.mp3` / `duru-bed-brainmap-leftpanel.mp3`, `-22 dB` sidechained) + crisp `-15` to `-18 dB` synced SFX + Elora (`af_heart`).

> **Reference Aesthetic:** Warm, alive, scroll-stopping editorial storytelling inspired by the transferable principles of **Vaibhav Sisinty** & **Varun Mayya** Shorts — clean warm neutral paper (`#F6F1EA`), true 3-Mode 9:16 vertical framing, multi-clip official demos, **Pro word-synced dynamic captions**, **sleek modern BGM + crisp audible SFX**, and **Elora** (female host persona).

## Hard Visual & Legal Rules
1. **Multi-Clip Official Primary-Source Demo B-Roll (`35%–55%` of Reel = `15–25s` Total) — Third-Party Commentary YouTubers BANNED:** Trace every topic to its **primary source** (official company launch/demo video on YouTube/`blog.google`/OpenAI/Meta/Anthropic, paper, repo, or original builder's X demo). For demo-rich topics, aim for **`3–6` distinct muted official demo clips totaling `15–25s` (~35–55% of a 45–55s Short)**—NOT just one isolated 3s clip:
   - **Average per cut:** **`3–5 seconds`** | **Hard max per uninterrupted cut:** **`6–7 seconds`** (if a demo needs `8–10s`, split into Wide `4s` → Tight Punch-In Zoom `4s` with `move-zoom-in` SFX so it stays transformative and high-retention).
   - **Pro B-Roll Techniques:** Put a **`1.5–2.5s` real-demo visual teaser right in the `0:00–0:03` hook** (don't wait until `0:20`!), crop out 16:9 sidebars tightly onto the action, apply light speed ramps (`1.08×–1.30×`) on slow setups, use **vertical Top/Bottom Split-Screen** for side-by-side model/speed comparisons, pre-extract to smooth 60 fps JPEG sequences (`assets/clips/seq/`), credit in `SHORT_INFO.md`, and delete raw downloads after render.
   - **NEVER** embed a third-party commentary/news YouTuber's face, voice, or edited video, and **ALWAYS** mute original clip audio and transform with Elora's narration, framing, callouts, and Pro Captions.
2. **Clean Warm Neutral Editorial Canvas (`#F6F1EA` / `#F3ECE4`) at `z-index: 0` — ZERO Pink Haze Over Videos:** Use clean warm neutral paper/stone (`#F6F1EA` / `#F3ECE4`) with subtle `paper_grain.png` strictly at `z-index: 0` (**no heavy pink `#glow-blush` overlays**, **no blurry `mask-image` feathers over video**).
3. **True 9:16 Vertical Framing System (3 Pro Modes — BANNED: Small Floating Square Boxes With 40% Dead Space):**
   - **Mode A — Full-Bleed Vertical Cinema + Follow-Cam (`100%` of `1080×1920`):** Fill the **entire vertical screen edge-to-edge** (`z-index: 10`) on 3D demos, real-world footage, and UI walkthroughs, smoothly panning left→right to follow the cursor/subject (with a subtle lower-third gradient scrim behind captions).
   - **Mode B — 55/45 Full-Width Editorial Split-Stage:** When a wide 16:9 UI/demo cannot be cropped to 9:16 without losing critical context, place the video **100% edge-to-edge across the top 55% (`1080×1050px`, zero side margins)** and fill the bottom 45% warm paper cleanly with **giant kinetic stats, callout tags, and Pro Captions**.
   - **Mode C — Full-Canvas Kinetic Editorial (Charts, Quotes & Payoffs):** Never trap stats/charts inside a small floating white card. Spread giant hero numbers (`110–140px`), full-width animated bars (`920px+`), and mobile-zoomed (`390–430px`) dark-ink quotes (`mix-blend-mode: multiply` ONLY on white-normalized docs) directly across the full `1080×1920` canvas.
4. **Pro Word-Synced Dynamic Captions:** Render **2–4 word phrase/word-synced captions** timed to Elora's exact speech with active-word color/scale pop in clean modern sans (`#1F1B18` ink, zero dark boxes). Never freeze static 4-second ALL-CAPS blocks, never repeat the hero headline on screen, and never show a blank-dot frame on silence beats.
5. **NO Raw Three.js Primitives:** Zero plastic cylinders, spheres, floating HUD pills, fake terminals, or harsh particle fields.
6. **Selective AI Conceptual Plates (0–3 Max):** Use **Nano Banana Pro / 3** full-bleed visuals *only* for abstract concepts with no real primary-source image/demo. Match the warm bright editorial lighting.
7. **Zero Collisions & Safe Zones:** Keep key text/captions inside `top: 18.5%` to `bottom: 24.5%`, `left/right: 9%`.
8. **Mobile-First Text Readability & Razor-Sharp Highlight Ink (MANDATORY):**
   - **Capture Mobile Width (`390–430px` at `3×` DPR) or Deep Zoom (`1.8×–2.5×`):** Show **only the 2–3 spoken lines** (`5–8` words/line, `>= 36–48px` tall on `1080×1920`). Never squeeze a `944px` desktop paragraph or full 12-row table onto a phone screen.
   - **Crisp Dark Ink Boost:** Darken faint gray web text (`#5F6368`) to crisp dark ink (`#111111`) during white-normalization (or `filter: contrast(1.45) brightness(1.06)` on `.doc-wrap img`).
   - **Multiply Highlights (Zero Washout):** Apply **`mix-blend-mode: multiply`** directly on `.marker-sweep` (never paint a milky `rgba(..., 0.52)` rectangle flat over gray letters). Measure exact text bounds with `measure_text_lines.py` and visually inspect a `>= 540px` close-up crop of every highlighted frame before rendering.

## Mandatory Visual Effects (VFX) & Paired Audible SFX (TOP PRIORITY)
Flat opacity fades and silent cuts are **BANNED**. Every beat (every `2–4s`) must pair a visible GSAP / `hyperframes-registry` motion effect with a **clearly audible crisp SFX (`-14 dB` to `-19 dB`)** from `02_references/AUDIO_CLIPS_REFERENCE.md` (with `sync` offset subtracted):
- **Scene Transitions:** Fast directional whip-slide, scale-punch cut, or mask-wipe (`0.18–0.30s`, `power4.out`) + `whoosh-fast-medium` / `swipe-fast-firm` (`-15` to `-17 dB`).
- **Focus / Proof Zooms:** Snappy zoom-in punch onto the key proof/demo (`scale 1.0 → 1.14`, slight motion feel) + `move-zoom-in` (`-15` to `-17 dB`).
- **Card / Stat / Badge Pop-Ins:** Spring overshoot pop-in (`back.out(1.7)`) or 3D flip reveal + `zip-in-medium` / `pop-medium-in` / `impact-medium-firm` (`-15` to `-17 dB`).
- **Kinetic Counters & Scrolling:** Animated rolling numbers (`0 → 40%`, `$1.50`) + rapid rhythmic `impact-light-hard` / `click-tap-firm` (`-17` to `-19 dB`).
- **Highlighter Pen-Draw:** Animated left-to-right pastel marker sweep locked to exact PIL-measured text bounds + `writing-highlighter` (`-16` to `-18 dB`).
- **Twist / Payoff Beat Drop:** `0.25–0.35s` BGM drop + `reverse-whoosh-short-strong` → `bass-808-short` (`-14` to `-16 dB`) locked to a visual punch.

## Engine, Voice & Audio Spec
- **Engine:** **HyperFrames** (HTML/CSS/SVG/GSAP at **60 fps**, lossless PNG pipe → `libx264 -crf 19 -preset slow`, `yuv420p` TV range + explicit BT.709 tags, `AAC 48kHz 160k`, `+faststart`). Check `.agents/skills/hyperframes-registry/SKILL.md` for ready-made transitions & motion effects before hand-coding.
- **Voiceover (Elora):** Female **Kokoro-82M (ONNX)** via `py -3.11 .agents/skills/music/scripts/tts_kokoro.py --voice af_heart` (or `af_bella` / `af_nova`, `--speed 1.05`). Never default to a male voice.
- **Adaptive Modern BGM + Audible Crisp SFX (`02_references/AUDIO_CLIPS_REFERENCE.md`):** Match modern creator energy across Hook → Proof Drive → Twist Silence/Drop → Payoff Lift (avoid sleepy flat lo-fi or quirky arcade loops). Mix paired crisp SFX at **`-14 dB` to `-19 dB`** (NEVER buried at `-25` to `-28 dB`), mastered near `-14.0 LUFS` / `<= -1.0 dBTP`.

## Core Skills Used
`reference-dna-extractor`, `research`, `hyperframes`, `hyperframes-cli`, `shot-director`, `ffmpeg-skill`, `music`, `webapp-testing`, `learn`
