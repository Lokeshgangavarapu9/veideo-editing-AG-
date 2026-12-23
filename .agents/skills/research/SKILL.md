---
name: research
description: "Research-first intake director for the AI Video Studio. Turns a short user request, topic, YouTube URL, playlist, or channel URL into a compact evidence, asset, and reel-plan packet; then submits it to gate-reviewer-agent for autonomous Gate 1 approval before video generation."
---

# Research-First Video Director (`research`)

## Purpose

Convert any user input—even one or two informal lines—into a compact, evidence-led plan for one original video. This skill researches and plans. It does **not** generate a video, download models, install tools, or begin a full render.

Read before acting:

1. `README.md`
2. `00_PRODUCTION_SYSTEM/MASTER_PRODUCTION_STANDARD.md`
3. `00_PRODUCTION_SYSTEM/SKILL_ROUTING.md`
4. `00_PRODUCTION_SYSTEM/QUALITY_GATE.md`
5. `01_channel_brand/LEARNING_MEMORY.md`

## Request interpretation

Infer these fields from the user's natural-language request. Ask only for a field that is genuinely indispensable.

| Field | Infer from | Default if absent |
|---|---|---|
| Deliverable | “reel”, “short”, “video”, URL, playlist, topic | One 45s 9:16 reel |
| Topic/angle | User's words, linked video/playlist metadata | One strongest original angle, marked as proposed |
| Reference input | YouTube/video/playlist/channel URL or named source | No reference; research topic directly |
| Audience | User's wording and channel blueprint | Curious general tech audience |
| Visual mode | Topic and source media | Professional creator editorial (varied framing, no repeated single-wallpaper template) |
| Host / Voice | Channel brand (`CHANNEL_BLUEPRINT.md`) | **Elora** — female voiceover (`af_heart` / `af_bella` via `tts_kokoro.py`) |

Never require the user to fill a rigid prompt form. Record the raw request verbatim and show all inferred assumptions in the research packet.

## Research phases

### 1. Create a compact research packet

Create `02_references/research/<YYYY-MM-DD>-<slug>/README.md` from `02_references/research/RESEARCH_PACKET_TEMPLATE.md`. Keep it short: target 600–1,200 words excluding source URLs and filenames.

### 2. Use the smallest credible source set

Use currently available connected tools in this order when relevant:

1. **YouTube MCP**: video/playlist metadata, chapters, available transcript, and a small relevant segment.
2. **Wikipedia MCP**: entity background, dates, definitions and primary-source leads.
3. **Reddit MCP**: audience questions, disagreements and terminology; never treat it as sole factual authority.
4. **Browser/source capture**: primary announcements, official product pages, interviews, articles and permitted screenshots.

For external tooling, skills or implementation ideas, research official GitHub repositories first. Do not clone or install a repository unless the user explicitly approves a documented need.

### 3. Media and evidence rules (ZERO reused reference-creator clips)

- **When given a YouTube reference URL:**
  1. Pull the **transcript** (`youtube` MCP `getTranscripts`) and metadata to understand the exact story, claims, and sources.
  2. **Follow their sources directly:** Identify every **primary website, research paper, GitHub repo, official blog, product page, or tool** mentioned or shown in the reference video. Visit those **same live websites** using `chrome-devtools` MCP (plus `wikipedia` / `reddit` MCP where helpful).
  3. Capture **100% original real-time screenshots and verified data** directly from those primary websites.
  4. **DO NOT embed the reference YouTuber's face or video clip inside our final Short** — this protects the channel from copyright claims and reused-content warnings while keeping the video 100% original.
- Playlist/channel URL: inspect accessible catalogue metadata, then read transcripts of at most three representative videos to extract principles and primary sources.
- Never download full playlists/channels, bypass access controls, use private data, or claim to have watched inaccessible material.
- **Visual Sourcing Hierarchy (Real-First, Story-Dependent Clip Share, Selective Photorealistic AI Only Where Needed):**
  1. **Real-time primary media FIRST:** Pull `chrome-devtools` MCP mobile-width (`390–430px`) screenshots (or clean labelled diagrams if dense) from official blogs, X/Twitter posts, GitHub repos, and papers + **story-dependent (`0–6`, no forced universal minimum)** muted official primary-source demo clips only where they genuinely prove the beat (**ZERO** third-party commentary YouTuber faces/voices/clips). Log explicit `rights_status` for every external asset (`press_kit_permitted`, `open_license_mit_cc`, `original_capture`, `permission_verified`, or `editorial_screenshot_fallback`)—never assume short duration or muting guarantees rights.
  2. **Photorealistic AI images/video ONLY as a selective fallback (`0–3` max):** Use AI-generated visuals **only** when no real image/demo exists AND that specific beat genuinely needs a visual to land. Every AI visual must look **photorealistic and natural** (never glossy/plastic AI slop) — **NEVER** flood the whole reel with AI visuals, and treat clean `#F6F1EA` `typography_or_data` as a first-class visual choice.
