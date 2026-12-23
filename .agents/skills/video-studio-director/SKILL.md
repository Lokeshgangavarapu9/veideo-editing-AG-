---
name: video-studio-director
description: "v2.1 Closed-Loop AI Video Studio Orchestrator for Google Antigravity (`@eliora-h2z`). Runs the full 00->07->00 self-improving loop automatically for EVERY future reel: Stage 0 analytics & 20-video anti-sameness audit, isolated Route 1 (Visual Craft) & Route 2 (AI News Demand) research, Pre-Storyboard Merge Gate + 3-Proof Storyboard + Claim/Rights Ledger + APPROVE stop, rotating Visual Grammars (G1/G2/G3), Evidence-Only Gate 2 QC (zero self-PASS), final 60fps BT.709 export, and post-publish learning loop under 10 GB."
---

# AI Video Studio Director v2.1 — Closed-Loop Orchestrator (`@eliora-h2z`)

> **BINDING AUTHORITY:** Every time the user sends *any* prompt (even `"build a reel about X"`), execute this exact **v2.1 Closed Loop** for **this video AND every future video**.
> Read in order: `README.md` → `00_PRODUCTION_SYSTEM/MASTER_PRODUCTION_STANDARD.md` → `01_channel_brand/FACELESS_RULES.md` → `01_channel_brand/LEARNING_MEMORY.md` → `00_PRODUCTION_SYSTEM/EVIDENCE_QC_AND_BUDGET.md` → `07_youtube_analytics/reports/next_video.md`.

---

## Stage 0 — Pre-Flight, Analytics Intake & 20-Video Anti-Sameness Audit
1. Check `07_youtube_analytics/reports/next_video.md` and `07_youtube_analytics/data/experiments.json` (`schema_version 2.0`) to pick **one major variable to test** for this video.
2. Audit `07_youtube_analytics/data/videos.json` + `01_channel_brand/CONTENT_SCHEDULE.md` (last 20 planned/published videos) to guarantee:
   - Distinct title formula (R2) and distinct opening phrasing (R3).
   - **Rotated Visual Grammar:** Never repeat the previous video's grammar (`G1: Light Studio Card Stage` → `G2: Full-Screen Proof UI` → `G3: Dark Terminal & Diagram Stage`).
   - Distinct transition set (never `cameraPan left` on every beat), distinct music track, and varied CTA.

## Stage 1–2 — Isolated Dual-Route Research (`.agents/skills/research/SKILL.md`)
Keep research strictly isolated into two routes:
- **Route 2 (`02_references/ROUTE_2_AI_CONTENT_NEWS.md`):** Validate AI news demand & gather 3–5 primary sources (URL + date + exact allowed wording). Business rule: **Shorts = Discovery** (`~$0.02–$0.20` est. Shorts RPM); monetize via long-form, affiliates, sponsors, or digital products.
- **Route 1 (`02_references/ROUTE_1_VISUAL_QUALITY.md`):** Pick the next rotating Visual Grammar (`G1 / G2 / G3`), motion primitives (`04_projects/_lib/motion.js` v2.0), and kinetic typography rules (`04_projects/_lib/captions.js` v2.0).

## Stage 3 — Pre-Storyboard Merge Gate & Hard `APPROVE` Stop (Gate 1)
Create `02_references/research/<YYYY-MM-DD>-<slug>/README.md` containing:
1. **Merge Gate Table** (Route 2 topic demand + Route 1 rotating grammar + 20-video anti-sameness + `FACELESS_RULES.md` R1–R12 + `experiments.json` single variable).
2. **Revised Storyboard Table (`40–44s`, MAX 3 Proofs Total):** `Time | Voice Line | Visual Proof | Camera/Motion | Kinetic Typography | Music & SFX | Transition`. Frame 1 = focal visual + Hook text ONLY (zero duplicate top tag or card header).
3. **Claim, Rights & AI Disclosure Ledger:** Source URL, date, exact allowed wording, proof asset, and confidence for every number/claim (`No source = remove claim`), plus music, SFX, font, logo, and screenshot rights + YouTube AI disclosure decision. Recreated UI must never imitate an official alert/notice.
4. **Evidence QC Plan** with every check marked **`PENDING_EVIDENCE`** (never self-PASS).
5. Run `.agents/skills/gate-reviewer-agent/SKILL.md` (Gate 1) and **STOP for user `APPROVE`** before writing `segments.json`, `AUDIO_PLAN.json`, or `index.html`.

