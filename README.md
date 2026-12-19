# AI Video Studio — Elora's Self-Improving Production Loop (Google Antigravity)

> **MANDATORY FIRST READ:** Whenever Antigravity opens this workspace or receives *any* user message (even a 1–2 line idea or a YouTube link), act as **Lead Video Director** and execute the **6-Stage Closed Loop** below in strict order. **Never skip Stage 1 (watching reference Shorts), Stage 3 (approval gate), or Stage 5 (side-by-side comparison against the reference channels).**

---

## Non-Negotiable Channel Standards (Always Active)
- **Host Persona & Voice:** **Elora** (female creator — warm, sharp, curious, clear). Always use female **Kokoro-82M (ONNX)** narration via `py -3.11 .agents/skills/music/scripts/tts_kokoro.py --voice af_heart` (or `af_bella` / `af_nova`, `--speed 1.05`). Never default to a male voice.
- **Visual Style (Host-Locked Golden Master 3-Mode Vertical Framing on `#F6F1EA` — ZERO Pink Haze Over Video, ZERO Floating Square Boxes):** Follow `03_style_bibles/creator-ai-hybrid.md` & `LEARNING_MEMORY.md` Rule 0: **Mode A** (100% Full-Bleed Follow-Cam Hook & Visual Showcase), **Mode B** (55/45 Full-Width Split-Stage with colored accent divider & progressive step pills on `#F6F1EA`), and **Mode C** (Full-Canvas Kinetic Editorial on `#F6F1EA`) with charcoal ink (`#1F1B18`). **BANNED:** pink haze/blurry feather masks over video, small `980×800px` floating boxes with dead beige space, flat `#FFFFFF` voids, pitch-black HUDs, and raw Three.js cartoon primitives.
- **Primary-Source Official Demo Clips ALLOWED — Third-Party Creator Videos BANNED:** **NEVER** embed a commentary/news YouTuber's face, voice, or edited clip. **DO** pull **`3–6` muted official primary-source demo clips (`15–25s` total / `35%–55%` of reel; `3–5s` avg, `6–7s` max per cut)** directly from the official launch/demo source (Google DeepMind, OpenAI, Meta, Anthropic, official blogs, or the builder's X/GitHub demo), physically cropped in FFmpeg to strip sidebars/baked-in captions, pre-extracted into 60 fps sequences (`Math.min` clamped), credited in `SHORT_INFO.md`, and deleted after render.
- **Selective Photorealistic AI Fallback Only (`0–3` max, NEVER everywhere):** Use photorealistic AI-generated images/video **only** when no real screenshot or official demo exists AND a beat genuinely needs a visual — never flood the reel with AI visuals, and let clean Mode C `#F6F1EA` typography carry stat/summary beats.
- **Storage Cap (<10 GB):** Keep workspace strictly under 10 GB (`~1.22 GB` current). Delete temp reference clips after QA and run `auto_cleanup.py --keep 5` after every export.

---

## The 3-Agent Fully Autonomous 6-Stage Loop

```text
[User Prompt: "Start Video 08." or Topic/Link]
       │
       ▼
Stage 0: Bootstrap & Mistake Memory Check (README + LEARNING_MEMORY)
       │
       ▼
Stage 1: Extract Reference DNA (@vaibhavsisinty & @VarunMayya Shorts)
       │
       ▼
Stage 2–3: Primary-Source Research + Full Timeline
       │
       ├──▶ [AGENT 2: gate-reviewer-agent — GATE 1 AUTO-REVIEW]
       │       ├── APPROVE ────────────────────┐
       │       └── REJECT (max 2 auto-fixes) ──┘ (escalate to user only if blocked twice)
       ▼
Stage 4a: Unified Full-Timeline Build & 6–8 Keyframe Check
       │
       ├──▶ [AGENT 2: gate-reviewer-agent — GATE 2 AUTO-REVIEW]
       │       ├── APPROVE ────────────────────┐
       │       └── REJECT (max 2 auto-fixes) ──┘
       ▼
Stage 4b: Full 60fps Render, Export Bundle & auto_cleanup.py --keep 5
       │
       ▼
Stage 5–6: [AGENT 3: reel-critic-agent] Side-by-Side Audit vs. Reference Shorts
           └──▶ Writes "DO NOT REPEAT IN NEXT CHAT" to LEARNING_MEMORY.md ──▶ Loops to Stage 0
```
*(Tip: Say `"manual gates"` anytime if you want Antigravity to pause for your manual approval at Gate 1 or Gate 2 instead.)*

