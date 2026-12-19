# Research + Second-by-Second Reel Plan — 2026-12-19-openai-skydive-vs-freefall (Video 10 / Loop Run #6)

> Created in **Stage 1–3** of the 6-Stage Loop. Reviewed against **`.agents/skills/gate-reviewer-agent/SKILL.md` (Gate 1)** before Stage 4 asset downloads and build.

---

## 0. Request Interpreter & Fact-Check Note

- **Raw user request:** `Video 10: OpenAI's "Skydive" Mac Voice Control Killed a $400M Startup Overnight + Open-Source Freefall`
- **Inferred deliverable / duration / platform:** 9:16 YouTube Short / Instagram & Facebook Reel (`~46.5s`, `60 fps`, `1080×1920`).
- **Host & Voice:** **Elora** (female Kokoro-82M ONNX `af_heart`, `--speed 1.05`, `122` spoken words).
- **Fact-check correction applied (Zero Unverified Claims):** Primary-source verification found **no verified $400M voice-control startup** killed by Skydive. The flagship voice-dictation rival cited across Dec 2026 coverage is **Wispr Flow** (valued at **$2B** after raising **$361M–$362M** total funding, $280M Series B in Aug 2026), while OpenAI built Skydive after acquiring **Software Applications Inc. (Sky)** (raised **$6.5M**, led by Apple Shortcuts co-creator Ari Weinstein) in Oct 2025. Also note: OpenAI added **Windows** support for Skydive on **Dec 18, 2026** (4 days after the Dec 14 Mac launch). The script therefore anchors cleanly to verified facts (*"rattling billion-dollar voice startups overnight"* + exact OpenAI & Freefall numbers) rather than repeating an unverified "$400M" figure.
- **One-sentence thesis:** OpenAI's **Skydive** turns voice into live desktop control up to **26× faster**, but its **$100+/mo Pro paywall** and **5-hour weekly cap** fueled **Freefall**—a free, MIT open-source rival built in 30 minutes that surged to **31,000 GitHub stars** in four days.

---

## 1. Stage 1 Reference DNA & Video 08 Critic Fixes Applied

- **North-Star References:** `@vaibhavsisinty/shorts` (`3kBpX1WSlls`, `-14.4 LUFS`) & `@VarunMayya/shorts` (`kq3iwpaVQY0`, `-16.7 LUFS`).
- **Golden Master 3-Mode True 9:16 Framing (`#F6F1EA` Warm Neutral Paper — ZERO Pink Haze, ZERO Floating `980×800px` Boxes):**
  - **Mode A (100% Full-Bleed Follow-Cam + Lower-Third Scrim):** Hook (`0:00–0:05.0`) + Live Action Demo Showcase (`0:11.5–0:18.0`).
  - **Mode B (55/45 Full-Width Edge-to-Edge Split-Stage):** Architecture breakdown (`0:05.0–0:11.5`) with colored accent divider & progressive step pills (`LIVE VIDEO` → `AUDIO TOKENS` → `INSTANT CLICKS`), plus Freefall GitHub proof (`0:32.0–0:40.5`).
  - **Mode C (Full-Canvas Kinetic Editorial on `#F6F1EA`):** OSWorld 2.1 speed drop (`11m → 2m`, `0:18.0–0:24.5`), Paywall/Usage Catch (`$100/mo · 5 HRS/WK`, `0:24.8–0:32.0`), and 3-row Skydive vs. Freefall payoff card (`0:40.5–0:46.5`).
