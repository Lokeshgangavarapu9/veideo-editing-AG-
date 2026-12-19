# AI Video Studio — Elora's Self-Improving Production Loop (Google Antigravity)

> **MANDATORY FIRST READ:** Whenever Antigravity opens this workspace or receives *any* user message (even a 1–2 line idea or a YouTube link), act as **Lead Video Director** and execute the **6-Stage Closed Loop** below.
>
> **Single Source of Truth (Rule Precedence):** `00_PRODUCTION_SYSTEM/MASTER_PRODUCTION_STANDARD.md` → per-video approved `BRIEF.md` → `00_PRODUCTION_SYSTEM/QUALITY_GATE.md` → `.agents/skills/*`. Do not duplicate conflicting numeric quotas across files.

---

## Core Channel Standards (Always Active)
- **Editorial First (No Checklist Theater):** Optimize for hook curiosity, clear story progression, verified proof, and viewer emotion—not forced shot quotas or effect counts. Pick **one primary editorial mode per video** (`live-product-demo`, `documentary-editorial`, `kinetic-data-explainer`, `creator-led-commentary`, or `cinematic-conceptual`).
- **Host Persona & Directed Voice (Elora):** Female **Kokoro-82M (ONNX)** (`af_heart` / `af_bella` / `af_nova`) via `py -3.11 .agents/skills/music/scripts/tts_kokoro.py`. Direct emphasis, pauses, and pronunciation per sentence; audition 2–3 candidates for the first 5 seconds and listen to the full VO before locking `word_timings.json`.
- **Brand Visual Identity (`#F6F1EA`):** Warm editorial paper (`#F6F1EA` / `#F3ECE4`), charcoal ink (`#1F1B18`), flexible Mode A / B / C framing chosen per beat (never force A→B→A→C on every topic), 1-second mobile readability (`390–430px` `3×` DPR + `multiply` highlights or clean labelled diagrams). **Permanent Bans:** pink haze over video, flat `#FFFFFF` flashes, pitch-black HUDs, small `980×800px` floating boxes, raw Three.js primitives, and third-party commentary YouTuber clips.
- **Adaptive Real-First Media + Rights Ledger:** Clip count is **story-dependent (`0–6`, no universal minimum)**. Log explicit `rights_status` for every external asset (never assume short muted YouTube clips are automatically safe). Use photorealistic AI fallbacks strictly `0–3` max only where no real visual exists and a beat genuinely needs one (`typography_or_data` is a first-class choice).
- **Motivated Motion & Intentional Sound:** Direct cuts, J/L cuts, stillness, and `sfx: null` are valid. Every camera move tracks a focal subject and settles cleanly. Use sleek modern BGM (`02_references/AUDIO_CLIPS_REFERENCE.md`; **BANNED:** `duru-ai-ep2-music.mp3`, `duru-reacts.mp3`) and selective crisp SFX only where they add focus or momentum (`~ -14.0 LUFS`, `<= -1.0 dBTP`).
- **Storage Cap (< 10 GB):** Delete temp clips after QA, run `auto_cleanup.py --keep 5` after every export, and keep `04_projects/` pruned to 5 folders.

---

## The 3-Agent 6-Stage Production Loop

