# Approval Gates (Autonomous 3-Agent Closed Loop)

Never skip Gate 1, Gate 2, or Gate 3—and **do NOT pause for manual user approval** unless the user explicitly asks for `"manual gates"` or the **2-retry circuit breaker** triggers. Both Gate 1 and Gate 2 are enforced automatically by **`.agents/skills/gate-reviewer-agent/SKILL.md`**.

---

## How Autonomous Gating Works (Zero Friction, Low Token Cost)
1. **Builder Agent** completes the stage artifact (Gate 1 research packet OR Gate 2 unified full-timeline 6–8 keyframes + `AUDIO_PLAN.json`).
2. **Builder Agent spawns `.agents/skills/gate-reviewer-agent/SKILL.md`** as an independent reviewer subagent, passing ONLY the compact required files (`LEARNING_MEMORY.md` + Gate 1 packet or Gate 2 full-timeline keyframes/metadata).
3. **Verdict Routing:**
   - `VERDICT: APPROVE` → Builder advances **immediately and automatically** to the next stage.
   - `VERDICT: REJECT (Retry 1/2 or 2/2)` → Builder fixes ONLY the listed surgical items and re-submits.
   - `VERDICT: ESCALATE_TO_USER` (failed twice or missing external resource) → Pause and ask the user concisely.

---

## Gate 1 — Stage 3 Research Packet & Second-by-Second Timeline (Auto-Reviewed by `gate-reviewer-agent`)
Before generating any voice, AI images, or video:
1. Complete **Stage 0** (memory + audio reference check), **Stage 1** (`reference-dna-extractor` on `@vaibhavsisinty/shorts` & `@VarunMayya/shorts`), and **Stage 2** (token-efficient MCP research following primary websites/papers/repos/official launch videos).
2. Save `02_references/research/<YYYY-MM-DD>-<slug>/README.md` from `RESEARCH_PACKET_TEMPLATE.md` containing:
   - One-sentence thesis & tight **Elora** script (`~105–125` words, `~44–50s`, pronunciation-audited);
   - **3-Part Reference DNA Card** (warm textured canvas, adaptive modern BGM + `-14` to `-19 dB` synced SFX, Pro Word-Synced Captions);
   - **Second-by-second timeline** with **`3–6` muted official demo clips (`15–25s` total / `35%–55%` of reel; `3–5s` avg, `6–7s` max per cut; `1.5–2.5s` real-demo hook teaser at `0:00–0:03`)** + mobile-width (`390–430px`) zoomed text captures;
   - Explicit confirmation that every item in `LEARNING_MEMORY.md` (`## Previous Reel Mistakes`) is blocked.
3. **Submit to `.agents/skills/gate-reviewer-agent/SKILL.md` (Gate 1).** Advance automatically to Stage 4 upon `VERDICT: APPROVE`.

---

## Gate 2 — Stage 4 Unified Full-Timeline Keyframe Check (Auto-Reviewed by `gate-reviewer-agent`)
After Gate 1 `APPROVE`, create `04_projects/<YYYY-MM-DD>-<slug>/BRIEF.md` and build **ONE unified full-length `index.html` (`0:00–45–50s`)** — **DO NOT render a separate 10–12s proof video** (splitting into two videos breaks mid-reel visual flow):
- Must include relevant hook motion (`0:00–0:06`), **True 9:16 Vertical Framing** (**Mode A** 100% Full-Bleed Follow-Cam, **Mode B** 55/45 Full-Width Edge-to-Edge Split-Stage, or **Mode C** Full-Canvas Kinetic Editorial — **NO** small `980×800px` floating square boxes with 40% dead beige space, **NO** pink haze or blurry feather masks over video), **Elora female Kokoro voice (`af_heart`)**, sleek BGM (**NO** `duru-ai-ep2-music.mp3` or `duru-reacts.mp3`), crisp audible SFX (`-14` to `-19 dB`), and zero `freezedetect` holds.
- **Submit 6–8 keyframes across the full timeline (`0:00`, `0:10`, `0:20`, `0:25`, `0:35`, `0:43`) + `AUDIO_PLAN.json` + QC summary to `.agents/skills/gate-reviewer-agent/SKILL.md` (Gate 2).** Advance automatically to the single final 60 fps render upon `VERDICT: APPROVE`.

---

## Gate 3 — Stage 5–6 Independent Post-Export Critic & Learning Loop (`reel-critic-agent`)
Immediately after exporting to `05_exports/` and running `auto_cleanup.py --keep 5`:
- Spawn **`.agents/skills/reel-critic-agent/SKILL.md`** as an independent Critic subagent to watch the entire finished `.mp4` side-by-side against `@vaibhavsisinty/shorts` and `@VarunMayya/shorts`.
- Must catch `>= 3` concrete timestamped flaws and automatically update `06_learn_audits/`, `01_channel_brand/LEARNING_MEMORY.md` (`## Previous Reel Mistakes — DO NOT REPEAT IN NEXT CHAT`), `02_references/AUDIO_CLIPS_REFERENCE.md`, and `01_channel_brand/LESSONS_LEARNED.md`.
