# Research + Beat-Contract Reel Plan — <YYYY-MM-DD>-<slug>

> Created in **Stage 1–3** under `00_PRODUCTION_SYSTEM/MASTER_PRODUCTION_STANDARD.md`. Submit to **`.agents/skills/gate-reviewer-agent/SKILL.md` (Gate 1)** before generating audio, visuals, or video.

## 0. Request Interpreter & Editorial Mode
- **Raw user request / URL:**
- **Inferred deliverable / target duration / platform:** YouTube Short / Reel (9:16, ~35–55s)
- **Primary Editorial Mode (pick ONE):** `live-product-demo` | `documentary-editorial` | `kinetic-data-explainer` | `creator-led-commentary` | `cinematic-conceptual`
- **Host & Voice Direction:** **Elora** (`Kokoro-82M ONNX`, `af_heart` / `af_bella` / `af_nova`) — include per-sentence emphasis, pause cues, and pronunciation overrides; audition 2–3 candidates on the first 5s before locking.
- **One-sentence thesis & hook curiosity gap:**
- **Fact-checks / assumptions requiring attention:**

### 0B. 3-Variant Hook Lab (Mandatory Before Gate 1 — Pick ONE Winner)
*(Write 3 genuinely distinct 0–2s openers; Gate 1 selects the winner and states why. Put the strongest real clip/visual in 0–3s—data cards come after.)*
- **Hook A (Striking Real Visual):** `<exact visual + 0–2s spoken line>`
- **Hook B (Bold Number / Claim):** `<exact big figure/comparison + 0–2s spoken line>`
- **Hook C (Question / Contradiction):** `<exact tension/contradiction + 0–2s spoken line>`
- **Recommended Winner & Why:** `<A / B / C — 1-sentence justification + confirm motion in frame 1 & claim legible by ~0.8s>`

## 1. Reference Craft Notes & Active Learning Memory Check
- **Relevant Benchmark Craft Notes** *(selectively draw retention/hook/pacing/presence principles from `@vaibhavsisinty/shorts`, `@VarunMayya/shorts`, `@manavgolecha/shorts` — no surface cloning)*:
- **Active `LEARNING_MEMORY.md` Defects Blocked:** `<confirm each active item under ## Active Regression Checks is explicitly blocked>`
- **Audio Strategy (`02_references/AUDIO_CLIPS_REFERENCE.md`):** `<sleek local BGM track (BANNED: duru-ai-ep2-music.mp3 / duru-reacts.mp3), energy curve, designed silence beat, and selective SFX only where meaningful>`

## 2. Primary-Source Claim Ledger (Compact: 3–5 Authoritative Sources)

| Claim ID | Claim / Fact | Exact Primary Source URL | Section / Timestamp | Confidence |
|---|---|---|---|---|
| C01 | | | | High / Medium |

## 3. Asset & Rights Ledger (Real-First, Story-Dependent Clip Share, 0–3 Selective AI Max)

| Asset ID | Asset Type (`official_demo` / `mobile_screenshot` / `labelled_diagram` / `photorealistic_ai`) | Source URL / Capture Spec | Rights Status (`press_kit_permitted` / `open_license_mit_cc` / `original_capture` / `permission_verified` / `editorial_screenshot_fallback`) | Attribution Note |
|---|---|---|---|---|
| A01 | | | | |

## 4. Full Elora Script & Beat Contracts

*(Every beat must prove or advance the spoken line. Explicit `visual_purpose: typography_or_data` and `sfx: null` are first-class choices.)*

| Beat & Time | Elora Spoken Line (+ Prosody/Pause Cue) | Viewer Takeaway & Claim ID | Asset ID, Visual Purpose & Framing (`Mode A/B/C` or `typography_or_data`) | Motivated Camera Motion & Transition Reason | Caption Mode & Audio (`music_state` + `sfx` or `null`) |
|---|---|---|---|---|---|
| B01 (`0:00–0:03`) | | | | | |

## 5. Gate 2 Whole-Video Proxy & Technical QC Plan
- **Pre-Render Gate 2 (Fail-Closed):** Render a fast low-res whole-video proxy MP4 (`540×960`, 30fps + full audio) AND a dense contact sheet (`1–2s` intervals + every scene boundary + `>= 540px` highlight close-ups + final `1.5s` of every embedded clip) for `gate-reviewer-agent`.
- **Post-Render Verification:** Inspect exact final 60 fps BT.709 MP4 (`ffprobe`, `-14.0 LUFS`, `<= -1.0 dBTP`, `0` unintended `freezedetect` holds).

## 6. Storage & Gate 1 Status
- **Temp media estimate:** `<MB>` (raw downloads & temp clips deleted after render; `auto_cleanup.py --keep 5` + `04_projects/` pruned to 5; workspace `< 10 GB`)
- **Gate 1 Status:** `awaiting gate-reviewer-agent (Gate 1)`
