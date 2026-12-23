# 00 — Professional Video Production System v2.1 (Operating Rules)

This folder is the binding rulebook for the **v2.1 Closed-Loop Self-Improving System** (`00 → 07 → 00`) defined in root `README.md`.

| Folder | Loop Stage | Role in Closed Loop |
| :--- | :--- | :--- |
| `00_PRODUCTION_SYSTEM/` | **Stage 0 & All Gates** | `MASTER_PRODUCTION_STANDARD.md` (v2.1), `EVIDENCE_QC_AND_BUDGET.md`, `REBUILD_PRIORITY_MATRIX.md`, `APPROVAL_GATES.md`, `QUALITY_GATE.md`, `SKILL_ROUTING.md`, `qa_gate.py` |
| `01_channel_brand/` | **Stage 0 & Stage 6** | Elora persona (`CHANNEL_BLUEPRINT.md`), `FACELESS_RULES.md` (R1–R12), active mistake memory (`LEARNING_MEMORY.md`), post-mortems (`LESSONS_LEARNED.md`), `CONTENT_SCHEDULE.md` |
| `02_references/` | **Stage 1–3 (Isolated)** | `ROUTE_1_VISUAL_QUALITY.md` (Visual craft only), `ROUTE_2_AI_CONTENT_NEWS.md` (AI news demand only), `links.txt`, `AUDIO_CLIPS_REFERENCE.md`, `research/` packets, Kokoro TTS & local audio library |
| `04_projects/` | **Stage 4** | Shared `_lib/motion.js` (v2.0) & `_lib/captions.js` (v2.0), `_template/`, active builds (auto-pruned to `<= 5`; `assets/ <= 120 MB`) |
| `05_exports/` | **Stage 4b Output** | Final publish-ready bundles (`shorts/YYYY-MM-DD/` and `videos/YYYY-MM-DD/`, rolling 5 max) |
| `06_learn_audits/` | **Stage 5** | Independent Critic audits (`reel-critic-agent`) comparing measured metrics & Route 1 craft |
| `07_youtube_analytics/` | **Stage 6 → Stage 0** | `data/videos.json` (20-video anti-sameness audit), `data/experiments.json` (v2.0 post-publish learning log), `reports/next_video.md` (feeds directly into Stage 0 of the next video) |

## The 3-Agent v2.1 Closed Loop
1. **Lead Builder (`video-studio-director` + `research`):** Runs Stage 0 analytics + 20-video audit → isolated Route 1 & Route 2 research → builds Pre-Storyboard Merge Gate, 3-proof storyboard (`40–44s`), Claim & Rights Ledger → pauses for Gate 1 / User `APPROVE` → builds unified `index.html` + Draft Evidence Package → renders single final 60fps BT.709 export → runs `auto_cleanup.py --keep 5`.
2. **Independent Gatekeeper (`gate-reviewer-agent`):** Fail-closed at **Gate 1** (Merge Gate, 3-proof cap, Frame 1 single-idea rule, Claim/Rights/AI Disclosure ledger, 20-video anti-sameness, rotating grammar G1/G2/G3) and **Gate 2** (**Evidence-Only, Zero Self-PASS** — requires 5-point safe-zone contact sheet, `390px` phone caption preview, isolated voice/music LUFS, silencedetect, sync drift, and render/storage budget).
3. **Critic & Analytics Learner (`reel-critic-agent` + `learn` + `youtube-analytics-agent`):** Audits the final export, registers post-publish metrics into `07_youtube_analytics/data/experiments.json`, and updates `LEARNING_MEMORY.md` + `next_video.md` so the next video starts smarter automatically.
