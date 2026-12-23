# Approval Gates v2.1 (Fail-Closed 3-Agent Closed Loop — Zero Self-PASS)

Never skip Gate 1, Gate 2, or Gate 3. Gate 1 and Gate 2 are enforced by **`.agents/skills/gate-reviewer-agent/SKILL.md`**. **No check may ever be marked `PASS` without concrete evidence.**

---

## Gate 1 — Pre-Storyboard Merge Gate, Storyboard & Claim/Rights Ledger (Hard Stop)
Before writing `segments.json`, `AUDIO_PLAN.json`, or `index.html`, submit:
- `01_channel_brand/LEARNING_MEMORY.md` + `01_channel_brand/FACELESS_RULES.md`
- `07_youtube_analytics/data/videos.json` + `07_youtube_analytics/data/experiments.json` + `01_channel_brand/CONTENT_SCHEDULE.md`
- `02_references/research/<YYYY-MM-DD>-<slug>/README.md`

**Mandatory Gate 1 Checks (Instant REJECT on any failure):**
1. **Merge Gate Table Present:** Combines Route 2 topic demand + Route 1 rotating visual grammar (`G1 / G2 / G3`) + `FACELESS_RULES.md` R1–R12 + active analytics experiment (`one_major_variable_per_video`).
2. **20-Video Anti-Sameness Audit:** Title, hook structure, visual grammar, transition set, music track, and CTA verified distinct against the last 20 planned/published videos. Never `cameraPan left` on every beat; never the same grammar twice in a row.
3. **Hard 3-Proof Cap (`40–44s`):** Maximum 3 proofs total (or 2 proofs + 1 single hero benchmark). Zero feature-list bloat.
4. **Frame 1 One-Graphic-Idea Rule:** Frame 1 shows focal visual + Hook text ONLY (zero duplicated top tags/card headers).
5. **Claim, Rights & AI Disclosure Ledger:** Every number/claim has verified primary Source URL, date, exact allowed wording, proof asset, and confidence (`No source = remove claim`). Includes music, SFX, font, logo, and screenshot rights log + YouTube AI disclosure decision. Recreated UI must never impersonate an official alert/notice.
6. **Human Storyboard Sign-Off:** Present Storyboard Table + Claim/Rights Ledger + Merge Gate + Evidence QC Plan (`PENDING_EVIDENCE`) and **STOP** until the user replies `APPROVE` (unless the user explicitly requested autonomous execution for that run).

---

## Gate 2 — Stage 4 Evidence-Only Draft QC (FAIL-CLOSED, NO SELF-PASS)
After building `index.html` (`_lib/motion.js` v2.0, `_lib/captions.js` v2.0) and generating Elora VO + audio stems, render `draft_proxy.mp4` and attach **all** evidence required by `00_PRODUCTION_SYSTEM/EVIDENCE_QC_AND_BUDGET.md`:
1. **5-Point Contact Sheet** (`0.0s`, `1.0s`, `3.0s`, `midpoint`, `final frame`) with **red YouTube Shorts safe-zone overlay**.
2. **`390px` Phone-Size Caption Legibility Preview** (`0.0s`, `midpoint`, `final`).
3. **Measured Audio Report (`ebur128` + `silencedetect`):** Isolated `voice.wav` LUFS (`-14.5` to `-13.5`), isolated `bgm_ducked.wav` LUFS (`-36` to `-39`, i.e., `22–25 dB` below voice), final mix (`-14.0 ± 0.5 LUFS`, `<= -1.0 dBTP`), `>= 0.25s` Reveal voice pause, `>= 0.30s` Catch music dropout, and `250 Hz–6 kHz` phone-speaker intelligibility check.
4. **Caption Sync Drift (`<= 50 ms`)** + `qa_gate.py draft_proxy.mp4 --draft` (`qa_gate.json` PASS).
5. **Render & Storage Budget Proof:** Draft `<= 45s` & `<= 8 MB`, `assets/ <= 120 MB`, total workspace `< 10 GB`.

**Fail-Closed Rule:** Missing any artifact above = instant `VERDICT: REJECT`. Only upon `VERDICT: APPROVE` with evidence attached may the builder render the single final 60fps BT.709 MP4.

---

## Gate 3 — Stage 5–6 Critic Audit & Post-Publish Learning Loop (`reel-critic-agent` + `learn` + `youtube-analytics-agent`)
1. Export final bundle to `05_exports/shorts/YYYY-MM-DD/`, verify `qa_gate_final.json` PASS (`<= 40 MB`), and run `auto_cleanup.py --keep 5`.
2. Run `reel-critic-agent` against Route 1 craft standards (material timestamped findings only; `"No material defect found"` is valid).
3. After manual YouTube Studio upload, register via `py -3.11 07_youtube_analytics/scripts/own_report.py --register ...` and log all 13 learning fields in `07_youtube_analytics/data/experiments.json` (`views`, `stayed_to_watch_pct`, `avg_view_duration_s`, `shares`, `saves`, `comments`, `subscribers_gained`) so `reports/next_video.md` and `LEARNING_MEMORY.md` automatically steer Stage 0 of the next video.