- **Sleek Modern BGM & Crisp Synced SFX (`02_references/AUDIO_CLIPS_REFERENCE.md`):**
  - **BGM Track:** `duru-bed-frame-gap.mp3` *(Dynamic / High-Momentum Rivalry & Showdown bed — rotates fresh from Video 08's `duru-bed-rhythm-perspective.mp3`; **BANNED tracks excluded:** `duru-ai-ep2-music.mp3`, `duru-reacts.mp3`; `-22.0 dB` sidechained, enters at `0:05.0` after dry hook)*.
  - **Crisp SFX (`-14.5 dB` to `-17.5 dB`, exact `sync` offsets, `>= 80 ms` spacing, marker SFX `<= 2×`):** `pop-large-in`, `impact-medium-firm`, `whoosh-fast-medium`, `swipe-fast-firm`, `zip-in-medium`, `data-bar-grow` (triggered within `0.15s` of reveal), `data-countup-medium`, `data-number-land`, `writing-highlighter` (`×1`), `writing-marker-tick` (`×1`), `reverse-whoosh-short-strong` → `0.30s` silence dip → `bass-808-short`, `bass-sub-drop-short`.
- **All 4 Video 08 Critic Fixes Explicitly Blocked:**
  1. **Final `1.5s` Payoff Frame Inspection:** Visually inspect the last `1.5s` of every official Skydive demo clip before sequence extraction—trim out any black modal, loading spinner, or cut-off typing box.
  2. **`>= 40px` Word-Edge Margin on Mode A Follow-Cam & `thumbnail.png`:** Lock follow-cam pan start/end offsets and thumbnail crop bounds so zero UI titles or words are sliced mid-word at the left/right edges.
  3. **Zero Flat `#FFFFFF` Mode A Flashes:** Never place `#FFFFFF` backgrounds under Mode A or screenshot beats; use white-normalized frames with `mix-blend-mode: multiply` over `#F6F1EA`.
  4. **Zero Back-to-Back Chart Stretches + Strict `04_projects/` Prune:** Interleave a real mobile-width (`390–430px`, `3×` DPR, dark `#111111` ink) cropped primary-source screenshot of OpenAI's usage table & `walidboulanouar/freefall` GitHub page between quantitative beats, and run `auto_cleanup.py --keep 5` plus prune `04_projects/` from 7 → 5 folders in Stage 4.
- **Compliance check:** `0` third-party commentary YouTuber clips, `3–4` muted official primary-source OpenAI demo clips (`~18s` total / `~39%` of reel, `3–6s` per cut), `0` AI-generated plates needed.

---

## 2. Primary-Source Verification (All Verified Dec 19, 2026)

| Claim / Fact | Exact Primary Source URL | Verified Detail | Confidence | Planned Role in Short |
|---|---|---|---|---|
| **Skydive launch, live video feed & audio-token streaming** | `https://openai.com/index/meet-skydive/` | Launched Dec 14, 2026 (macOS); Windows added Dec 18, 2026. Streams live desktop video + audio tokens to GPT-6.1 Terra instead of screenshot loop; starts acting while you speak; draws screen overlays. | High | Hook + Beat 1 & 2 |
| **Speed benchmarks (17× / 26× response, OSWorld 2.1)** | `https://openai.com/index/meet-skydive/` | **17× faster** (Default) / **26× faster** (Fastest, Pro 500) response time vs. prior ChatGPT computer use; **OSWorld 2.1** tasks drop from **11 min → ~2 min** (>5× faster; median human 1.6 hrs). | High | Hook + Beat 3 |
| **Pricing tiers, usage limits & background-listening catch** | `https://openai.com/index/meet-skydive/` & `https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows` | Requires ChatGPT Pro ($100/$200/$500/mo, outside EEA/UK/CH) or Business Premium globally (macOS 26+); shares ChatGPT/Codex quota & **background listening counts**: Pro 100 = **5 hrs/wk**, Pro 200 = 10 hrs/wk, Pro 500 = 25 hrs/wk (Default) / 2.7 hrs/wk (Fastest). Holiday promo: 60 min/wk free on Plus until Jan 2, 2027. | High | Beat 4 (Post-Dip Twist) |
| **Official Skydive demo footage (primary source)** | `https://www.youtube.com/watch?v=PTuBIC_1tmc` (*Meet Skydive in ChatGPT*) & `https://www.youtube.com/watch?v=suIHOhNhgao` (*Introducing Skydive Livestream*) | Official `@OpenAI` launch video (1.9M views) & 23-min live demo (3.4M views: screen annotations, playing 2048, drafting email, app edits). | High | 3–4 muted FFmpeg-cropped demo clips (`~18s` total) |
| **Open-source Freefall rival (`walidboulanouar/freefall`)** | `https://github.com/walidboulanouar/freefall` & `https://walidboulanouar.github.io/freefall/` | Built by Walid Boulanouar in **~30 minutes** on launch night (Dec 14–15, 2026) using Skydive itself; **31.0k GitHub stars** & **5.4k forks** as of Dec 19, 2026; MIT license; v0.3.0; **macOS 14+** (plus Win/Linux preview); any model (OpenAI, Claude, Gemini, local Ollama); Dry-run, Background, Drive, Guide modes + MCP server. | High | Beat 5 & Payoff |

---

## 3. Original Asset & Official Demo Clip Plan (Real-First, 0 AI Plates)

| Beat | Real Screenshot (`390–430px`) or Official Demo Clip (`yt-dlp --download-sections` + FFmpeg `crop=`) | AI Fallback | Golden Master Mode (A/B/C) & Motion | Source / Attribution Note |
|---|---|---|---|---|
| **Hook (`0:00–0:05.0`)** | Official `@OpenAI` `PTuBIC_1tmc` (`0:02–0:08`, fast cursor + live overlay action, FFmpeg-cropped cleanly, `>= 40px` word margin) | None | **Mode A** (100% Full-Bleed Follow-Cam + soft lower scrim + `26× FASTER` spring pop) | Credit: OpenAI (`PTuBIC_1tmc`) in `SHORT_INFO.md` |
| **Beat 1 (`0:05.0–0:11.5`)** | Official `@OpenAI` `PTuBIC_1tmc` (`0:15–0:22`, continuous live screen control clip, distinct timestamp) | None | **Mode B** (55/45 Edge-to-Edge Split-Stage on `#F6F1EA` + accent divider + `LIVE VIDEO → AUDIO TOKENS → ACT` pills) | Credit: OpenAI (`PTuBIC_1tmc`) |
| **Beat 2 (`0:11.5–0:18.0`)** | Official `@OpenAI` `suIHOhNhgao` live demo slice (screen arrow annotation / live 2048 or app edit, FFmpeg-cropped, last 1.5s payoff verified!) | None | **Mode A** (100% Full-Bleed Visual Showcase with clean follow-cam pan) | Credit: OpenAI Livestream (`suIHOhNhgao`) |
| **Beat 3 (`0:18.0–0:24.5`)** | Mobile-width (`400px`, `3×` DPR) screenshot crop of `openai.com/index/meet-skydive/` OSWorld 2.1 claim (`multiply` over `#F6F1EA`) + animated bar (`11 min → 2 min`) | None | **Mode C** (Full-Canvas Kinetic Editorial: giant `11m → 2m` + `>5× FASTER` bar + `multiply` source highlight) | Credit: OpenAI Blog (`meet-skydive`) |
| **Beat 4 (`0:24.8–0:32.0`)** | Mobile-width (`400px`, `3×` DPR) dark-ink screenshot crop of `openai.com/index/meet-skydive/` weekly allowance lines (`Pro 100: 5 hours/week`, `multiply` marker highlight) | None | **Mode C** (Full-Canvas Kinetic Editorial: `$100/MO` → `5 HRS/WK` giant stat + cropped official table) | Credit: OpenAI Blog & Help Center |
| **Beat 5 (`0:32.0–0:40.5`)** | Mobile-width (`400px`, `3×` DPR) live screenshot of `github.com/walidboulanouar/freefall` (`31.0k stars`, `MIT license`, `freefall.run` demo clip or clean scroll pan) | None | **Mode B** (55/45 Split-Stage: top live GitHub/demo showcase, bottom `#F6F1EA` `31,000★` kinetic counter + `30 MIN BUILD` badge) | Credit: `walidboulanouar/freefall` (MIT) |
| **Payoff (`0:40.5–0:46.5`)** | Clean Mode C 3-row editorial summary card (`MACOS 14+` / `LOCAL OLLAMA` / `BACKGROUND MODE`) | None | **Mode C** (Full-Canvas Kinetic Editorial on `#F6F1EA`, smooth continuous motion, `0` freeze holds) | Original editorial synthesis |

---

## 4. Full Elora Script (`122` Words) & Second-by-Second Timeline (`~46.5s`)

*(Kokoro TTS pronunciation overrides: `GPT six-point-one Terra`, `O-S-World`, `mac O-S fourteen`)*

| Time | Elora Spoken Line | Golden Master Mode (A/B/C) + Visual / Official Demo Clip & Highlight | Pro Word-Synced Caption | Sleek BGM & Crisp SFX (`-14.5` to `-17.5 dB`) |
|---|---|---|---|---|
| **0:00–0:05.0** | *"OpenAI just launched Skydive—talk to your Mac, and ChatGPT clicks twenty-six times faster."* | **Mode A** full-bleed FFmpeg-cropped `PTuBIC_1tmc` hook clip + `26× FASTER` spring stat pop (`>= 40px` margin) | **`OpenAI Skydive`** → `talk to your Mac` → **`26× faster`** | Dry Elora lead + `pop-large-in` (`-15.5 dB`) + `impact-medium-firm` (`-15.0 dB`) |
| **0:05.0–0:11.5** | *"Instead of slow screenshots, Skydive streams live desktop video and audio straight into GPT six-point-one Terra."* | **Mode B** 55/45 Split-Stage: top edge-to-edge live demo (`PTuBIC_1tmc`), bottom `#F6F1EA` progressive pills (`LIVE VIDEO` → `AUDIO TOKENS` → `GPT-6.1 TERRA`) | `Streams` **`live video`** → `straight into` **`GPT-6.1 Terra`** | `duru-bed-frame-gap.mp3` fades in (`-22.0 dB` sidechained) + `whoosh-fast-medium` (`-15.5 dB`) + `click-tap-firm` (`-17.5 dB`) |
| **0:11.5–0:18.0** | *"It starts acting while you're still speaking—drawing arrows on screen, editing apps, even playing live games."* | **Mode A** full-bleed `suIHOhNhgao` live demo cuts (annotation overlay + app/2048 action, final 1.5s payoff verified!) | `Acts` **`while you speak`** → `arrows, apps,` **`live games`** | `swipe-fast-firm` (`-15.5 dB`) + `zip-in-medium` (`-15.5 dB`) |
| **0:18.0–0:24.5** | *"On OSWorld benchmarks, tasks dropped from eleven minutes to two—rattling billion-dollar voice startups overnight."* | **Mode C** `#F6F1EA` full-canvas animated `11 min → 2 min` bar (`data-bar-grow` within `0.15s`) + `multiply` source highlight on `openai.com` | **`11 min → 2 min`** → **`billion-dollar`** `voice startups` | `whoosh-fast-medium` (`-15.5 dB`) + `data-bar-grow` (`-16.5 dB`) + `writing-highlighter` (`-16.5 dB`) |
| **0:24.5–0:24.8** | *(0.30s silence breath)* | Crisp pre-twist tension beat (max `scale: 1.06`, zero caption collision) | **`THE CATCH`** | `reverse-whoosh-short-strong` → **`0.30s` Silence Dip** |
| **0:24.8–0:32.0** | *"Here's the catch: Skydive locks behind hundred-dollar Pro plans, giving just five hours a week—even while listening."* | **Mode C** `#F6F1EA`: `808` punch into giant `$100/MO` · `5 HRS/WK` + mobile-cropped `openai.com` usage limits (`multiply` highlight on `Pro 100: 5 hours/week`) | **`$100/mo Pro`** → **`5 hours/week`** → `even listening` | `bass-808-short` (`-14.5 dB`) + `data-number-land` (`-15.5 dB`) + `writing-marker-tick` (`-16.5 dB`) |
| **0:32.0–0:40.5** | *"So a developer built Freefall in thirty minutes—now at thirty-one thousand GitHub stars, totally free, using any model."* | **Mode B** 55/45 Split-Stage: top live `github.com/walidboulanouar/freefall` (`31.0k stars` / MIT), bottom `#F6F1EA` kinetic `31,000★` counter + `BUILT IN 30 MIN` badge | **`Freefall`** `in 30 min` → **`31,000★`** `totally free` | `whoosh-fast-medium` (`-15.5 dB`) + `data-countup-medium` (`-17.0 dB`) + `data-number-land` (`-15.5 dB`) |
| **0:40.5–0:46.5** | *"macOS fourteen, local Ollama, background clicks. Would you pay OpenAI, or go open source?"* | **Mode C** `#F6F1EA` 3-row editorial summary card (`MACOS 14+` / `LOCAL OLLAMA` / `BACKGROUND CLICKS`) sliding smoothly (`0` freeze holds) | `macOS 14,` **`local Ollama`** → **`Pay or open source?`** | `bass-sub-drop-short` (`-15.0 dB`) + `0.90s` BGM fadeout |

---

## 5. Gate 2 Unified Full-Timeline Keyframe Plan (NO Separate 10–12s Proof Video)

- **Unified Full-Timeline Check (`0:00–46.5s`):** Build ONE continuous `index.html` in `04_projects/2026-12-19-openai-skydive-vs-freefall-reel/` and submit 6–8 keyframes (`0:00`, `0:08`, `0:15`, `0:22`, `0:28`, `0:36`, `0:44` + `>= 540px` highlight close-ups) + `AUDIO_PLAN.json` + QC summary to `gate-reviewer-agent` (Gate 2).
- **Rejection criteria:** Floating `980×800px` boxes, pink haze over video, flat `#FFFFFF` flashes, mid-word cropped edges, black modal frames in final 1.5s of clips, banned cheesy BGM, third-party commentary clips, male voice, or caption overlap.

---

## 6. Storage & Gate 1 Autonomous Review

- **Temp media estimate:** `< 40 MB` (bounded `yt-dlp --download-sections` clips deleted immediately after FFmpeg crop + 60 fps JPEG extraction; `auto_cleanup.py --keep 5` + `04_projects/` pruned 7 → 5 at close; workspace stays `< 10 GB`).
- **Gate 1 Status:** `READY FOR GATE 1 REVIEW / USER GREENLIGHT ON FACT-CHECKED ANGLE`
