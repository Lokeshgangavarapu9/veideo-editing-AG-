# Project Brief — <YYYY-MM-DD>-<slug>

> Canonical Stage 4 brief template (mirrored in `04_projects/_template/BRIEF.md`). Create only after **Gate 1 (Stage 3 Research + Timeline)** is approved by `gate-reviewer-agent`.

## 1. Core Decision
- **Research Packet:** `02_references/research/<YYYY-MM-DD>-<slug>/README.md`
- **Format / Target Duration:** YouTube Short (9:16, 1080×1920, 60 fps) / `<44–50s>`
- **Host & Voice:** **Elora** — Female Kokoro-82M ONNX (`py -3.11 .agents/skills/music/scripts/tts_kokoro.py --voice af_heart --speed 1.05`)
- **Canvas Standard:** **Host-Locked Golden Master 3-Mode Vertical Framing** (`#F6F1EA` clean warm neutral paper, Mode A Full-Bleed Follow-Cam, Mode B 55/45 Full-Width Split-Stage with colored accent divider & progressive step pills, Mode C Full-Canvas Kinetic Editorial) — **ZERO pink haze over video, ZERO small floating square boxes, ZERO flat `#FFFFFF` voids, ZERO dark HUDs**
- **Captions Standard:** **Pro word/phrase-synced dynamic captions** (2–4 words per beat, active-word highlight/pop, clean modern typography, never static 4s ALL-CAPS stamps, never duplicating hero headlines)
- **Media & Originality Check:** Mobile-width (`390–430px`) dark-ink screenshots (`multiply` highlights) + **`3–6` muted official primary-source demo clips (`15–25s` total / `35%–55%` of reel, physically cropped in FFmpeg, pre-extracted to 60 fps sequences, credited in `SHORT_INFO.md`)** + **`0–3` selective photorealistic AI fallbacks only where genuinely needed** — **ZERO third-party commentary YouTuber clips**
- **One-Sentence Thesis:**

## 2. Stage 1 Reference DNA Applied (`reference-dna-extractor`)
- **Reference Shorts Watched:** `@vaibhavsisinty/shorts` (`<URL>`), `@VarunMayya/shorts` (`<URL>`)
- **Background & Atmosphere DNA:**
- **Sleek BGM & Crisp SFX DNA (`AUDIO_CLIPS_REFERENCE.md`):**
- **Edit, Motion & Pro Caption DNA:**
- **Explicitly NOT Copied:** Third-party creator faces, commentary clips, scripts, voices, copyrighted reference music

## 3. Second-by-Second Storyboard (Matches Approved Stage 3 Timeline)

| Time | Elora Spoken Line | Golden Master Mode (A/B/C) + Visual / Official Demo Clip & Highlight | Pro Word-Synced Caption | Sleek BGM & Crisp SFX |
|---|---|---|---|---|
| 0:00–0:03 | | | | |

## 4. Audio Plan (Sleek Modern BGM + Clearly Audible Paired SFX)
- **Hook State:**
- **Development State:**
- **Twist / Silence Beat (with sharp visual punch, never a blank dot):**
- **Payoff State:**
- **BGM Choice (`02_references/audio_library/bgm/` — BANNED: `duru-ai-ep2-music.mp3` & `duru-reacts.mp3`):**
- **Clearly Audible Paired SFX (`-14` to `-19 dB`, sync-offset aligned, `>= 80 ms` spacing):**

## 5. Gate 2 — Whole-Video `--draft` Proxy & Numeric QA Gate (FAIL-CLOSED)
- **Unified Build Coverage (`0:00–45–50s`):** ONE continuous `index.html` (`_lib/motion.js`, `_lib/captions.js`) rendered via `04_projects/_template/render_video.py --draft`, checked with `python 00_PRODUCTION_SYSTEM/qa_gate.py draft_proxy.mp4 --draft` (`qa_gate.json` PASS) + dense `1–2s` & scene-boundary contact sheet (including `>= 540px` highlight crops and final `1.5s` of every embedded clip) + `AUDIO_PLAN.json`. Never submit 6–8 sparse keyframes alone.
- **Instant Rejection Triggers:** Missing/failing `qa_gate.py --draft`, multi-second blank plain-cream text-card walls, missing brand logo popups when naming apps/brands, soft/small VO, small floating `980×800px` boxes, pink haze over video, banned cheesy BGM, overused/fake AI visuals, desktop-width unreadable text, third-party commentary YouTuber clips, male voice, or text overlap.
- **Gate 2 Status:** `awaiting gate-reviewer-agent (Gate 2)`