```text
[User Prompt: Topic, Link, or Video #]
       │
       ▼
Stage 0: Preflight & Mistake Memory Check (README + MASTER_PRODUCTION_STANDARD + LEARNING_MEMORY)
       │
       ▼
Stage 1–2: Selective Reference Craft Notes + Token-Efficient Primary-Source Research (MCPs)
       │
       ▼
Stage 3: Story Arc + Beat Contracts + Claim & Rights Ledgers (02_references/research/<slug>/README.md)
       │
       ├──▶ [AGENT 2: gate-reviewer-agent — GATE 1 (Story, Proof, Rights, Past Defects)]
       │       ├── APPROVE ────────────────────┐
       │       └── REJECT (max 2 auto-fixes) ──┘ (escalate if blocked twice or "manual gates")
       ▼
Stage 4a: Unified Full-Timeline Build + Directed Elora VO + Whole-Video Low-Res Proxy + Dense 1–2s Contact Sheet
       │
       ├──▶ [AGENT 2: gate-reviewer-agent — GATE 2 (FAIL-CLOSED Whole-Proxy & Boundary Check)]
       │       ├── APPROVE ────────────────────┐
       │       └── REJECT (max 2 auto-fixes) ──┘
       ▼
Stage 4b: Single Final 60fps Render (BT.709, -14 LUFS) → Watch Exact Final MP4 → Export Bundle & Cleanup (--keep 5)
       │
       ▼
Stage 5–6: [AGENT 3: reel-critic-agent] Evidence-Based Audit (Material Issues Only — No Forced Defect Quota)
           └──▶ Promotes validated repeatable root causes to LEARNING_MEMORY.md ──▶ Loops to Stage 0
```
*(Tip: Say `"manual gates"` anytime to pause for your sign-off at Gate 1 or Gate 2; final creative release always belongs to you.)*

---

### Stage 0 — Preflight & Mistake Memory Check
Read these authority files first:
1. This `README.md`
2. `00_PRODUCTION_SYSTEM/MASTER_PRODUCTION_STANDARD.md` *(Single Source of Truth)*
3. `01_channel_brand/LEARNING_MEMORY.md` *(1-page core principles + `## Active Regression Checks`)*
4. `00_PRODUCTION_SYSTEM/APPROVAL_GATES.md` & `QUALITY_GATE.md`
5. `02_references/AUDIO_CLIPS_REFERENCE.md` & `02_references/links.txt` (`@VarunMayya/shorts`, `@vaibhavsisinty/shorts`, `@manavgolecha/shorts`)

### Stage 1–2 — Selective Reference Craft & Token-Efficient Primary Research (`research` skill)
- Study reference benchmarks selectively for **hook mechanics, story turns, proof timing, visual variety, voice presence, and sound contrast** (never surface-cloning or sampling every channel on every video).
- Use connected MCPs (`youtube`, `chrome-devtools`, `wikipedia`, `reddit`) with **3–5 authoritative primary sources**, logging conclusions, URLs, timestamps, and `rights_status` into `02_references/research/<YYYY-MM-DD>-<slug>/README.md` (`600–1,200` words, zero raw page dumps).

### Stage 3 — Story Beat Contracts (**GATE 1 — `gate-reviewer-agent`**)
- Write the full packet from `RESEARCH_PACKET_TEMPLATE.md`: one primary editorial mode, **3-Variant Hook Lab** (`A` real visual / `B` big number / `C` contradiction, picking 1 winner), directed Elora script, Claim Ledger, Asset & Rights Ledger, and Beat Contracts naming a motion primitive from `04_projects/_lib/motion.js`.
- Submit ONLY `LEARNING_MEMORY.md` + the research packet to `.agents/skills/gate-reviewer-agent/SKILL.md` (Gate 1).

### Stage 4 — Unified Build, `--draft` Proxy + Numeric `qa_gate.py` (**GATE 2 — FAIL-CLOSED**) & Final Render
1. Create `04_projects/<YYYY-MM-DD>-<slug>/BRIEF.md` and `segments.json` (following `04_projects/_template/segments.schema.json` with per-line `speed` `0.98–1.12` and `emphasis`). Audition 2–3 Elora takes on the first 5s and lock `word_timings.json`.
2. Build ONE unified `index.html` (`1080×1920`) using `04_projects/_lib/motion.js` (seekable GSAP master timeline) and `04_projects/_lib/captions.js` (`72–96px` 1–3 word captions with duplicate-headline suppression). Visually verify the **final `1.5s` payoff frames** of every embedded clip and `>= 40px` word-edge margins.
3. Render a fast **whole-video `--draft` proxy** (`python render_video.py --draft` → `540×960`, 30 fps) + **dense `1–2s` contact sheet**, then run `python 00_PRODUCTION_SYSTEM/qa_gate.py draft_proxy.mp4 --draft`. Submit to `gate-reviewer-agent` (Gate 2 — **fails closed** if `qa_gate.json` fails or only sparse keyframes are provided).
4. Upon Gate 2 `APPROVE`, render the single lossless 60 fps final MP4 (`python render_video.py --out ...`, `yuv420p` TV + BT.709, `-14.0 LUFS`, `<= -0.9 dBTP`), run `python 00_PRODUCTION_SYSTEM/qa_gate.py <final.mp4>`, **watch the exact final MP4**, export to `05_exports/shorts/YYYY-MM-DD/`, and run `auto_cleanup.py --keep 5` + prune `04_projects/` to 5.

