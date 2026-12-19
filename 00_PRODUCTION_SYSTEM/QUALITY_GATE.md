# Quality Gate

Run this checklist before placing any final asset in `05_exports/` and before running the Stage 5 audit in `06_learn_audits/`.

## Editorial & Brand Standards (Elora Channel)
- [ ] A Gate 1-approved research packet exists in `02_references/research/`; all claims and primary-source URLs match it.
- [ ] **Warm Textured Editorial Full-Screen Canvas:** Uses warm skin-cream (`#F7EDE2`), soft blush-pink (`#FCEEE8`), warm peach (`#FAF0E6`), or soft warm stone (`#EDE7DF`) with subtle floating ambient depth & paper grain — **NO** flat sterile pure `#FFFFFF` blank voids, **NO** pitch-black/obsidian themes, and **NO** black-and-white template grades.
- [ ] **Zero Screen-in-Screen Boxes:** Visuals fill the full screen with smooth pans/zooms — **NO** small floating inner screens, floating HUD pills, fake terminals, or raw Three.js primitives.
- [ ] **Multi-Clip Official Demo B-Roll (`35%–55%` of Demo-Rich Reels):** Uses **`3–6` muted official primary-source demo clips (`15–25s` total; `3–5s` average, `6–7s` max per continuous cut; `1.5–2.5s` visual teaser in the `0:00–0:03` hook when available)** tightly cropped to the action (no 16:9 desktop sidebars, smooth 60 fps zero-lag sequences, credited in `SHORT_INFO.md`) — **NEVER** embeds a third-party commentary YouTuber's face or video clip.
- [ ] **Elora Female Voice:** Narrated by female Kokoro-82M ONNX (`af_heart` / `af_bella` / `af_nova`, `--speed 1.05`) with accurate name/term pronunciation.
- [ ] Hook contains a specific subject/event, not a generic title card.
- [ ] AI plates (Nano Banana Pro) are bright, full-bleed, conceptual only, and `0–3` max.
- [ ] **Mobile-Readable Text & Razor-Sharp Highlight Ink:** Article/blog/tweet screenshots are captured at mobile width (`390–430px` at `3×` DPR) or zoomed `1.8×–2.5×` onto ONLY 2–3 lines (`>= 36–48px` letter height), gray web text is contrast-boosted to crisp dark `#111111` ink, `.marker-sweep` uses `mix-blend-mode: multiply` (zero milky veil over letters), and every highlighted frame is verified on a `>= 540px` close-up crop.
- [ ] **Pro Word-Synced Captions:** Uses dynamic 2–4 word phrase/word-synced captions timed to Elora's speech with active-word highlight/pop (NO static 4-second ALL-CAPS stamps, NO duplicate text repeating the hero title, NO collisions with safe zones).
- [ ] Ending delivers a clear payoff, not just a generic follow prompt.

## Visual Effects & Audio Checks (TOP PRIORITY)
- [ ] **Punchy Visual Effects on Every Beat:** Uses real GSAP / `hyperframes-registry` motion effects (whip-slide transitions, zoom-in punches, spring card pops, animated highlighter draws, kinetic counters, twist drops) — **NO** flat opacity fades or static slideshow cuts.
- [ ] **Clearly Audible Paired Effects Sounds (SFX):** Crisp local SFX (`whoosh-fast-medium`, `swipe-fast-firm`, `move-zoom-in`, `zip-in-medium`, `impact-light-hard`, `impact-medium-firm`, `writing-highlighter`, `reverse-whoosh-short-strong`, `bass-808-short`) mixed at **`-14 dB` to `-19 dB`** with exact `sync` offset alignment (`start = hit_time - sync`) so every effect is clearly heard on phone speakers (**FAIL** if SFX are buried at `-25 dB` to `-28 dB` or rely on faint `*-soft` clicks).
- [ ] Voice is crisp and intelligible on phone speakers.
- [ ] **Adaptive Modern BGM:** Music adapts to story beats (curiosity → proof drive → twist silence/drop → payoff lift; never a flat sleepy loop or quirky arcade loop).
- [ ] Loudness target is `~ -14.0 LUFS` integrated; true peak `<= -1.0 dBTP`.

## Technical & Packaging Checks
- [ ] Correct aspect ratio (`9:16` Shorts / `16:9` Videos), resolution (`1080×1920`), and `60 fps`.
- [ ] `yuv420p`, TV range, and explicit BT.709 color metadata.
- [ ] Zero black or frozen frames; zero accidental browser chrome or UI bleed.
- [ ] Export bundle in `05_exports/shorts/YYYY-MM-DD/` contains `<slug>.mp4`, `thumbnail.png`, and `SHORT_INFO.md` (with every primary source URL).
- [ ] `auto_cleanup.py --keep 5` executed and temp 60s reference clips deleted (`<10 GB` cap verified).
- [ ] Stage 5 side-by-side audit created in `06_learn_audits/` and repeatable rules promoted to `01_channel_brand/LEARNING_MEMORY.md`.
