# Research + Second-by-Second Reel Plan — 2026-12-18-gemini-helium-5-wildest-demos (Video 07 / Reel 2 of 3)

> Created in **Stage 1–3** of the 6-Stage Loop. **STOP at the end for Gate 1 User Approval** before creating `04_projects/`, downloading demo video clips, or generating any audio, images, or video.

---

## 0. Request Interpreter

- **Raw user request:**
  > *"Video 07 — The 5 Wildest Official Demos Google Showed: '5 Insane Things Google Just Built With Gemini Helium' — A physical Walking Chrome Dino robot (CAD + Raspberry Pi wiring + MuJoCo walking policy built in Google Antigravity in one weekend), a 25-agent Pelican Swarm QA hunting bugs in a live 3D game, Balloon Arcade (live AI Game Director streaming SVG traps), a 34-slide parallax animated film in Google Slides from one prompt, and a 10,000-photo 100-year archive study of when Americans stopped wearing hats."*
- **Deliverable / duration / platform:** 9:16 YouTube Short / Instagram & Facebook Reel (`~46s`, `60 fps`, `1080×1920`).
- **Host & Voice:** **Elora** (female Kokoro-82M ONNX `af_heart`, `--speed 1.05`, `118` spoken words).
- **One-sentence thesis & audience promise:** Google's new **Gemini Helium** isn't just winning benchmarks—its official launch demos include a 1-weekend walking robot, a 25-agent game QA swarm, live prompt-injected arcade traps, a 34-slide animated Google Slides film, and a 100-year 10,000-photo hat study.
- **Explicit assumptions requiring Gate 1 approval:**
  1. Use **5 real muted official Google YouTube demo clips** (`3–5s` each, pre-extracted to smooth `60 fps` JPEG sequences in Stage 4, tightly cropped to zero desktop UI sidebars, credited in `SHORT_INFO.md`) — `0` AI image plates (`0/3`) and `0` third-party commentary clips.
  2. Note fallback: if YouTube rate-limits/bot-checks any clip download in Stage 4, use high-res `i.ytimg.com` official demo stills + smooth Ken Burns motion (never stall or bypass access checks).

---

## 1. Stage 1 Reference DNA & Video 06 Critic Fixes Applied

