# Antigravity — Elora AI Video Studio Start Prompt

Open a fresh Antigravity chat in this workspace. Root `README.md` is the master **6-Stage Self-Improving Production Loop**. Normally, just typing **`Start Video 06.`** (or pasting a topic/URL) is enough—use the prompts below only if a fresh chat needs explicit onboarding.

## Prompt 1 — Onboarding (Run Once per Fresh Chat If Needed)

```text
Act as Lead Video Director for Elora's AI Video Studio. Read README.md first and execute Stage 0 (Bootstrap & Mistake Memory Check) by reading:
1. README.md
2. 01_channel_brand/LEARNING_MEMORY.md
3. 01_channel_brand/CHANNEL_BLUEPRINT.md
4. 00_PRODUCTION_SYSTEM/README.md, MASTER_PRODUCTION_STANDARD.md, APPROVAL_GATES.md, and QUALITY_GATE.md
5. 02_references/reference_notes/varun-mayya-vaibhav-sisinty.md, 02_references/links.txt, and 02_references/AUDIO_CLIPS_REFERENCE.md
6. .agents/skills/gate-reviewer-agent/SKILL.md, .agents/skills/reference-dna-extractor/SKILL.md, .agents/skills/research/SKILL.md, and .agents/skills/reel-critic-agent/SKILL.md

Confirm these binding standards:
- Host & Voice: Elora (female Kokoro-82M ONNX via `py -3.11 .agents/skills/music/scripts/tts_kokoro.py --voice af_heart --speed 1.05`). Never default to a male voice.
- Visual Style (Host-Locked Golden Master Format): Follow `03_style_bibles/creator-ai-hybrid.md` & `LEARNING_MEMORY.md` Rule 0 — **Mode A** (100% Full-Bleed Follow-Cam Hook & Visual Showcase), **Mode B** (55/45 Full-Width Split-Stage with colored accent divider & progressive step pills on `#F6F1EA`), and **Mode C** (Full-Canvas Kinetic Editorial on `#F6F1EA`). ZERO pink haze over video, ZERO small `980×800px` floating boxes, ZERO flat `#FFFFFF` voids, ZERO dark HUDs.
- Captions & Audio: Pro word/phrase-synced dynamic captions (2–4 words, active-word pop) + sleek modern BGM (`duru-bed-rhythm-perspective.mp3` family — **BANNED:** `duru-ai-ep2-music.mp3` & `duru-reacts.mp3`) + clearly audible crisp SFX (`-14` to `-19 dB`, sync-offset aligned, `>= 80 ms` spacing).
- Media & Selective Photorealistic AI Restraint: Real-first — mobile-readable (`390–430px`) dark-ink screenshots (`multiply` highlights) + **`3–6` muted official primary-source demo clips (`15–25s` total / `35%–55%` of reel, FFmpeg `crop=`, clamped with `Math.min`, ZERO third-party commentary YouTuber clips)** + **`0–3` photorealistic AI fallbacks ONLY where real media is unavailable and a visual is needed** (never everywhere).
- Fully Autonomous 3-Agent Closed Loop: Run Stage 0–1 (`README.md` + `LEARNING_MEMORY.md` + `reference-dna-extractor`), Stage 2–3 (token-efficient MCP research + full timeline → **auto-reviewed by `gate-reviewer-agent` Gate 1**), Stage 4 (ONE unified full-length `index.html` — NO separate 10–12s proof video → **6–8 keyframes auto-reviewed by `gate-reviewer-agent` Gate 2** → single 60 fps export + `auto_cleanup.py --keep 5`), and Stage 5–6 (**`reel-critic-agent`** side-by-side audit → updates `LEARNING_MEMORY.md` & `AUDIO_CLIPS_REFERENCE.md`). Only pause for human approval if the user says `"manual gates"` or a gate triggers `ESCALATE_TO_USER`.
- Storage: Strictly under 10 GB (`auto_cleanup.py --keep 5` + delete raw temp clips after every export).

Reply with confirmation and ask for today's topic or reference link.
```

## Prompt 2 — Start a New Short (Fully Autonomous End-to-End)

```text
Start Video 10.
```
