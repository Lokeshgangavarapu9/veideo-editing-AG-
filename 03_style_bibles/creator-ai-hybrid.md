# Style Bible: Creator Editorial (`creator-ai-hybrid`)

> **Authority Note:** This style bible implements `00_PRODUCTION_SYSTEM/MASTER_PRODUCTION_STANDARD.md`. Maintain Elora's warm editorial brand identity (`#F6F1EA` paper, crisp typography, clean framing) while letting each video's **approved `BRIEF.md`** choose the primary editorial mode, pacing, clip share, and sound density—never force every reel into one identical template.

## Brand Visual Identity (Keep Consistent)
- **Canvas:** Clean warm neutral paper (`#F6F1EA` / `#F3ECE4`) with subtle `paper_grain.png` at `z-index: 0`, charcoal ink (`#1F1B18`), and restrained accent highlights.
- **Permanent Bans:** Pink haze or blurry `mask-image` feathers over video, flat sterile `#FFFFFF` flashes, pitch-black HUD templates, small `980×800px` floating boxes with dead beige space, raw Three.js cartoon primitives, and third-party commentary YouTuber clips.
- **Safe Zones:** Keep all captions and key text within `top >= 18.5%`, `bottom >= 24.5%`, `left/right >= 9%`.

---

## Flexible 3-Mode Vertical Framing Toolkit (Choose Per Beat — Never Force A→B→A→C)
Pick the framing mode that best serves each beat's **visual purpose** in the Beat Contract:
- **Mode A — Full-Bleed Vertical Cinema + Motivated Follow-Cam (`100%` of `1080×1920`):** Use for live product action, demos, or real-world video. Pan smoothly to track the cursor/focal subject with `>= 40px` word-edge margin and a soft lower-third scrim only behind captions.
- **Mode B — 55/45 Full-Width Edge-to-Edge Split-Stage:** Use when wide 16:9 UI/demos need full horizontal context across the top 55% (`1080×1050px`, zero side margins) paired with `#F6F1EA` proof callouts or progressive steps below.
- **Mode C — Full-Canvas Kinetic Editorial (`typography_or_data`):** Spread giant hero numbers (`110–140px`), clean animated comparisons, or mobile-zoomed (`390–430px`, `3×` DPR, dark `#111111` ink, `mix-blend-mode: multiply` highlights) evidence directly across `#F6F1EA`—never trapped in a floating white box card.

---

## Evidence & Media Rules
- **Adaptive Media Sourcing (0–6 Clips, Story-Dependent):** Use official demo footage only when it directly proves the spoken beat and has verified `rights_status` (`press_kit_permitted`, `open_license_mit_cc`, `original_capture`, `permission_verified`). Crop tightly in FFmpeg, clamp sequences with `Math.min` (never `% CLIP_FRAMES`), and visually inspect the **final `1.5s` payoff frames** of every clip before build.
- **1-Second Mobile Proof-Fit:** Show **one fact or UI detail** at a time (`>= 36–48px` letter height on `1080×1920`). If a source page/table is unreadable on mobile, recreate a simplified labelled diagram without pretending it is the raw screenshot.
- **Selective Photorealistic AI Fallback (`0–3` max):** Use only when no real visual exists and a beat genuinely needs an image—always photorealistic, never glossy AI slop.

---

## Motivated Motion & Intentional Sound (NO Compulsory Effect Every 2–4s)
Direct cuts, J/L cuts, and brief visual stillness are **valid and encouraged** when they improve comprehension.
- **Camera Choreography:** Write motion per shot around the focal subject (motivated push-in, follow-cam pan, subtle parallax, speed ramp into a reveal, or mask reveal) with an explicit easing curve and settle.
- **Caption Hierarchy:** Match caption style to the editorial mode—clean word/phrase-synced subtitles for narration, bold type only for key phrases, object-anchored labels where helpful, and zero duplication of visible hero titles.
- **Intentional Audio & SFX:** Let Elora's directed voice performance lead (`af_heart` / `af_bella` / `af_nova`, sentence-level emphasis/pauses, first-5s auditioned). Use sleek modern BGM (`duru-bed-rhythm-perspective.mp3`, `duru-bed-brainmap-leftpanel.mp3`, `duru-bed-frame-gap.mp3`; **BANNED:** `duru-ai-ep2-music.mp3`, `duru-reacts.mp3`). Place crisp SFX only where they add focus, momentum, or meaning (`sfx: null` is first-class; `>= 80 ms` spacing; sync-offset aligned; mastered near `-14.0 LUFS`, `<= -1.0 dBTP`).

## Engine & Core Skills
- **Engine:** HTML/CSS/SVG/GSAP + Playwright lossless PNG pipe → FFmpeg (`libx264 -crf 19 -preset slow`, `yuv420p` TV + BT.709, `AAC 48 kHz 160k`, `+faststart`).
- **Core Skills:** `reference-dna-extractor`, `research`, `hyperframes`, `shot-director`, `ffmpeg-skill`, `music`, `webapp-testing`, `gate-reviewer-agent`, `reel-critic-agent`.