- **North-Star References:** `@vaibhavsisinty/shorts` (`3kBpX1WSlls`, `-14.4 LUFS`) & `@VarunMayya/shorts` (`kq3iwpaVQY0`, `-16.7 LUFS`) — fast `2–4s` visual refreshes, tight cropped live-action focus, crisp audible SFX, active 2–4 word Pro Captions.
- **Background & Blending:** Warm skin-cream (`#F7EDE2`) / soft blush-pink (`#FCEEE8`) / warm peach (`#FAF0E6`) canvas with slow-drifting pastel radial glows, `paper_grain.png`, subtle parallax dot-grid, and `mix-blend-mode: multiply` on light overlays (zero pure `#FFFFFF` voids, zero dark/black themes).
- **Adaptive BGM & Crisp Synced SFX (`02_references/AUDIO_CLIPS_REFERENCE.md`):**
  - **Rotated BGM Track:** `duru-bed-brainmap-leftpanel.mp3` *(Crisp Modern Tech — rotates fresh from Video 06's `duru-bed-rhythm-perspective.mp3`, `-22.0 dB` sidechained, enters at `~4.3s` after dry Elora hook)*.
  - **Crisp SFX (`-14.5 dB` to `-18.5 dB` with exact `sync` offsets, `>= 80 ms` spacing between unrelated cues, rotated marker SFX `<= 3×`):** `pop-large-in`, `whoosh-fast-medium`, `swipe-fast-firm`, `zip-in-medium`, `move-zoom-in`, `impact-medium-firm`, `click-snap-firm`, `writing-marker-tick` / `writing-highlighter`, `data-countup-medium`, `reverse-whoosh-short-strong` → `0.30s` silence breath → `bass-808-short`.
- **Mandatory Video 06 Critic Fixes Baked In:**
  1. **Zero unreadable desktop paragraphs:** Every demo plays full-width live action or crisp zoomed visual (`1080px` wide) with **no** tiny gray text blocks and **no** desktop trace sidebars.
  2. **Zero misaligned highlights:** Any text highlight uses `mix-blend-mode: multiply` over `#111111` ink + `measure_text_lines.py` + `>= 540px` close-up check at `t_highlight_complete`.
  3. **Zero freeze holds (`freezedetect=n=-60dB:d=0.4`):** Continuous subtle camera zoom (`1.00 → 1.07`) across every clip sequence + an **animated `1–5` demo checklist end-card** (`41.8–46.2s`).
  4. **Zero SFX collisions / overuse:** Every cue spaced `>= 80 ms` apart; marker sounds capped at `<= 3×`.

---

## 2. Primary-Source Verification (All 5 Official `blog.google` Demos)

| # | Official Demo | Primary Source URL (`blog.google` + Official YouTube) | Verified Detail | Confidence |
|---|---|---|---|---|
| 1 | **Walking Chrome Dino Robot** | `https://www.youtube.com/watch?v=i9DWEDar2ok` (linked from `blog.google`) | SolidCraft CAD + Raspberry Pi wiring + MuJoCo walking policy in Google Antigravity, physical robot built in 1 weekend | High |
| 2 | **Pelican Swarm QA (25 Agents)** | `https://www.youtube.com/watch?v=D_KMlyXzBtQ` (`47s`, linked from `blog.google`) | Gemini Neon dispatched 25 parallel Gemini Helium testers across a live 3D WebGL2 game; fixed 4 real bugs & replayed checks | High |
| 3 | **Balloon Arcade (AI Game Director)** | `https://www.youtube.com/watch?v=SiyJhsUWnyc` (linked from `blog.google`) | Streams custom 2D SVG traps & chasers (speed, sound, movement) straight into live gameplay from any prompt | High |
| 4 | **34-Slide Parallax Animated Film** | `https://www.youtube.com/watch?v=b7Nu6d5jS80` (linked from `blog.google`) | 34-slide short film built from native vector shapes in Google Slides from 1 prompt (layered parallax, zero video embeds) | High |
| 5 | **10,000-Photo 100-Year Hat Study** | `https://www.youtube.com/watch?v=w-UgfkE8GtQ` (linked from `blog.google`) | Analyzed 10,000+ public-domain National Parks archive images spanning 100 years to track when Americans stopped wearing hats | High |

---

## 3. Full Elora Script (`118` Words) & Second-by-Second Timeline (`~46s`)

| Time | Elora Spoken Line | 100% Full-Screen Official Demo Visual & Motion | Pro Word-Synced Caption (2–4 Word Beats) | Audio & Crisp Synced SFX (`-14.5` to `-18.5 dB`) |
|---|---|---|---|---|
| **0:00.0–0:04.3** | *"Google's new Gemini Helium didn't just win benchmarks—it built a walking robot in one weekend."* | Tight crop of `Walking Chrome Dino` (`i9DWEDar2ok`) moving immediately at `0:00` + spring pop kicker `5 WILDEST OFFICIAL DEMOS` | `Gemini Helium` → `built a` **`walking robot`** → `in` **`one weekend.`** | Dry Elora lead + `pop-large-in` (`-15.5 dB`) + `impact-medium-firm` (`-15.5 dB`) |
| **0:04.3–0:11.8** | *"Number one: inside Google Antigravity, Helium designed the CAD, Raspberry Pi wiring, and walking policy for a real Chrome Dino robot."* | Full-width `i9DWEDar2ok` sequence (tight crop, continuous zoom `1.00 → 1.08`) + animated step tags (`CAD` → `Pi Wiring` → `MuJoCo`) | **`#1`** `Chrome Dino Robot` → `CAD + Pi wiring` → **`MuJoCo policy`** | `duru-bed-brainmap-leftpanel.mp3` fades in (`-22.0 dB` sidechained) + `whoosh-fast-medium` (`-15.5 dB`) + `click-snap-firm` |
| **0:11.8–0:19.2** | *"Number two: Gemini Neon sent twenty-five parallel Helium testers into a live 3D game to hunt and fix four real bugs."* | Whip-slide to `D_KMlyXzBtQ` (`Pelican Swarm QA`, tight crop on live 3D grid) + kinetic `0 → 25 AGENTS` & `4 BUGS FIXED` counter | **`#2`** **`25-agent swarm`** → `live 3D game` → **`4 real bugs`** `fixed` | `swipe-fast-firm` (`-15.5 dB`) + `data-countup-medium` (`-17.5 dB`) + `data-number-land` (`-15.5 dB`) |
| **0:19.2–0:26.2** | *"Number three: Balloon Arcade turns any prompt into live S-V-G traps and chasers mid-game."* | Whip-slide to `SiyJhsUWnyc` (`Balloon Arcade` live gameplay crop) + subtle zoom-in punch as SVG trap spawns | **`#3`** `Balloon Arcade` → `live` **`SVG traps`** → `mid-game` | `whoosh-fast-medium` (`-15.5 dB`) + `zip-in-medium` (`-15.5 dB`) + `move-zoom-in` (`-15.5 dB`) |
| **0:26.2–0:26.5** | *(0.30s crisp silence breath)* | Instant pre-twist tension zoom → sharp hold on Google Slides canvas (NO blank dot screen!) | **`#4`** | `reverse-whoosh-short-strong` (ends `26.18s`) → **`0.30s` Silence Dip** |
| **0:26.5–0:34.2** | *"Number four: a thirty-four-slide animated short film made purely from Google Slides shapes—zero video embeds."* | `808` Zoom-Punch into `b7Nu6d5jS80` (`34-slide parallax film`) + `0 → 34 SLIDES` counter & `ZERO VIDEO EMBEDS` pop | **`#4`** **`34-slide film`** → `pure vector shapes` → **`zero video embeds`** | `bass-808-short` (`-14.5 dB`) + `data-countup-medium` (`-17.5 dB`) + `writing-marker-tick` (`-16.5 dB`) |
| **0:34.2–0:41.8** | *"Number five: it scanned ten thousand archival photos across a century to track when Americans stopped wearing hats."* | Whip-slide to `w-UgfkE8GtQ` (`Hat Study` visualization crop) + `0 → 10,000 PHOTOS · 100 YRS` kinetic roll | **`#5`** **`10,000 photos`** → `100-year archive` → **`when hats vanished`** | `whoosh-fast-medium` (`-15.5 dB`) + `data-countup-medium` (`-17.5 dB`) + `writing-highlighter` (`-16.5 dB`) |
| **0:41.8–0:46.2** | *"Five wild demos from one fast model. Which one would you test first?"* | Animated warm editorial `#1–#5` checklist bars rising smoothly (`0` freeze holds!) + viewer question | `5 wild demos.` → **`Which would you test?`** | `bass-sub-drop-short` (`-15.0 dB`) + `0.90s` smooth BGM fadeout |

---

## 4. Gate 2 Proof-of-Style Plan (`0:00–0:12s`)

- **What the 10–12s proof will show:** Hook (`Walking Chrome Dino` robot in motion immediately at `0:00`) + full Demo #1 beat (`CAD → Pi Wiring → MuJoCo`), warm cream/blush floating canvas, dynamic 2–4 word Pro Word-Synced Captions, Elora `af_heart @ 1.05x`, `duru-bed-brainmap-leftpanel.mp3`, and crisp `-14.5` to `-18.5 dB` synced SFX.
- **Instant rejection triggers:** Any desktop UI sidebar, freeze hold, misaligned highlight, buried `-25 dB` SFX, flat white/black void, or static ALL-CAPS caption block.

---

## 5. Storage & Gate 1 Approval

- **Temp media estimate:** ~35–50 MB of bounded 4–6s official demo clips extracted to `assets/clips/seq/` (raw downloads deleted immediately after extraction; sequences pruned after export; workspace stays strictly `< 10 GB`).
- **Gate 1 Status:** `approved (2026-12-19)`
- **Approval decision / date:** Approved by user (`"approve Video 07"`) to proceed to Stage 4 (10–12s Gate 2 Proof for Video 07).
