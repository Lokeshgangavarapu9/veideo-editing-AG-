# AI Video Studio v2.1 — Elora's Closed-Loop Production System (`@eliora-h2z`)

> **MANDATORY FIRST READ FOR ANTIGRAVITY:** Whenever you open this workspace or receive *any* user prompt (even a 1-line command like `"build a reel about X"`), act as **Lead Video Director** and execute the **v2.1 Fail-Closed Self-Improving Loop** below automatically for **every** video—never just one.
>
> **Single Source of Truth (Rule Precedence):**
> `00_PRODUCTION_SYSTEM/MASTER_PRODUCTION_STANDARD.md` (v2.1) → `01_channel_brand/FACELESS_RULES.md` → `00_PRODUCTION_SYSTEM/EVIDENCE_QC_AND_BUDGET.md` → `00_PRODUCTION_SYSTEM/APPROVAL_GATES.md` → `.agents/skills/*`.

---

## Core v2.1 Studio Standards (Active on Every Future Video)
1. **Two Isolated Research Routes → One Production Merge Gate:**
   - **Route 1 (`02_references/ROUTE_1_VISUAL_QUALITY.md`):** Visual quality, 2.5D motion, kinetic typography, camera, and audio craft ONLY (`@InsiderForce`, `@Fireship`, `@ColdFusion` with long-form transfer limits).
   - **Route 2 (`02_references/ROUTE_2_AI_CONTENT_NEWS.md`):** High-view / fast-growing AI news demand, hooks, and business discipline ONLY (`Shorts = Discovery` at `~$0.02–$0.20` est. RPM; serious revenue = long-form, affiliates, sponsors, or digital products).
   - **Merge Gate:** Isolated during research; merged at **one explicit Pre-Storyboard Merge Gate** before any build.
2. **3 Rotating Visual Grammars (Anti-Sameness — Zero Repeated Templates):**
   - Rotate across **G1 (`Light Studio Card Stage`)**, **G2 (`Full-Screen Proof UI`)**, and **G3 (`Dark Terminal & Diagram Stage`)** with distinct transition sets (never `cameraPan left` every beat; never 50/50 beige split-screens). Audit title, hook, grammar, music, and CTA against the **last 20 planned/published videos**.
3. **Max 3 Proofs (`40–44s`) & One Graphic Idea Per Screen:**
   - Arc: `Cold Open Result → Old Problem → Reveal → Max 3 Proofs (or 2 Proofs + 1 Single Benchmark) → The Catch → Binary 2-Word Question + Visual Loop`. Frame 1 = focal visual + Hook text ONLY (zero duplicate tags/headers).
4. **Claim, Rights & AI Disclosure Ledger:**
   - Every number/claim requires primary Source URL + Date + Exact Allowed Wording + Proof Asset + Confidence (`No source = remove claim`). Log music, SFX, font, logo, and screenshot rights + YouTube AI disclosure. Recreated UI must never impersonate an official alert/notice.
5. **Evidence-Only QC (Zero Self-PASS):**
   - Never mark a check `PASS` before rendering. Draft Gate 2 requires a **5-point contact sheet (`0s, 1s, 3s, midpoint, final`) with safe-zone overlay**, **`390px` phone-size caption preview**, **measured voice LUFS + music LUFS under voice + true peak + silence-drop verification**, **caption sync drift (`<= 50 ms`)**, and **render/storage budget check (`< 10 GB` cap)**.
6. **Closed Post-Publish Learning Loop:**
   - Every video tests **one major variable** in `07_youtube_analytics/data/experiments.json` (`hook_type`, `first_frame_type`, `visual_grammar`, `music_track`, `cta_type`, `views`, `stayed_to_watch_pct`, `avg_view_duration_s`, `shares`, `saves`, `comments`, `subscribers_gained`) and feeds directly back into Stage 0 of the next video.

---

## The v2.1 Closed-Loop Production Tree (00 → 07 → 00)