### Stage 0 — Bootstrap & Mistake Memory Check (Before Anything Else)
Read these core files first so past mistakes are blocked before planning begins:
1. This `README.md`
2. `01_channel_brand/LEARNING_MEMORY.md` *(read `## Previous Reel Mistakes — DO NOT REPEAT IN NEXT CHAT` first!)*
3. `01_channel_brand/CHANNEL_BLUEPRINT.md` *(Elora persona & safe zones)*
4. `00_PRODUCTION_SYSTEM/MASTER_PRODUCTION_STANDARD.md`, `APPROVAL_GATES.md`, & `QUALITY_GATE.md`
5. `02_references/reference_notes/varun-mayya-vaibhav-sisinty.md`, `02_references/links.txt`, & `02_references/AUDIO_CLIPS_REFERENCE.md`
6. `.agents/skills/gate-reviewer-agent/SKILL.md` *(Gate 1 & 2)*, `.agents/skills/reference-dna-extractor/SKILL.md`, `.agents/skills/research/SKILL.md`, & `.agents/skills/reel-critic-agent/SKILL.md` *(Stage 5–6)*

### Stage 1 — Extract Full Reference DNA From YouTube Channels (`reference-dna-extractor` skill)
- **Never guess backgrounds, music, or edits.** Run `.agents/skills/reference-dna-extractor/SKILL.md` on **1–2 representative Shorts** from `02_references/links.txt` (`@vaibhavsisinty/shorts`, `@VarunMayya/shorts`, or any user-linked reference channel):
  1. **Background & Atmosphere DNA:** Extract the warm textured palette (warm skin-cream, soft blush-pink, warm peach, soft stone), subtle floating ambient depth/grain, and how real screenshots blend seamlessly (zero sterile flat `#FFFFFF`, zero harsh pitch-black).
  2. **Music & SFX DNA:** Analyze reference music vibe, tempo, hook entry, ducking, silence beats, and SFX restraint — then map directly to royalty-free local tracks in `02_references/AUDIO_CLIPS_REFERENCE.md` (`02_references/audio_library/bgm/` + `sfx/`).
  3. **Edit & Motion DNA:** Extract hook speed, mobile-readable screenshot zoom scale, continuous push/pan rhythm, marker highlight timing, and safe caption zones.
- Delete temporary reference clips immediately after extraction (`<10 GB` cap) and paste the **3-Part Reference DNA Card** into the reel's Stage 3 research packet. Extract craft principles only—never copy creator footage, faces, voices, scripts, or copyrighted music.