## Stage 4a — Unified Build & Draft Evidence Package (Only After `APPROVE`)
1. Generate Elora VO (`py -3.11 .agents/skills/music/scripts/tts_kokoro.py`, `af_heart`, staccato 3–6 word clauses, `0.25s` voice pause before Reveal, `0.30s` hard music dropout before Catch, `2.5–4 kHz` presence EQ).
2. Mix modern low-end electronic/bass BGM (`22–25 dB` below voice; BANNED: `duru-ai-ep2-music.mp3`, `duru-reacts.mp3`) + purposeful SFX (`>= 80 ms` spacing; `12–20 ms` micro-fades on dropouts).
3. Build ONE unified `index.html` (`1080×1920`) using `04_projects/_lib/motion.js` (v2.0) and `04_projects/_lib/captions.js` (v2.0) matching the assigned grammar (`G1 / G2 / G3`)—**zero** 50/50 beige split-screens, **zero** scraped clips with cropped edge text, **zero** repeated clips.
4. Render `draft_proxy.mp4` (`540×960`, 30fps) and produce all required Gate 2 evidence (`00_PRODUCTION_SYSTEM/EVIDENCE_QC_AND_BUDGET.md`):
   - 5-point contact sheet (`0s, 1s, 3s, midpoint, final`) + red YouTube Shorts safe-zone overlay.
   - `390px` phone-size caption legibility preview.
   - Measured FFmpeg `ebur128` on isolated `voice.wav`, `bgm_ducked.wav`, and final mix (`-14.0 ± 0.5 LUFS`, `<= -1.0 dBTP`) + `silencedetect` + caption sync drift (`<= 50 ms`) + `250 Hz–6 kHz` phone-speaker intelligibility check + `qa_gate.py draft_proxy.mp4 --draft`.
   - Timed render & storage report (draft `<= 45s` & `<= 8 MB`; `assets/ <= 120 MB`; workspace `< 10 GB`).
5. Submit to `.agents/skills/gate-reviewer-agent/SKILL.md` (Gate 2 — **FAIL-CLOSED, NO SELF-PASS**).

## Stage 4b — Final 60fps BT.709 Export & Storage Cleanup
Upon Gate 2 `APPROVE` with evidence attached:
1. Render single lossless PNG-piped `1080×1920`, `60 fps`, `libx264 -crf 19 -preset slow`, `yuv420p` TV + BT.709, `AAC 48kHz 160k`, `+faststart` (`<= 40 MB`) into `05_exports/shorts/YYYY-MM-DD/<slug>.mp4` with `thumbnail.png` and `SHORT_INFO.md`.
2. Run `python 00_PRODUCTION_SYSTEM/qa_gate.py <export.mp4>` (`qa_gate_final.json` PASS) and `python .agents/skills/video-studio-director/scripts/auto_cleanup.py --keep 5`. Delete raw temp frames/stems immediately.

## Stage 5–6 — Critic Audit & Closed Post-Publish Learning Loop
1. Run `.agents/skills/reel-critic-agent/SKILL.md` + `.agents/skills/learn/SKILL.md` (material timestamped findings only; promote validated repeatable root causes to `LEARNING_MEMORY.md`).
2. After manual YouTube Studio upload, run `py -3.11 07_youtube_analytics/scripts/own_report.py --register ...` and log all 13 fields in `07_youtube_analytics/data/experiments.json` so Stage 0 of the next video starts with live data automatically.
