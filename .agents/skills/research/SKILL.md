---
name: research
description: "v2.1 Dual-Route Research & Merge-Gate Intake Director. Keeps Route 1 (Visual Quality) and Route 2 (AI News Demand) strictly isolated during research, audits the last 20 videos for anti-sameness, builds the Merge Gate + 3-Proof Storyboard + Claim/Rights/AI-Disclosure Ledger, and stops at Gate 1 for approval before any build."
---

# Dual-Route Research & Merge-Gate Director v2.1 (`research`)

## Authority & Pre-Flight Reads
Read before acting:
1. `00_PRODUCTION_SYSTEM/MASTER_PRODUCTION_STANDARD.md` (v2.1)
2. `01_channel_brand/FACELESS_RULES.md` (R1–R12) & `01_channel_brand/LEARNING_MEMORY.md`
3. `02_references/ROUTE_1_VISUAL_QUALITY.md` & `02_references/ROUTE_2_AI_CONTENT_NEWS.md`
4. `07_youtube_analytics/reports/next_video.md`, `07_youtube_analytics/data/videos.json`, `07_youtube_analytics/data/experiments.json`, and `01_channel_brand/CONTENT_SCHEDULE.md`

## Step 1 — Isolated Route 2 Research (AI News Demand & Primary Proof ONLY)
- Verify topic demand and freshness using 3–5 primary authoritative sources (official lab posts, papers, GitHub repos, press kits). **Never** embed third-party commentary YouTuber faces, voices, or clips.
- Respect the Shorts vs. Long-Form business rule: Shorts = discovery (`~$0.02–$0.20` est. Shorts RPM); never forecast Shorts income with long-form RPM.
- Build the **Claim Ledger** for every number/fact: `Claim ID | Claim | Primary Source URL | Source Date | Exact Wording Allowed | Proof Asset | Confidence`. **No verified primary source = delete the claim.**

## Step 2 — Isolated Route 1 Selection (Rotating Visual Grammar ONLY)
- Inspect the last 20 planned/published videos (`data/videos.json` + `CONTENT_SCHEDULE.md`) and select the next **rotated Visual Grammar**:
  - `G1`: Light Studio Card Stage (`#F5F5F7` dot grid + floating shadowed UI cards)
  - `G2`: Full-Screen Proof UI Stage (edge-to-edge live/recreated app viewport)
  - `G3`: Dark Terminal & Diagram Stage (`#0D1117` + `drawConnector` SVG diagrams)
- **Hard Rule:** Never reuse the previous video's Visual Grammar, hook opening formula, transition set (never `cameraPan left` every beat), music track, or CTA.

## Step 3 — Pre-Storyboard Merge Gate & 3-Proof Storyboard (`02_references/research/<YYYY-MM-DD>-<slug>/README.md`)
Merge Route 2 + Route 1 at one explicit table and write the packet:
1. **Merge Gate Table:** Route 2 topic demand + Route 1 rotating grammar + 20-video anti-sameness audit + `FACELESS_RULES.md` R1–R12 + `experiments.json` (`one_major_variable_per_video`).
2. **Storyboard Table (`40–44s`, MAX 3 Proofs Total):** `Time | Voice Line | Visual Proof | Camera/Motion | Kinetic Typography | Music & SFX | Transition`.
   - Enforce **Frame 1 One-Graphic-Idea Rule** (focal visual + Hook text ONLY; zero duplicated top tags or card headers).
   - Enforce explicit `0.25s` voice pause before Reveal and `0.30s` hard music dropout before Catch.
3. **Rights & AI Disclosure Ledger:** Music, SFX, font, brand logo, and screenshot rights + YouTube AI-content disclosure decision. Recreated editorial UI cards must carry subtle source attribution and never imitate an official alert/notice.
4. **Evidence QC Plan:** List all Gate 2 evidence checks as `PENDING_EVIDENCE` (never self-PASS).

## Step 4 — Submit to Gate 1 & STOP for `APPROVE`
Run `.agents/skills/gate-reviewer-agent/SKILL.md` (Gate 1). **Do not create `segments.json`, `AUDIO_PLAN.json`, or `index.html`, and do not render any video until Gate 1 passes AND the user replies `APPROVE`.**
