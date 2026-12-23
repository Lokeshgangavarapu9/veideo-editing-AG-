# Approval Gates (3-Agent Closed Loop — Fail-Closed)

Never skip Gate 1, Gate 2, or Gate 3. Gate 1 and Gate 2 are enforced by **`.agents/skills/gate-reviewer-agent/SKILL.md`**. Autonomous `APPROVE` unblocks the next production stage, while **final creative release always belongs to the user** (and typing `"manual gates"` pauses for user sign-off at Gate 1 and/or Gate 2).

---

## How Gating Works (Compact, Fail-Closed)
1. **Builder Agent** completes the stage artifact and spawns `.agents/skills/gate-reviewer-agent/SKILL.md` with ONLY the required compact inputs.
2. **Verdict Routing:**
   - `VERDICT: APPROVE` → Advance to the next stage automatically (unless `"manual gates"` was requested).
   - `VERDICT: REJECT (Retry 1/2 or 2/2)` → Fix ONLY the listed surgical items and re-submit.
   - `VERDICT: ESCALATE_TO_USER` (still failing on Retry 2/2, missing asset, or rights/creative blocker) → Pause and present a crisp 2-line escalation to the user.

---

## Gate 1 — Stage 3 Research Packet & Story Beat Contracts
Before generating voice, images, or video, submit `01_channel_brand/LEARNING_MEMORY.md` + `02_references/research/<YYYY-MM-DD>-<slug>/README.md` to `gate-reviewer-agent`:
- Validates: (1) active `LEARNING_MEMORY.md` (`## Active Regression Checks`) defects prevented, (2) **3-Variant Hook Lab** (`A/B/C`, picking 1 winner with strongest real visual in `0–3s`) + one clear primary editorial mode, (3) Beat Contracts proving every visual serves the spoken line (`_lib/motion.js` primitive named, graphical intros / brand logo popups planned, `typography_or_data` & `sfx: null` allowed), (4) primary-source claim verification + explicit `rights_status` per asset (zero third-party commentary YouTubers, selective `0–3` AI cap), and (5) per-line Elora voice `speed`/`emphasis` & pronunciation notes.
- **Does NOT reject** for arbitrary clip counts, missing Mode A/B/C rotation, or omitted SFX on quiet beats.

---

## Gate 2 — Stage 4 Whole-Video `--draft` Proxy & Numeric QA Gate (FAIL-CLOSED)
After building the unified `index.html` (`_lib/motion.js`, `_lib/captions.js`) and voiceover/audio mix, **never approve from 6–8 cherry-picked keyframes alone**:
1. Render a fast **whole-video low-res proxy MP4** via `04_projects/_template/render_video.py --draft` (`540×960` at `30 fps` with full audio mix), run **`python 00_PRODUCTION_SYSTEM/qa_gate.py draft_proxy.mp4 --draft`** (`qa_gate.json` must return `PASS`), and generate a **dense contact sheet** sampling **every `1–2s` AND every scene boundary** (plus `>= 540px` highlight close-ups and the final `1.5s` of every embedded video clip).
2. Submit `LEARNING_MEMORY.md`, `BRIEF.md` + `AUDIO_PLAN.json`, the **whole-video `--draft` proxy / dense contact sheet**, and **`qa_gate.json`** to `gate-reviewer-agent` (verifying zero blank cream text-card walls, colorful brand logo popups where named, active `72–96px` captions through CTA, and loud forward Elora VO).
3. **Fail-Closed Rule:** If `qa_gate.py --draft` was not run or returned `FAIL`, or if only 6–8 sparse frames are supplied without full-timeline proxy/boundary coverage, `gate-reviewer-agent` MUST return `VERDICT: REJECT`.
4. Upon `VERDICT: APPROVE`, render the single lossless 60 fps final MP4, run **`python 00_PRODUCTION_SYSTEM/qa_gate.py <export.mp4>`** (`qa_gate.json` PASS), and watch the exact final MP4 before handing off to Gate 3.

---

## Gate 3 — Stage 5–6 Evidence-Based Post-Export Critic & Learning Loop (`reel-critic-agent` + `learn`)
After exporting to `05_exports/` and running `auto_cleanup.py --keep 5`:
- Spawn `.agents/skills/reel-critic-agent/SKILL.md` (with `qa_gate.json` + `02_references/benchmark_metrics.json`) to inspect the **entire finished `.mp4`** against `BRIEF.md` and craft benchmarks (`@vaibhavsisinty/shorts`, `@VarunMayya/shorts`, `@manavgolecha/shorts`).
- **No Forced Defect Quota:** Report **material, timestamped issues only** by severity (`CRITICAL / MAJOR / MINOR`; `"No material defect found"` is valid), outputting **Measured Delta** + **Single Biggest Weakness + One Concrete Change**. Every finding must state **root cause, evidence, minimal fix, and regression test**. Promote lessons to `LEARNING_MEMORY.md` (`## Active Regression Checks`, keeping the file `<= 10` principles / 1 page) ONLY when causal and repeatable, and log post-publish user/YouTube analytics (`youtube_channel.py`) via `.agents/skills/learn/SKILL.md`.