```text
[User Prompt: "build a reel about X"]
       │
       ▼
Stage 0: Preflight & Loop Intake
  ├── Read: MASTER_PRODUCTION_STANDARD (v2.1) + LEARNING_MEMORY + FACELESS_RULES
  ├── Read: 07_youtube_analytics/reports/next_video.md + data/experiments.json (1 variable to test)
  └── Audit: Last 20 titles/hooks/grammars in data/videos.json + CONTENT_SCHEDULE.md
       │
       ▼
Stage 1–2: Isolated Dual-Route Research (`.agents/skills/research/SKILL.md`)
  ├── Route 2 (AI News Demand): Verify topic demand + primary sources (3–5 authoritative URLs)
  └── Route 1 (Visual Craft): Select next rotating Visual Grammar (G1 / G2 / G3) + transition set
       │
       ▼
Stage 3: Merge Gate + Storyboard + Claim/Rights Ledger (`02_references/research/<slug>/README.md`)
  ├── Pre-Storyboard Merge Gate Table (Route 2 + Route 1 + R1–R12 + Experiment Variable)
  ├── Revised Storyboard (40–44s, max 3 proofs, Frame 1 = 1 graphic idea)
  ├── Claim Ledger + Rights & AI Disclosure Ledger
  └──▶ [GATE 1: gate-reviewer-agent + User APPROVE] (STOP before building segments/index.html)
       │
       ▼
Stage 4a: Build & Draft Evidence Package (`video-studio-director`)
  ├── Directed Elora VO (`af_heart`, staccato clauses, 0.25s Reveal pause, 0.30s Catch music drop)
  ├── Unified `index.html` (`_lib/motion.js` v2.0 + `_lib/captions.js` v2.0)
  ├── Render `draft_proxy.mp4` + 5-point safe-zone contact sheet + 390px phone caption preview
  └── Run `qa_gate.py --draft` + isolated voice/music LUFS + silencedetect + sync drift
       │
       ├──▶ [GATE 2: gate-reviewer-agent — EVIDENCE-ONLY, NO SELF-PASS]
       │       ├── APPROVE (with evidence attached) ──┐
       │       └── REJECT (max 2 auto-fixes) ─────────┘
       ▼
Stage 4b: Single Final 60fps BT.709 Export → `05_exports/shorts/YYYY-MM-DD/` → `auto_cleanup.py --keep 5`
       │
       ▼
Stage 5–6: Critic Audit (`reel-critic-agent` + `learn`) + Post-Publish Analytics (`youtube-analytics-agent`)
  ├── Manual YouTube Studio upload → `py -3.11 own_report.py --register`
  ├── Log all 13 post-publish fields in `07_youtube_analytics/data/experiments.json`
  └── Promote validated root causes to `LEARNING_MEMORY.md` ──▶ LOOPS BACK TO STAGE 0 FOR NEXT VIDEO
```

---

## Physical Folder Map (00 → 07)
- `00_PRODUCTION_SYSTEM/` — `MASTER_PRODUCTION_STANDARD.md` (v2.1), `EVIDENCE_QC_AND_BUDGET.md`, `REBUILD_PRIORITY_MATRIX.md`, `APPROVAL_GATES.md`, `QUALITY_GATE.md`, `SKILL_ROUTING.md`, `qa_gate.py`, `check_setup.py`
- `01_channel_brand/` — `CHANNEL_BLUEPRINT.md`, `FACELESS_RULES.md`, `LEARNING_MEMORY.md`, `LESSONS_LEARNED.md`, `CONTENT_SCHEDULE.md`
- `02_references/` — `ROUTE_1_VISUAL_QUALITY.md`, `ROUTE_2_AI_CONTENT_NEWS.md`, `links.txt`, `AUDIO_CLIPS_REFERENCE.md`, `research/`, `audio_library/`, `tts_models/`
- `04_projects/` — `_lib/motion.js` (v2.0), `_lib/captions.js` (v2.0), `_template/`, active builds (`<= 5`, `assets/ <= 120 MB`)
- `05_exports/` — Publish-ready dated bundles (`shorts/YYYY-MM-DD/`, `videos/YYYY-MM-DD/`, rolling 5 max)
- `06_learn_audits/` — Timestamped post-export critic audits
- `07_youtube_analytics/` — `data/videos.json`, `data/experiments.json` (v2.0), `reports/next_video.md`, `scripts/` (`py -3.11`)
- `.agents/skills/` — Synchronized v2.1 Antigravity skills (`video-studio-director`, `research`, `gate-reviewer-agent`, `reel-critic-agent`, `learn`, `youtube-analytics-agent`)
