---
name: learn
description: "Self-improving post-mortem and continuous-learning skill for Google Antigravity's AI Video Studio. Automatically audits every finished Short or Long-Form Video for visual, audio, pacing, caption, technical, and export mistakes—plus viewer retention feedback—logs concrete 'Never Repeat' rules in 01_channel_brand/LESSONS_LEARNED.md, and patches style playbooks or skills so every video gets measurably better than the last."
---

# Continuous Self-Improvement & Post-Mortem Director (`learn`)

> **Current-system override (2026-12-18):** Read `01_channel_brand/LEARNING_MEMORY.md` and `00_PRODUCTION_SYSTEM/QUALITY_GATE.md` before this legacy audit. The old assumptions that every reel needs BGM/SFX, a silence dip, or visual resets every 1.5–2.5 seconds are retired. Optimise for evidence, comprehension, original editorial direction and meaningful audio dynamics.

Your job is to make the studio **visibly smarter after every single video**. Never treat a finished render as the end of the pipeline—audit what went wrong, capture what worked, and permanently patch the system so no mistake is ever repeated twice.

---

## 1. When This Skill Runs

1. **Pre-Flight Check (Stage 0 — BEFORE starting any new video):**
   - Always read `01_channel_brand/LEARNING_MEMORY.md`—especially the **`## Previous Reel Mistakes — DO NOT REPEAT IN NEXT CHAT`** block—plus `02_references/AUDIO_CLIPS_REFERENCE.md` before research, planning, or render work.
   - Actively block every logged mistake from the previous reel before scripting or designing.
2. **Independent Post-Render Critic Audit (Stage 5 — AUTOMATICALLY after export to `05_exports/`):**
   - **Spawn `.agents/skills/reel-critic-agent/SKILL.md` as an independent Critic subagent** (never let the builder agent rubber-stamp its own video with "6/6 PASS").
   - The Critic Agent watches the **entire finished `.mp4`** side-by-side against 1–2 Shorts from `https://www.youtube.com/@vaibhavsisinty/shorts` and `https://www.youtube.com/@VarunMayya/shorts` across **all 7 dimensions**: edits/pacing, adaptive BGM + modern tactile micro-SFX, warm textured floating canvas & blending, fonts & Pro word-synced captions, mobile-readable screenshots + official 2–5s demo clips, Elora female voice (`af_heart`), and viewer scroll-stop factor.
   - Writes the full audit to `06_learn_audits/<YYYY-MM-DD>-<slug>-audit.md` and updates **`## Previous Reel Mistakes — DO NOT REPEAT IN NEXT CHAT`** in `01_channel_brand/LEARNING_MEMORY.md` plus Section 5 of `02_references/AUDIO_CLIPS_REFERENCE.md`.
3. **Post-Review / Post-Publish Update (Stage 6 — WHEN the user gives feedback or analytics):**
   - Whenever the user points out a flaw after watching or shares real platform metrics (YouTube Shorts / IG Reels / FB retention drop-off second, CTR, views), update `06_learn_audits/`, `LESSONS_LEARNED.md`, `AUDIO_CLIPS_REFERENCE.md`, and `LEARNING_MEMORY.md` immediately.

---

## 2. The 6-Point Post-Video Mistake Audit

Inspect the actual exported MP4, `TIMINGS.json`, `AUDIO_PLAN.json`, and `SHORT_INFO.md`/`VIDEO_INFO.md`, and score every category honestly (**PASS** or **MISTAKE FOUND**):

1. **Visuals, Motion & Encoding:**
   - Any black frames (`blackdetect`) or unintended frozen shots (`freezedetect`)?
   - Pixel format strictly `yuv420p` TV range (NOT `yuvj420p`, which shifts dark backgrounds on IG/FB)?
   - Does the visual pace preserve comprehension and attention without a mechanical cut/reset quota?
   - Does real relevant evidence lead the video, with any AI plate clearly illustrative rather than pretending to be factual proof?
   - Any text, HUD badge, or graphic touching platform UI danger zones (`top < 18%`, `bottom < 24%`, `sides < 8%` on 9:16)?
