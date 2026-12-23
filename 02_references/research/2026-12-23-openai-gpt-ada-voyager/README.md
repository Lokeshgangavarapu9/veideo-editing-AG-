# Research + Beat-Contract Reel Plan — 2026-12-23-openai-gpt-ada-voyager

> Created in **Stage 1–3** under `00_PRODUCTION_SYSTEM/MASTER_PRODUCTION_STANDARD.md`. Submit to **`.agents/skills/gate-reviewer-agent/SKILL.md` (Gate 1)** before generating audio, visuals, or video.

## 0. Request Interpreter & Editorial Mode
- **Raw user request / URL:** Plan Reel 1: `gpt-ada`
- **Inferred deliverable / target duration / platform:** YouTube Short / Reel (9:16, ~45–48s, Video 01)
- **Primary Editorial Mode (pick ONE):** `live-product-demo`
- **Host & Voice Direction:** **Elora** (`Kokoro-82M ONNX`, `af_heart`, per-line `speed` `0.98–1.12` + `emphasis`, vocal presence EQ `2.5–4 kHz` + `-22` to `-25 dB` BGM ducking). Audition 2–3 hook takes on `0:00–0:05` before locking. Pronunciation check: `GPT-Ada` ("G-P-T Ay-duh"), `CRITTERZ` ("Critters"), `RISC-V` ("Risk-Five").
- **One-sentence thesis & hook curiosity gap:** OpenAI's secret invite-only **GPT-Ada** doesn't just spit out AI video clips—it opens Unreal Engine, Blender, chip simulators, and real robots to build **editable** 3D worlds and working hardware from scratch, which raises one huge question: why can't regular ChatGPT users touch it yet?
- **Fact-checks / assumptions requiring attention:** Confirmed Dec 21, 2026 launch under **OpenAI Voyager** (51st OpenAI release of 2026). Invite-only enterprise preview (Codex/API/partners); no public price or general release date announced. CPU design booted Linux *in simulation* (no physical silicon shown).

### 0B. 3-Variant Hook Lab (Mandatory Before Gate 1 — Pick ONE Winner)
- **Hook A (Striking Real Visual):** Full-bleed muted official OpenAI *CRITTERZ* Unreal Engine playable 3D world / Blender rally-car demo moving on frame 1 — *"OpenAI just dropped a secret AI that built two playable Unreal Engine games in two weeks."*
- **Hook B (Bold Number / Claim):** Counter ticking `0 → 51` over official OpenAI Voyager release showcase — *"OpenAI dropped fifty-one models this year—and saved its wildest one for invite-only."*
- **Hook C (Question / Contradiction):** Split-screen of AI video clip vs. live editable Unreal Engine viewport — *"Why did OpenAI kill Sora... and then build an AI that codes whole 3D worlds in Unreal Engine?"*
- **Recommended Winner & Why:** **Hook A (Striking Real Visual)** — puts immediate frame-1 motion (`first_1s_mean_diff >= 1.0`) from the official *CRITTERZ* / Blender demo on screen, lands the core claim by `~0.8s`, and gives `thumbnail.png` an unmistakable 3D-world hero visual.

## 1. Reference Craft Notes & Active Learning Memory Check
- **Relevant Benchmark Craft Notes (`@vaibhavsisinty/shorts`, `@VarunMayya/shorts`, `@manavgolecha/shorts`):** Fast visual proof-first hook in `0–2s`, rapid real-world demo stack (game → chip → robot → physics) with zero dead cream text walls, spring-popped colorful tool/brand logos (`OpenAI`, `Unreal Engine`, `Blender`, `Linux`) synced to speech, and a sharp reality-check ending.
- **Active `LEARNING_MEMORY.md` Defects Blocked:**
  - Bold Voice Mix: Forward `2.5–4 kHz` presence EQ + `-22` to `-25 dB` BGM ducking.
  - Zero Blank Text-Card Walls: Every beat pairs with official OpenAI demo footage, graphical visual UI/schematic, or mobile-width primary screenshots.
  - Colorful Brand Logo Popups: Spring-pop real colorful `OpenAI`, `Unreal Engine`, `Blender`, and `Linux` logos via `_lib/motion.js` `springPop`.
  - Payoff & Margin Safety: Inspect final `1.5s` of every demo clip; enforce `>= 40px` margin and active `72–96px` captions (`_lib/captions.js`) through closing CTA.
