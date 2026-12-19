# Research + Second-by-Second Reel Plan — 2026-12-19-gemini-helium-agent-security (Video 08 / Reel 3 of 3)

> Created in **Stage 1–3** of the 6-Stage Loop. Submitted to **`.agents/skills/gate-reviewer-agent/SKILL.md` (Gate 1)** autonomously.

---

## 0. Request Interpreter

- **Goal:** **Video 08 — Default Agent Brain + Security Breakthrough:** *"Why Gemini Helium Runs Google's New Agent (And Beat 98.7% of Hack Attacks)"*
- **Deliverable / duration / platform:** 9:16 YouTube Short / Instagram & Facebook Reel (`~46s`, `60 fps`, `1080×1920`).
- **Host & Voice:** **Elora** (female Kokoro-82M ONNX `af_heart`, `--speed 1.05`, `117` spoken words).
- **One-sentence thesis:** Google made **Gemini Helium** its default agent brain not just for everyday multi-step tasks—from Gmail vet bills to 3D-printable ornaments—but because it blocked **98.7%** of indirect prompt-injection attacks and writes **5× more secure code**.

---

## 1. Stage 1 Reference DNA & Video 07 Critic Fixes Applied

- **North-Star References:** `@vaibhavsisinty/shorts` (`3kBpX1WSlls`, `-14.4 LUFS`) & `@VarunMayya/shorts` (`kq3iwpaVQY0`, `-16.7 LUFS`).
- **Background & Canvas:** Warm skin-cream (`#F7EDE2`) / soft blush-pink (`#FCEEE8`) / warm peach (`#FAF0E6`) with drifting pastel glows, `paper_grain.png`, subtle parallax dot-grid, and `mix-blend-mode: multiply` (zero pure `#FFFFFF`, zero dark/obsidian themes, zero desktop-width gray paragraphs).
- **Adaptive BGM & Crisp Synced SFX (`02_references/AUDIO_CLIPS_REFERENCE.md`):**
  - **Rotated BGM Track:** `duru-ai-ep2-music.mp3` *(Crisp Modern Tech — rotates fresh from Video 06's `duru-bed-rhythm-perspective.mp3` and Video 07's `duru-bed-brainmap-leftpanel.mp3`, `-22.0 dB` sidechained, enters after dry `0–5.0s` hook)*.
  - **Crisp SFX (`-14.5 dB` to `-17.5 dB`, exact `sync` offsets, `>= 80 ms` spacing, marker SFX `<= 3×`):** `pop-large-in`, `whoosh-fast-medium`, `swipe-fast-firm`, `zip-in-medium`, `move-zoom-in`, `impact-medium-firm`, `data-countup-medium`, `data-bar-grow`, `data-number-land`, `writing-marker-tick`, `reverse-whoosh-short-strong` → `0.30s` silence breath → `bass-808-short`, `bass-sub-drop-short`.
- **All 4 Video 07 Critic Fixes Baked In:**
  1. **Zero `% CLIP_FRAMES` wrap-back:** Clamp every sequence index strictly with `Math.min(count, ...)` and extract enough frames for the full shot duration; verify `freezedetect=n=-60dB:d=0.4` reports `0` unintended holds.
  2. **Zero baked-in YouTube captions & true hook payoff:** Hook teaser (`0:00–0:03`) uses a distinct `3D Holiday Tree / STL` action slice (`FlKNuENcu7o` `0:04–0:09`) physically cropped in FFmpeg before extraction—never reuses Beat #1's clip.
  3. **Physical FFmpeg `crop=` on sidebars/rails:** Crop all 3 demo videos tightly in FFmpeg **before** extracting JPEG sequences (zero CSS `scale()` reliance to hide dark sidebars or slide rails).
  4. **Peak-scale caption clearance:** Cap transition zoom-punch at `scale: 1.06` (never `1.15`) and keep all visual content above `y <= 1140px` so `#pro-cap-wrap` (`1215px..1430px`) never collides.

---

## 2. Primary-Source Verification (`blog.google` + 3 Official Demo Videos)

| Claim / Asset | Primary Source URL | Verified Detail | Role |
|---|---|---|---|
| **Default model for new Gemini agent + Antigravity under Neon** | `https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/` | Official Dec 18, 2026 announcement | Thesis / Hook |
| **3D Holiday Tree + STL Ornaments** | `https://www.youtube.com/watch?v=FlKNuENcu7o` | Interactive 3D tree in Canvas, STL download | Hook (`0:04–0:09`) + Beat 3 (`0:12–0:19`) |
| **PDF Portfolio → Editable Google Slides** | `https://www.youtube.com/watch?v=3XzJj5iL8Qw` | Preserves artwork, updates layout | Beat 1 (`#1`) |
| **Gmail Vet Records → Pet Insurance Form** | `https://www.youtube.com/watch?v=8fb1B1hvwUM` | Finds records, compares plans, fills form | Beat 2 (`#2`) |
| **Gray Swan Indirect Prompt Injection 2.0** | `https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/` | `1.3%` attack success (`98.7%` blocked) vs. `3.7%` Hydrogen, `3.1%–9.0%` rivals | Beat 4 (Post-Dip Reveal) |
| **TrustyWebBench v1.8 & Misaligned Actions** | `https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/` | `7.5%` vs. `1.5%` (`5×` jump); `< 1 in 1,000` misaligned runs; `1.2%` shortcuts | Beat 5 (Security Bars) |

