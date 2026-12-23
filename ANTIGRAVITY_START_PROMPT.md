# Antigravity — Elora AI Video Studio Start Prompt

Open a fresh Antigravity chat in this workspace. Root `README.md` is the master **6-Stage Self-Improving Production Loop**. Normally, just typing **`Start Video 01.`** (or pasting a topic/URL) is enough—use the prompts below only if a fresh chat needs explicit onboarding.

## Prompt 1 — Onboarding (Run Once per Fresh Chat If Needed)

```text
Act as Lead Video Director for Elora's AI Video Studio. Read README.md first and execute Stage 0 (Bootstrap & Mistake Memory Check) by reading:
1. README.md
2. 01_channel_brand/LEARNING_MEMORY.md (`## 10 Core Taste & Storytelling Principles` & `## Active Regression Checks`)
3. 01_channel_brand/CHANNEL_BLUEPRINT.md
4. 00_PRODUCTION_SYSTEM/README.md, MASTER_PRODUCTION_STANDARD.md, APPROVAL_GATES.md, and QUALITY_GATE.md
5. 02_references/reference_notes/varun-mayya-vaibhav-sisinty.md, 02_references/links.txt, and 02_references/AUDIO_CLIPS_REFERENCE.md
6. .agents/skills/gate-reviewer-agent/SKILL.md, .agents/skills/research/SKILL.md, .agents/skills/reel-critic-agent/SKILL.md, and .agents/skills/learn/SKILL.md

Confirm these binding standards:
- Host & Voice: Elora (female Kokoro-82M ONNX via `.agents/skills/music/scripts/tts_kokoro.py --voice af_heart`, per-line `segments.json` speed `0.98–1.12` + emphasis, vocal presence EQ `2.5–4 kHz` + `-22` to `-25 dB` BGM ducking so voice is loud, forward, and confident). Never default to a male voice.
- Visual Style (Story-First Editorial + Zero Blank Text-Card Walls): Follow `03_style_bibles/creator-ai-hybrid.md` & `LEARNING_MEMORY.md` — warm `#F6F1EA` canvas, graphical visual intros (maps, switches, UI animations — ZERO multi-second plain-cream text-only walls), colorful brand/app logo popups synced word-by-word, ZERO pink haze over video, ZERO small `980×800px` floating boxes, ZERO flat `#FFFFFF` flashes, ZERO dark HUDs.
- Shared Libraries & Captions: Use `04_projects/_lib/motion.js` (seekable GSAP timeline) and `04_projects/_lib/captions.js` (`72–96px` 1–3 word captions active through closing CTA, safe zones `18.5%–24.5%`, `9%` sides) + sleek modern BGM (`duru-bed-rhythm-perspective.mp3` family — **BANNED:** `duru-ai-ep2-music.mp3` & `duru-reacts.mp3`) + selective purposeful SFX (`-14` to `-19 dB`, sync-offset aligned, `>= 80 ms` spacing; `sfx: null` valid; `LRA >= 2.5 LU`).
- Media & Selective Photorealistic AI Restraint: Real-first — mobile-readable (`390–430px`) dark-ink screenshots (`multiply` highlights) + story-dependent (`0–6`) muted official primary-source demo clips (FFmpeg `crop=`, clamped with `Math.min`, explicit `rights_status`, ZERO third-party commentary YouTuber clips) + `0–3` photorealistic AI fallbacks ONLY where real media is unavailable and a visual is needed.
- Fully Autonomous 3-Agent Closed Loop: Run Stage 0–1 (`README.md` + `LEARNING_MEMORY.md`), Stage 2–3 (token-efficient MCP research + **3-Variant Hook Lab** + Beat Contracts → **auto-reviewed by `gate-reviewer-agent` Gate 1**), Stage 4 (ONE unified full-length `index.html` → **`render_video.py --draft` + `qa_gate.py --draft` PASS + dense `1–2s` contact sheet auto-reviewed by `gate-reviewer-agent` Gate 2 (FAIL-CLOSED)** → single 60 fps export + `qa_gate.py` PASS + `auto_cleanup.py --keep 5`), and Stage 5–6 (**`reel-critic-agent` + `learn`** using `qa_gate.json` + `benchmark_metrics.json` + `youtube_channel.py` → updates `LEARNING_MEMORY.md` & `AUDIO_CLIPS_REFERENCE.md`). Only pause for human approval if the user says `"manual gates"` or a gate triggers `ESCALATE_TO_USER`.
- Storage: Strictly under 10 GB (`check_setup.py` PASS + `auto_cleanup.py --keep 5` + delete raw temp clips after every export).

Reply with confirmation and ask for today's topic or reference link.
```

## Prompt 2 — Start a New Short (Fully Autonomous End-to-End)

```text
Start Video 01.
```