- **Audio Strategy (`02_references/AUDIO_CLIPS_REFERENCE.md`):** Sleek modern BGM `duru-bed-rhythm-perspective.mp3` (approved), with 2–3 intentional `0.25–0.35s` drops/risers (`LRA >= 2.5 LU`) at the "beyond games" turn and the "invite-only catch" turn; selective crisp micro-SFX on logo pops and stat reveals (`sfx: null` on quiet breath beats).

## 2. Primary-Source Claim Ledger

| Claim ID | Claim / Fact | Exact Primary Source URL | Section / Timestamp | Confidence |
|---|---|---|---|---|
| C01 | OpenAI announced **GPT-Ada** on Dec 21, 2026 as the first invite-only model in **OpenAI Voyager** (51st OpenAI release of 2026), named after Ada Lovelace. | https://community.openai.com/t/introducing-openai-voyager-and-gpt-ada/1444596 ; https://fortune.com/2026/12/21/openai-debuts-gpt-6-2-cyber-and-gpt-ada-bringing-its-model-release-count-to-over-50-for-the-year/ | Official Announcement & Fortune 2026 Release Table | High |
| C02 | GPT-Ada built two playable games in two weeks (*CRITTERZ* Island playable 3D world + *Bite Size Town* in Unreal Engine) and a Blender rally-car scene with editable geometry, UVs, PBR textures, and rigs (12-hour persistent runs). | https://community.openai.com/t/introducing-openai-voyager-and-gpt-ada/1444596 ; https://www.meshy.ai/blog/gpt-ada-release | Official Voyager Early Results | High |
| C03 | Beyond games: designed a RISC-V CPU core from a written spec that booted Linux in simulation; controlled a robot on unseen tasks (unloading a 3D-printed vase; improving from missing 12/59 piano notes to 59/59 in <20 min); boosted GPT-6.3 Astra Codex throughput by >30%. | https://community.openai.com/t/introducing-openai-voyager-and-gpt-ada/1444596 ; https://www.meshy.ai/blog/gpt-ada-release | Official Voyager Early Results | High |
| C04 | Helped physicists make progress on cosmology & real-time Standard Model particle simulations; scored 91% on MirrorCode and 96.97% vs GPT-6.3 Astra's 96.59% on GPQA Diamond. | https://openai.com/index/gpt-ada-physics/ ; https://www.buildfastwithai.com/blogs/gpt-ada-review | OpenAI Physics Post & System Card Summary | High |
| C05 | Access is strictly invitation-only enterprise preview (Codex, API, partner platforms) with no public ChatGPT rollout date or pricing yet; GPT-6.3 Astra remains the public flagship. | https://www.buildfastwithai.com/blogs/gpt-ada-review ; https://www.meshy.ai/blog/gpt-ada-release | Access & Availability | High |

## 3. Asset & Rights Ledger

| Asset ID | Asset Type | Source URL / Capture Spec | Rights Status | Attribution Note |
|---|---|---|---|---|
| A01 | `official_demo` | Official OpenAI *CRITTERZ* / Unreal Engine & Blender rally-car clips (cropped 9:16, muted, `3–5s` cuts) | `press_kit_permitted` | Source: OpenAI Voyager / GPT-Ada announcement (Dec 21, 2026) |
| A02 | `official_demo` | Official OpenAI GPT-Ada robot (3D-printer vase / piano) & RISC-V simulation clip (`3–4s` cuts) | `press_kit_permitted` | Source: OpenAI Voyager announcement (Dec 21, 2026) |
| A03 | `mobile_screenshot` | Mobile-width (`390px`, `3×` DPR) dark-ink capture of `openai.com/index/gpt-ada-physics/` + Voyager announcement | `original_capture` | Capture via `chrome-devtools` MCP; `multiply` highlight sweep |
| A04 | `labelled_diagram` | Colorful brand/app logos (`OpenAI`, `Unreal Engine`, `Blender`, `Linux`, `Codex`) + native big-number comparison graphic (`91% MirrorCode`, `+30% Codex`, `96.97% vs 96.59%`) | `editorial_screenshot_fallback` | Official brand marks + original HTML/SVG graphics on `#F6F1EA` |

## 4. Full Elora Script & Beat Contracts (~46s, ~118 words)