- **Editorial Mode & Flexible 3-Mode Framing (`#F6F1EA`):** Pick **one primary editorial mode** per video (`live-product-demo`, `documentary-editorial`, `kinetic-data-explainer`, `creator-led-commentary`, or `cinematic-conceptual`) and choose Mode A / B / C per beat as a flexible toolkit (never force A→B→A→C on every topic; zero pink haze, zero floating square boxes).

### 4. Plan the reel inside research

The packet must contain:

- one primary editorial mode, original one-sentence thesis, and **3-Variant Hook Lab** (`(A)` striking real visual, `(B)` bold number/claim, `(C)` question/contradiction) picking 1 winner with rationale and placing the strongest real visual in `0–3s`;
- directed **Elora** script (with per-line `speed` `0.98–1.12` and `emphasis` words matching `04_projects/_template/segments.schema.json`, plus pronunciation notes) + **Beat Contracts** (`spoken_line`, `viewer_takeaway`, `claim_id`, `asset_id` + `rights_status`, `visual_purpose` including graphical visual intros, colorful brand/app logo popups, or `typography_or_data`, `motion_primitive` from `04_projects/_lib/motion.js`, `caption_mode` via `_lib/captions.js`, `audio_state` + `sfx` or `null`, and `transition_reason`);
- Primary-Source Claim Ledger & Asset/Rights Ledger (3–5 authoritative sources + any brand/app logos needed);
- sleek BGM + selective purposeful SFX rationale (`sfx: null` and stillness are valid; 2–3 dynamic drops/risers for `LRA >= 2.5 LU`);
- fail-closed Gate 2 whole-video `--draft` proxy + `qa_gate.py --draft` (`qa_gate.json` PASS) + dense `1–2s` / scene-boundary contact sheet plan;
- storage estimate and cleanup list;
- explicit assumptions and open questions.

### 5. Submit to Autonomous Gate 1 Reviewer (`gate-reviewer-agent`)

Once `02_references/research/<YYYY-MM-DD>-<slug>/README.md` is saved, **spawn `.agents/skills/gate-reviewer-agent/SKILL.md` (Gate 1)** with ONLY `01_channel_brand/LEARNING_MEMORY.md` and the new research packet:
- If `VERDICT: APPROVE` → Proceed **automatically** to Stage 4 (create project folder, generate Elora voiceover, fetch real clips/logos/screenshots, build the unified full-length timeline using `_lib/motion.js` & `_lib/captions.js`, render `--draft` proxy + `qa_gate.py --draft` + dense `1–2s` contact sheet for Gate 2) without pausing for the user.
- If `VERDICT: REJECT` → Fix ONLY the listed items and re-submit (max 2 auto-retries).
- Pause for user approval ONLY if the user explicitly requested `"manual gates"` or `gate-reviewer-agent` returns `VERDICT: ESCALATE_TO_USER`.

On approval, hand the research packet to `video-studio-director`. Its first task is to create `04_projects/<YYYY-MM-DD>-<slug>/BRIEF.md` from the approved research packet and build the unified full-length timeline.

## Token and storage efficiency

- Prefer metadata, chapters, transcript excerpts and key frames over full-video analysis.
- Start with 3–5 authoritative sources; add more only to resolve a material disagreement.
- Store conclusions, source URLs and timestamps—not long copied transcripts or web-page dumps.
- Keep analysis prose concise and structured; do not re-summarize the same source in multiple files.
- Maximum temporary research media: three 60s 720p samples plus selected proof assets. Delete temporary samples after the final QA and retain source citations.

## Research quality test

Reject/flag the packet if claims lack sources, the planned visuals are decorative rather than evidentiary, the reel is too close to a reference creator/video, or the proposed story cannot be understood without a generic AI template.
