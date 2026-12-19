# 00 — Professional Video Production System (Operating Rules)

This folder is the binding rulebook for the **6-Stage Self-Improving Loop** defined in root `README.md`. Every folder in this workspace (`00` → `06`) maps directly to a stage of the loop:

| Folder | Loop Stage | Role |
|---|---|---|
| `00_PRODUCTION_SYSTEM/` | **Stage 0 & All Gates** | Binding standards, approval gates, skill routing, QA checklist, brief template |
| `01_channel_brand/` | **Stage 0 & Stage 6** | Elora persona (`CHANNEL_BLUEPRINT.md`), active mistake memory (`LEARNING_MEMORY.md`), post-mortem ledger (`LESSONS_LEARNED.md`), queue (`CONTENT_SCHEDULE.md`) |
| `02_references/` | **Stage 1 & Stage 2–3** | Reference channels (`links.txt`, `reference_notes/`), audio DNA guide (`AUDIO_CLIPS_REFERENCE.md`), real-time research packets (`research/`), Kokoro female TTS & royalty-free audio library |
| `03_style_bibles/` | **Stage 3 & Stage 4** | Visual systems (`creator-ai-hybrid.md` — Host-Locked Golden Master 3-Mode Vertical Framing on `#F6F1EA`, zero pink haze over video) |
| `04_projects/` | **Stage 4** | Active builds (`_template/BRIEF.md`, unified full-timeline `index.html`, single final 60 fps render; auto-pruned to latest 5) |
| `05_exports/` | **Stage 4 Output** | Final publish-ready bundles (`shorts/YYYY-MM-DD/` and `videos/YYYY-MM-DD/`) |
| `06_learn_audits/` | **Stage 5 & Stage 6** | Side-by-side audits against `@vaibhavsisinty/shorts` & `@VarunMayya/shorts` → feeds rules back into `01_channel_brand/LEARNING_MEMORY.md` & `02_references/AUDIO_CLIPS_REFERENCE.md` |

## The 3-Agent Autonomous Closed Loop (Zero Manual Bottlenecks)

| Agent / Skill | Path | Role in the Loop |
|---|---|---|
| **1. Lead Builder Agent** (`video-studio-director` + `research` + `hyperframes`) | `.agents/skills/video-studio-director/SKILL.md` | Runs Stage 0–2 token-efficient MCP research, drafts Stage 3 packet, builds ONE unified full-length Stage 4 `index.html` + 6–8 Gate 2 keyframes, renders final 60 fps export, runs `auto_cleanup.py --keep 5` |
| **2. Autonomous Gate 1 & 2 Reviewer** (`gate-reviewer-agent`) | `.agents/skills/gate-reviewer-agent/SKILL.md` | Independent Executive Producer invoked at **Gate 1** (Research + Timeline) & **Gate 2** (Unified Full-Timeline Keyframe Check) (`APPROVE` → auto-advance; `REJECT` → surgical fix, max 2 retries; `ESCALATE_TO_USER` only if still blocked) |
| **3. Independent Critic & Learner** (`reel-critic-agent` + `learn`) | `.agents/skills/reel-critic-agent/SKILL.md` | Watches the finished `.mp4` side-by-side vs. `@vaibhavsisinty/shorts` & `@VarunMayya/shorts`, catches `>= 3` timestamped flaws, and writes `## Previous Reel Mistakes — DO NOT REPEAT IN NEXT CHAT` into `LEARNING_MEMORY.md` |

## Definition of Success
A great Elora Short follows the **Host-Locked Golden Master 3-Mode Vertical Framing** (`#F6F1EA` warm neutral paper, zero pink haze over video, zero floating square boxes), narrated by **Elora (`af_heart`)** with **Pro word-synced captions**, **sleek modern BGM + crisp audible `-14` to `-19 dB` synced SFX**, mobile-readable dark-ink screenshots (`multiply` highlights), **`3–6` muted official primary-source demo clips (`15–25s` total / `35%–55%` of reel, zero third-party commentary YouTuber clips)**, and **`0–3` photorealistic AI fallbacks only where genuinely needed**, continuously upgraded via Stage 5–6 Critic audits into `LEARNING_MEMORY.md`.

## Scope & Storage
This is a lightweight documentation and workflow layer. The **<10 GB** workspace limit (`~1.2 GB` current) remains mandatory via `auto_cleanup.py --keep 5` and deleting raw temp clips after render.