| Beat & Time | Elora Spoken Line (+ Prosody/Pause Cue) | Viewer Takeaway & Claim ID | Asset ID, Visual Purpose & Framing | Motivated Camera Motion & Transition Reason | Caption Mode & Audio |
|---|---|---|---|---|---|
| B01 (`0:00–0:04`) | "OpenAI just dropped a secret AI that built **two playable Unreal Engine games** in two weeks." `[speed: 1.06, emphasis: secret, two playable]` | Immediate visual hook + core achievement (`C01, C02`) | `A01` — Mode A full-bleed *CRITTERZ* playable 3D world clip; colorful `OpenAI` + `Unreal Engine` logo `springPop` | `punchIn` on frame 1 (`first_1s_mean_diff >= 1.0`) → clean cut | `_lib/captions.js` (78px); BGM enters crisp, subtle pop SFX on logos |
| B02 (`0:04–0:11`) | "It's called **GPT-Ada**—OpenAI's **fifty-first** model this year—and unlike AI video generators, it doesn't just fake pixels." `[speed: 1.04, pause 0.2s]` | Distinguishes editable 3D engineering from video generation (`C01, C02`) | `A01` + `A04` — Mode B split: Blender rally-car clip top + `51 MODELS IN 2026` native counter & `Blender` logo pop bottom | `numberCount` (`0→51`) + `parallaxDrift` → `whipSlide` | Captions active; BGM steady under `-23 dB` ducking |
| B03 (`0:11–0:18`) | "It actually opens **Unreal Engine** and **Blender**, writes the code for twelve straight hours, and hands you **editable 3D worlds** with real rigs and physics." `[speed: 1.05]` | Explains *how* it works (12h persistent tool use) (`C02`) | `A01` + `A04` — Official character rig/environment clip + colorful `Unreal Engine` & `Blender` icon `springPop` synced to words | `cursorFollowPan` over editable viewport → clean cut | Captions active; tactile click SFX on tool icons (`>= 80ms` gap) |
| B04 (`0:18–0:27`) | "And games aren't even the craziest part. `[0.25s drop]` GPT-Ada designed a **RISC-V CPU** that booted **Linux** in simulation—and trained a real robot to play **all fifty-nine piano notes** in under twenty minutes." `[speed: 1.02, emphasis: RISC-V, Linux, fifty-nine]` | Proves cross-domain hardware + robotics jump (`C03`) | `A02` + `A04` — Mode B/A: official robot piano/vase clip + `Linux` logo pop + animated `47/59 → 59/59` progress graphic | `0.25s` audio drop + `impactShake` on CPU turn → `whipSlide` to robot clip | Captions active; brief BGM drop then riser (`LRA >= 2.5 LU`) |
| B05 (`0:27–0:35`) | "It even boosted OpenAI's own **Codex** speed by **thirty percent**, hit **ninety-one percent** on MirrorCode, and helped physicists model quantum particles." `[speed: 1.05]` | Concrete engineering & science proof (`C03, C04`) | `A03` + `A04` — Mobile-width `openai.com/index/gpt-ada-physics/` capture with `multiply` highlight sweep + native `+30%` / `91%` big-stat overlay | `highlightSweep` + `numberCount` → `flashThroughPaper` | Captions active; `sfx: null` on second half for clean pacing |
| B06 (`0:35–0:46`) | "Here's the catch: `[0.25s pause]` **you can't use it yet.** GPT-Ada is locked inside invite-only **OpenAI Voyager** for enterprises—while everyone else stays on GPT-6.3 Astra. Would you trust an AI to ship your next game or chip?" `[speed: 1.00, emphasis: can't use it, Voyager]` | Clear reality check + engaging closing question (`C05`) | `A03` + `A04` — Voyager invite-gate mobile screenshot + `96.97% vs 96.59%` GPQA comparison card (never blank cream wall) | `punchIn` on invite badge → clean settle | Captions **stay active through closing CTA**; BGM resolves cleanly |

## 5. Gate 2 Whole-Video Proxy & Technical QC Plan
- **Pre-Render Gate 2 (Fail-Closed):** Render `render_video.py --draft` (`540×960`, 30fps + full audio), run `python 00_PRODUCTION_SYSTEM/qa_gate.py draft_proxy.mp4 --draft` (`qa_gate.json` PASS), and inspect dense `1–2s` + scene-boundary contact sheet (including `>= 540px` highlight crops and final `1.5s` of every clip).
- **Post-Render Verification:** Final 60 fps BT.709 MP4 verified with `qa_gate.py` (`-14.0 LUFS`, `<= -0.9 dBTP`, `0` freezes, `0` black frames).

## 6. Storage & Gate 1 Status
- **Temp media estimate:** ~80–120 MB temp clips (deleted immediately after render; `auto_cleanup.py --keep 5`; workspace `< 10 GB`).
- **Gate 1 Status:** `ready for gate-reviewer-agent (Gate 1)`