*(Multi-clip demo budget: **3 distinct official muted demos**, **~18–20s total / ~42% of reel**, `3–5s` avg per cut, `0` AI plates, `0` third-party commentary clips.)*

---

## 3. Full Elora Script (`117` Words) & Second-by-Second Timeline (`~46s`)

| Time | Elora Spoken Line | Visual & Motion (Warm Editorial Canvas + FFmpeg-Cropped Demos) | Pro Word-Synced Caption | Audio & Crisp SFX (`-14.5` to `-17.5 dB`) |
|---|---|---|---|---|
| **0:00–0:05.0** | *"Google just made Gemini Helium its default agent brain—and it blocked ninety-eight point seven percent of hack attacks."* | Distinct FFmpeg-cropped `3D Tree STL` hook teaser (`FlKNuENcu7o` `0:04–0:09`) + `98.7% BLOCKED` spring stat pop | **`Gemini Helium`** → `default agent brain` → **`98.7% blocked`** | Dry Elora lead + `pop-large-in` (`-15.5 dB`) + `impact-medium-firm` (`-15.0 dB`) |
| **0:05.0–0:11.5** | *"Inside the Gemini app, Helium turns an old PDF portfolio into editable Google Slides automatically."* | Whip-slide to FFmpeg-cropped `3XzJj5iL8Qw` (`PDF → Slides`, zero left rail) + `PDF → SLIDES` badge | `Old PDF portfolio` → **`editable Slides`** `automatically` | `duru-ai-ep2-music.mp3` fades in (`-22.0 dB` sidechained) + `whoosh-fast-medium` (`-15.5 dB`) |
| **0:11.5–0:18.0** | *"It pulls your cat's vet records from Gmail, compares insurance plans, and fills out the form."* | Whip-slide to FFmpeg-cropped `8fb1B1hvwUM` (`Gmail → Insurance`) + animated `GMAIL → COMPARE → FILL` step pills | `Vet records` `from Gmail` → `fills the form` | `swipe-fast-firm` (`-15.5 dB`) + `zip-in-medium` (`-15.5 dB`) |
| **0:18.0–0:24.0** | *"In Canvas, it even designs custom 3D holiday ornaments ready to download and print."* | Whip-slide to FFmpeg-cropped `FlKNuENcu7o` (`0:12–0:19`, different segment!) + `3D STL READY` pop | **`Canvas:`** `custom 3D ornaments` → **`ready to print`** | `whoosh-fast-medium` (`-15.5 dB`) + `move-zoom-in` (`-15.5 dB`) |
| **0:24.0–0:24.3** | *(0.30s silence breath)* | Crisp pre-twist tension hold (max `scale: 1.06`, zero caption collision!) | **`98.7%`** | `reverse-whoosh-short-strong` → **`0.30s` Silence Dip** |
| **0:24.3–0:32.5** | *"Here's why Google trusts it: on Gray Swan prompt-injection tests, only one point three percent of attacks worked—best in class."* | `808` Punch into animated horizontal bar chart: `Helium 1.3%` vs. `Hydrogen 3.7%` vs. `Rivals 3.1–9.0%` (`data-bar-grow`) | **`1.3%`** `attacks worked` → **`best in class`** | `bass-808-short` (`-14.5 dB`) + `data-bar-grow` (`-16.5 dB`) + `data-number-land` (`-15.5 dB`) |
| **0:32.5–0:40.5** | *"It writes five times more secure code from the start, with misaligned actions under one in a thousand runs."* | Animated TrustyWebBench bar (`1.5% → 7.5%`, **`5× JUMP`**) + `< 1 / 1,000` kinetic counter | **`5× more secure code`** → **`< 1 in 1,000`** | `whoosh-fast-medium` (`-15.5 dB`) + `data-countup-medium` (`-17.5 dB`) + `writing-marker-tick` (`-16.5 dB`) |
| **0:40.5–0:46.0** | *"Fast, useful, and locked down. Would you trust an AI agent with your inbox?"* | Animated 3-row recap card (`DEFAULT AGENT` / `98.7% BLOCKED` / `5× SECURE CODE`) sliding smoothly (`0` freeze holds) | `Fast, useful,` **`locked down.`** → **`Trust it with inbox?`** | `bass-sub-drop-short` (`-15.0 dB`) + `0.90s` BGM fadeout |

---

## 4. Storage & Gate 1 Submission
- **Temp estimate:** `< 35 MB` (raw clips deleted after FFmpeg crop+extraction; `auto_cleanup.py --keep 5` run at close).
- **Gate 1 Status:** `APPROVED by gate-reviewer-agent (2026-12-19)` — proceeding automatically to Stage 4.