2. **Audio, Music & SFX (`music` skill when used):**
   - Is narration clear and natural on phone speakers, with source audio retained where it adds credibility?
   - If music/SFX are used, do they support a deliberate audio arc rather than decorate every cut?
   - Are intentional silence/quiet moments clean, with no audio clicks or SFX tails?
   - Loudness verified at `-14.0 LUFS ± 1.0` and True Peak `<= -1.0 dBTP`?
3. **Script, Hook & Captions:**
   - Did the first `1.5 seconds` deliver an instant curiosity/pattern-interrupt hook?
   - Read every caption line aloud against the voiceover: any typos, awkward compressed phrasing, or out-of-sync timestamps?
   - Are all facts verified with dates and real sources?
   - Did the final edit stay faithful to the approved research packet, or were unsupported claims/assets introduced?
4. **Speed, Stability & Storage (<10 GB):**
   - Did any step hang, stall, retry repeatedly, or waste disk space (e.g., leftover temp PNGs, uncleaned 60s clips, 404 packages)?
   - Total render time and workspace disk size still well under `10 GB`?
5. **Export Bundle Hygiene (`05_exports/`):**
   - Exported strictly to `05_exports/shorts/YYYY-MM-DD/` or `05_exports/videos/YYYY-MM-DD/`?
   - Contains all 3 required files: `<slug>.mp4`, `thumbnail.png`, and complete `SHORT_INFO.md` / `VIDEO_INFO.md` (with sources & resources)?
6. **Audience Performance & Top-5 AI Creator Benchmark (When Available):**
   - Where did viewers swipe away or drop off (exact second)?
   - Did the thumbnail/hook earn strong CTR and re-watches?
   - **Compare against Top 5 AI-era YouTube creators** (e.g., Cleo Abram, Varun Mayya, Manav Golecha, Fireship, MKBHD / ColdFusion) on: **Voice & Persona (Elora female clarity)**, **Visual Variety (no repeated single-wallpaper template)**, **Real Media vs. AI Ratio**, **Editing/Motion Fluidity**, and **Music/Audio Arc**.
   - Classify upcoming fixes into a **3-Tier Deviation Plan**:
     - **Maximum Change (High-Impact Overhaul):** Structural gaps that make the video feel "AI-templated" instead of creator-made.
     - **Average Change (Mid-Level Polish):** Pacing, typography, background contrast, and audio arc improvements.
     - **Minimum Change (Micro-Tweaks):** Small polish items (caption timing, safe-zone margins, transition timing).

---

## 3. How to Upgrade the Studio (Actionable Self-Evolution)

Never write vague advice like *"make better videos"* or *"improve pacing."* Every lesson must be **specific, measurable, and permanently wired into the codebase**:

1. **Log the Post-Mortem in `01_channel_brand/LESSONS_LEARNED.md`:**
   Append a concise entry under `## Video Post-Mortems` with:
   - **Video:** `YYYY-MM-DD` + title + format (`short` / `video`)
   - **What Worked (Keep):** 1–3 concrete wins
   - **Mistakes Found:** exact issue + timestamp/file + why it happened
   - **Permanent Fix Applied:** exact rule or file changed so it cannot recur
2. **Promote only repeatable, validated mistakes to `LEARNING_MEMORY.md`:**
   Add one concise observable rule only when it represents a real root cause. Do not turn a single personal preference or one-off result into a permanent constraint.
3. **Patch the Root-Cause Skill or Playbook Directly, only when justified:**
   - Visual/pacing mistake → update `03_style_bibles/<genre>.md`
   - BGM/SFX/loudness mistake → update `.agents/skills/music/SKILL.md` or `scripts/mix_audio.py`
   - Encoding/pipeline/export mistake → update `.agents/skills/video-studio-director/SKILL.md`
   - Research/evidence mistake → update `.agents/skills/research/SKILL.md` or `02_references/research/RESEARCH_PACKET_TEMPLATE.md`
   - Keep `LEARNING_MEMORY.md` compact (consolidate/merge duplicate rules every 10 videos) and retain detailed history in `LESSONS_LEARNED.md`.
4. **Report Back Clearly:**
   Give the user a short 3-bullet **"What I Learned From This Video"** summary:
   - What worked well
   - What mistakes were caught
   - Exact rule/file upgraded for the next video