### Stage 5–6 — Numeric & Pairwise Critic (`reel-critic-agent`)
- Spawn `.agents/skills/reel-critic-agent/SKILL.md` with `qa_gate.json` + `06_learn_audits/BASELINE.md` (or `02_references/benchmark_metrics.json`) to evaluate pairwise on **hook, pacing, motion, and clarity**.
- Output **the single biggest weakness + one concrete change** (no forced 3-mistake quota; `"No material defect found"` is valid), save to `06_learn_audits/<YYYY-MM-DD>-<slug>-audit.md`, and keep `LEARNING_MEMORY.md` to 1 crisp page (`<= 10` principles).

---

## Folder Architecture (00 → 06 Physical Loop)

```text
├── README.md                     # MASTER LOOP (Read first)
├── 00_PRODUCTION_SYSTEM/         # MASTER_PRODUCTION_STANDARD, studio_config.json, qa_gate.py, measure_benchmarks.py, check_setup.py
├── 01_channel_brand/             # CHANNEL_BLUEPRINT.md, LEARNING_MEMORY.md (1-page), LESSONS_LEARNED.md, CONTENT_SCHEDULE.md
├── 02_references/                # links.txt (3 channels), AUDIO_CLIPS_REFERENCE.md, research/, audio_library/, tts_models/kokoro/
├── 03_style_bibles/              # creator-ai-hybrid.md (flexible framing toolkit), etc.
├── 04_projects/                  # _lib/ (motion.js, captions.js), _template/ (portable render_video.py --draft, segments.schema.json), active builds (<= 5)
├── 05_exports/                   # Final publish-ready bundles (shorts/YYYY-MM-DD/ and videos/YYYY-MM-DD/)
├── 06_learn_audits/              # BASELINE.md + post-export audits -> validated LEARNING_MEMORY.md updates
└── .agents/skills/               # Active studio skills (7 unused threejs-* & nested dev skills archived in .agents/skills_archive/)
```

---

## Clean-Clone Setup & Excluded Local Assets

Large binary assets are intentionally excluded from Git via `.gitignore` (`02_references/tts_models/`, `02_references/audio_library/`, `02_references/clips/`, `05_exports/**/*.mp4`). On any fresh clone, validate all tools and local assets **before** starting a video:

```powershell
python 00_PRODUCTION_SYSTEM/check_setup.py
```

- **Asset & Dependency Manifest:** `00_PRODUCTION_SYSTEM/ASSET_MANIFEST.json` lists every required CLI tool (`ffmpeg`, `ffprobe`, `node`, optional `yt-dlp`), Python package (`playwright` + Chromium, `Pillow`, `numpy`), and excluded local binary (`kokoro-v1.0.fp16.onnx`, `voices-v1.0.bin`, approved BGM beds, `sfx_index.json`, and `sfx/` WAVs) with exact paths, sizes, licenses, and provisioning instructions.
- **Fail-Closed Behavior:** `check_setup.py` exits non-zero if any required tool or local asset is missing so the studio never silently substitutes low-quality voices, banned BGM tracks, or placeholder visuals.
