---
name: learn
description: "v2.1 Closed-Loop Self-Improvement & Post-Publish Analytics Learner. Connects Stage 5 critic audits and Stage 6 YouTube Analytics (experiments.json v2.0) directly back into Stage 0 of the next video so every future reel improves automatically."
---

# Closed-Loop Self-Improvement & Post-Publish Learner v2.1 (`learn`)

## When This Skill Runs (Closing the `00 → 07 → 00` Loop)
1. **Stage 0 (Pre-Flight for Every New Video):**
   - Read `01_channel_brand/LEARNING_MEMORY.md` (`## Active Regression Checks`) and `07_youtube_analytics/reports/next_video.md` + `data/experiments.json` before starting research.
   - Confirm the next rotating Visual Grammar (`G1 / G2 / G3`) and the single major experiment variable to test.
2. **Stage 5 (Post-Export Critic Audit):**
   - Trigger `.agents/skills/reel-critic-agent/SKILL.md` on the exact final MP4 + `qa_gate_final.json` + Gate 2 evidence artifacts.
   - Log post-mortem wins, root causes, and permanent fixes into `01_channel_brand/LESSONS_LEARNED.md`; promote repeatable defects into `01_channel_brand/LEARNING_MEMORY.md` (`<= 10` principles).
3. **Stage 6 (Post-Publish Analytics Learning Loop):**
   - After manual YouTube Studio upload, register via `py -3.11 07_youtube_analytics/scripts/own_report.py --register ...`.
   - At `72h / 7d / 28d` checkpoints (`py -3.11` sync & `decide.py`), populate **all 13 required fields** in `07_youtube_analytics/data/experiments.json`:
     - **Inputs tested:** `hook_type`, `first_frame_type`, `visual_grammar`, `music_track`, `cta_type`, `one_variable_changed`
     - **Outcomes measured:** `views`, `stayed_to_watch_pct`, `avg_view_duration_s`, `shares`, `saves`, `comments`, `subscribers_gained`
   - Only declare a winner when `engagedViews >= 100` (never overfit `< 100` `LOW_SAMPLE` uploads).
   - Patch the root-cause playbook or skill directly (`ROUTE_1_VISUAL_QUALITY.md`, `ROUTE_2_AI_CONTENT_NEWS.md`, `MASTER_PRODUCTION_STANDARD.md`, `_lib/motion.js`, `_lib/captions.js`, or `video-studio-director/SKILL.md`) so the next video inherits the upgrade automatically.