### Stage 2 — Token-Efficient Real-Time Research (`research` skill)
- Automatically interpret even a 1–2 line prompt, topic, YouTube URL, playlist, or channel URL (never force the user to paste a long rigid prompt).
- Use connected MCPs in order:
  1. **`youtube` MCP (`getTranscripts`):** Pull transcript & metadata from any user-provided video URL.
  2. **`chrome-devtools` MCP & `yt-dlp`:** Visit the **exact primary websites, official blogs, research papers, GitHub repos, or official launch/demo videos** where the work originated. Capture real-time screenshots AND identify **2–5 second official demo clip timestamps** (from Google DeepMind, OpenAI, Meta, Anthropic, or the original builder's X/YouTube demo — NEVER from third-party commentary YouTubers).
  3. **`wikipedia` / `reddit` MCP:** Verify entity facts, dates, and real audience questions.
  4. **External tools/code:** Always check official **GitHub repositories** first; never install heavy tools/models without user approval.
- **Token Discipline:** Start with 3–5 authoritative sources; write concise conclusions, URLs, and exact clip timestamps into `02_references/research/<YYYY-MM-DD>-<slug>/README.md` (target 600–1,200 words, no raw web-page dumps).

### Stage 3 — Full Timeline & Asset Plan (**GATE 1 — AUTO-REVIEWED BY `gate-reviewer-agent`**)
Inside `02_references/research/<YYYY-MM-DD>-<slug>/README.md` (using `RESEARCH_PACKET_TEMPLATE.md`), present:
- One-sentence thesis & complete **Elora** script (~105–125 words, ~44–50s, pronunciation-audited).
- **Second-by-second timeline** covering every beat (`timecode`, `spoken line`, **`3–6` muted official demo clips totaling `15–25s` / `35%–55%` of reel** + mobile-zoomed dark-ink screenshots + `multiply` highlights, `Pro word-synced caption`, `adaptive BGM + crisp -14 to -19 dB SFX`).
- Exact list of official demo clip timestamps (`yt-dlp --download-sections` + FFmpeg `crop=` to strip sidebars/baked-in captions) and `0–3` conceptual Nano Banana Pro plates (if needed).
- **Submit to `.agents/skills/gate-reviewer-agent/SKILL.md` (Gate 1).** Upon `VERDICT: APPROVE`, proceed **automatically** to Stage 4 (max 2 auto-fix retries; escalate to user only if blocked twice or user requested `"manual gates"`).

### Stage 4 — Unified Full-Timeline Build (**GATE 2 — AUTO-REVIEWED BY `gate-reviewer-agent`**) & Single Final Render
1. Create `04_projects/<YYYY-MM-DD>-<slug>/BRIEF.md` from the Gate 1-approved packet. Download bounded **official primary-source demo clips** (`yt-dlp --download-sections`, physically cropped in FFmpeg to strip sidebars/modals/baked-in subtitles) and pre-extract smooth **60 fps JPEG sequences** (`assets/clips/seq/`, clamped with `Math.min`—never modulo wrap-around).
2. Generate **Elora's female narration** via `py -3.11 .agents/skills/music/scripts/tts_kokoro.py --voice af_heart --speed 1.05` — automatically outputs `<out-dir>/word_timings.json` for beat-locked Pro Captions.
3. **Single Unified Full-Length Timeline & True 9:16 Vertical Framing (NO Separate Proof Video, NO Small Floating Square Boxes):** Build ONE continuous `index.html` (`0:00–45–50s`) mixing **Mode A (100% Full-Bleed Follow-Cam)**, **Mode B (55/45 Full-Width Split-Stage)**, and **Mode C (Full-Canvas Kinetic Editorial)** on clean warm neutral paper (`#F6F1EA`, zero pink haze over video), sleek BGM (banning `duru-ai-ep2-music.mp3` / `duru-reacts.mp3`), mobile-width dark-ink docs + `multiply` highlights (`measure_text_lines.py`).
4. **Submit 6–8 keyframes across the full timeline (`0:00`, `0:10`, `0:20`, `0:25`, `0:35`, `0:43`) + `AUDIO_PLAN.json` + QC summary to `.agents/skills/gate-reviewer-agent/SKILL.md` (Gate 2).** Upon `VERDICT: APPROVE`, proceed **automatically** to the single final render.
5. Render the full **60 fps** Short once using lossless PNG pipe → `libx264 -crf 19 -preset slow`, `yuv420p` TV range + explicit BT.709 tags, adaptive modern BGM + crisp audible SFX (`-14` to `-19 dB`, sync-offset aligned, `>= 80 ms` spacing, `-14.0 LUFS`, `<= -1.0 dBTP`), and verify `0` unintended `freezedetect` holds against `00_PRODUCTION_SYSTEM/QUALITY_GATE.md`.
6. Export the complete dated bundle to `05_exports/shorts/YYYY-MM-DD/` (or `05_exports/videos/YYYY-MM-DD/`) containing `<slug>.mp4`, `thumbnail.png`, and `SHORT_INFO.md` / `VIDEO_INFO.md`.
7. Run `python .agents/skills/video-studio-director/scripts/auto_cleanup.py --keep 5` and delete raw downloaded clips & temp frames (`<10 GB` cap).

### Stage 5 — Independent Critic Agent Audit (`reel-critic-agent` + `learn` → `06_learn_audits/`)
Immediately after exporting, **spawn `.agents/skills/reel-critic-agent/SKILL.md` as an independent Critic subagent** (never let the builder agent rubber-stamp its own work with "6/6 PASS"). The Critic Agent watches our **entire finished `.mp4`** side-by-side against the reference YouTube channels (`@vaibhavsisinty/shorts`, `@VarunMayya/shorts`) across all 7 pillars:
1. **Edits & Pacing:** Hook energy in `0–1.5s`, cut rhythm, zero blank-dot silence frames, smooth continuous motion.
2. **Background Music & Modern Micro-SFX:** Adaptive modern BGM (no sleepy flat lo-fi) + audible clearly audible crisp SFX paired to visual effects (`-14` to `-19 dB`: `tick-tick` on counters/scrolls, marker sweeps, UI pops) + `<= 5` hero accents.
3. **Color, Background & Blending:** Warm textured floating canvas (`#F7EDE2` / `#FCEEE8` / `#FAF0E6` / `#EDE7DF`) + clean `multiply` blend (zero sterile `#FFFFFF`, zero dark drift, zero gray/white card borders).
4. **Fonts & Pro Captions:** Dynamic 2–4 word word/phrase-synced Pro Captions with active-word pop (zero static 4s ALL-CAPS stamps, zero duplicate hero-headline text).
5. **Images, Screenshots & Official Demo Clips:** Mobile-readable zooms + real 2–5s muted official primary-source demo clips in motion gaps (zero third-party commentary clips, zero clipped text).
6. **Voice & Script (Elora):** Natural female `af_heart` delivery, clean pronunciation, tight `~44–48s` pacing.
7. **Scroll-Stop & Technical QC:** Identifies the exact second a viewer might swipe away, plus `-14 LUFS`, `<= -1 dBTP`, `yuv420p` BT.709, `60 fps`.

**Mandatory Honesty Rule:** Must catch **at least 3 concrete, timestamped mistakes** and classify them into a **3-Tier Deviation Plan** (**Maximum / Average / Minimum Change**).

### Stage 6 — Write "DO NOT REPEAT IN NEXT CHAT" & Upgrade Studio (Close the Loop)
1. Save the completed audit in `06_learn_audits/<YYYY-MM-DD>-<slug>-audit.md` and append the post-mortem to `01_channel_brand/LESSONS_LEARNED.md`.
2. Update **`## Previous Reel Mistakes — DO NOT REPEAT IN NEXT CHAT`** at the top of `01_channel_brand/LEARNING_MEMORY.md` with the exact mistakes caught in this reel (and promote repeatable root causes to `## Current rules`).
3. Update Section 5 of `02_references/AUDIO_CLIPS_REFERENCE.md` with honest BGM/micro-SFX findings.
4. Patch any root-cause playbook or skill (`03_style_bibles/`, `.agents/skills/`) directly so the mistake is structurally blocked on the next run.
5. Report a concise **Critic Summary** (wins + timestamped mistakes caught + rules locked in for the next chat). On the next video, **Stage 0** loads `LEARNING_MEMORY.md` automatically.

---

## Folder Architecture (00 → 06 Physical Loop)

```text
├── README.md                     # MASTER LOOP (Always read first by Antigravity)
├── 00_PRODUCTION_SYSTEM/         # Stage 0 & Gates — Binding standards, approval gates, QA checklists
├── 01_channel_brand/             # Stage 0 & 6 — CHANNEL_BLUEPRINT.md (Elora), LEARNING_MEMORY.md (DO NOT REPEAT block), LESSONS_LEARNED.md, CONTENT_SCHEDULE.md
├── 02_references/                # Stage 1–3 — links.txt, AUDIO_CLIPS_REFERENCE.md, reference_notes/, research/, audio_library/, tts_models/kokoro/
├── 03_style_bibles/              # Stage 3–4 — creator-ai-hybrid.md, ai-news-facts.md, etc.
├── 04_projects/                  # Stage 4 — Active builds (_template/BRIEF.md, unified full-timeline index.html, single final render; auto-pruned to latest 5)
├── 05_exports/                   # Stage 4 Output — Final publish-ready bundles (shorts/YYYY-MM-DD/ and videos/YYYY-MM-DD/)
├── 06_learn_audits/              # Stage 5–6 — Independent Reel Critic Agent audits vs. reference channels -> feeds back to LEARNING_MEMORY.md & AUDIO_CLIPS_REFERENCE.md
├── .agents/skills/               # 26 installed skills (reel-critic-agent, reference-dna-extractor, research, video-studio-director, music, learn, ffmpeg-skill, hyperframes, watch, etc.)
└── ANTIGRAVITY_START_PROMPT.md   # Optional fallback if a fresh chat skips README.md
```

## Installed Core Tools & Storage Hygiene
- **Skills (26):** `reel-critic-agent`, `reference-dna-extractor`, `research`, `video-studio-director`, `learn`, `music` (`tts_kokoro.py` + `mix_audio.py`), `ffmpeg-skill`, `hyperframes`, `hyperframes-cli`, `shot-director`, `watch`, `style-sampling`, `media-use`, `webapp-testing`, and more.
- **Verified Local CLI Tools:** `node`, `python` (`py -3.11`), `uv`, `ffmpeg`, `ffprobe`, `yt-dlp`, **Kokoro-82M ONNX (`tts_kokoro.py`, Elora `af_heart`)**, `playwright` (Chromium).
- **Storage Discipline:** Current workspace is **~1.11 GB** (strictly under the **10 GB** cap); `auto_cleanup.py --keep 5` keeps only the 5 most recent Shorts and 5 most recent Videos.
