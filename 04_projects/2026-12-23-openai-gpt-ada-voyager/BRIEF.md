# Project Brief — 2026-12-23-openai-gpt-ada-voyager

> Stage 4 build brief for **Video 01: OpenAI GPT-Ada (Voyager)**, following Gate 1 `APPROVE` of `02_references/research/2026-12-23-openai-gpt-ada-voyager/README.md`.

## 1. Core Decision
- **Research Packet:** `02_references/research/2026-12-23-openai-gpt-ada-voyager/README.md`
- **Format / Target Duration:** YouTube Short (9:16, 1080×1920, 60 fps) / ~44–47s
- **Primary Editorial Mode:** `live-product-demo`
- **Host & Voice:** **Elora** — Female Kokoro-82M ONNX (`py -3.11 .agents/skills/music/scripts/tts_kokoro.py --voice af_heart`, per-line `speed` `1.00–1.06` + `emphasis`, forward vocal presence EQ `2.5–4 kHz` + `-22` to `-25 dB` BGM ducking)
- **Canvas Standard:** `#F6F1EA` warm editorial paper + `#1F1B18` charcoal ink, flexible Mode A (Full-Bleed Demo) / Mode B (55/45 Split-Stage) / Mode C (Kinetic Data Card) chosen per beat — **ZERO pink haze over video, ZERO small `980×800px` floating boxes, ZERO flat `#FFFFFF` voids, ZERO dark HUDs, ZERO blank cream text-card walls**
- **Captions Standard:** `04_projects/_lib/captions.js` (`72–96px` 1–3 word pages, active-word `#D9480F` highlight, safe zones `top >= 18.5%`, `bottom >= 24.5%`, `sides >= 9%`, active through closing CTA, duplicate-headline suppression)
- **Media & Originality Check:** Official `@OpenAI` YouTube demo clips (`k6k-l4MAPCg` *Introducing OpenAI Voyager* & `X4SyCMN4P8Y` *How physicists are using GPT-Ada*, physically cropped to 9:16 in FFmpeg, muted, `rights_status: press_kit_permitted`) + mobile-width (`390px`, `3×` DPR) primary screenshots (`openai.com/index/gpt-ada-physics/`, `community.openai.com`) + colorful SVG brand logo popups (`OpenAI`, `Unreal Engine`, `Blender`, `Linux`, `Codex`) — **ZERO third-party commentary YouTuber clips, ZERO AI-generated fallback images needed**
- **One-Sentence Thesis:** OpenAI's secret invite-only **GPT-Ada** doesn't just generate AI video clips—it opens Unreal Engine, Blender, chip simulators, and real robots to build **editable** 3D worlds and working hardware from scratch, which raises one huge question: why can't regular ChatGPT users touch it yet?

## 2. Stage 1 Reference DNA Applied
- **Reference Channels:** `@vaibhavsisinty/shorts`, `@VarunMayya/shorts`, `@manavgolecha/shorts`
- **Background & Atmosphere DNA:** Clean `#F6F1EA` editorial paper with real full-bleed / split-stage product demos; colorful brand logos spring-popped in sync with spoken words.
- **Sleek BGM & Crisp SFX DNA (`AUDIO_CLIPS_REFERENCE.md`):** `duru-bed-rhythm-perspective.mp3` (approved) sidechained `-22` to `-25 dB` under Elora VO, with `0.28s` silence drop before the hardware/robotics turn (`B04`) and `0.25s` breath before the invite-only catch (`B06`), plus crisp `-14` to `-18 dB` synced SFX (`>= 80 ms` spacing).
- **Explicitly NOT Copied:** Third-party creator faces, commentary clips, scripts, voices, copyrighted reference music.

## 3. Beat-by-Beat Storyboard

| Beat & Time | Elora Spoken Line | Mode + Visual / Official Demo Clip | Caption & Audio |
|---|---|---|---|
| B01 (`0:00–0:04`) | "OpenAI just dropped a secret AI that built **two playable Unreal Engine games** in two weeks." | Mode A: Full-bleed official *CRITTERZ* / Voyager 3D world demo moving on frame 1 + colorful `OpenAI` & `Unreal Engine` logo `springPop` | `78px` captions; BGM enters crisp + `pop-large-in` |
| B02 (`0:04–0:11`) | "It's called **GPT-Ada**—OpenAI's **fifty-first** model this year—and unlike AI video generators, it doesn't just fake pixels." | Mode B Split: Official Blender rally-car / 3D viewport demo top + `51 MODELS IN 2026` counter & `Blender` logo pop bottom | Captions active; `numberCount` + `data-countup` |
| B03 (`0:11–0:18`) | "It actually opens **Unreal Engine** and **Blender**, writes the code for twelve straight hours, and hands you **editable 3D worlds** with real rigs and physics." | Mode A/B: Official Unreal Engine / Blender viewport & rig clip + synced `Unreal Engine` & `Blender` logo pops | Captions active; `whoosh-fast-medium` + `click-snap-firm` |
| B04 (`0:18–0:27`) | "And games aren't even the craziest part. GPT-Ada designed a **RISC-V CPU** that booted **Linux** in simulation—and trained a real robot to play **all fifty-nine piano notes** in under twenty minutes." | `0.28s` BGM drop → Mode B/A: Official robot piano/3D-vase & RISC-V simulation clip + `Linux` logo pop + `47/59 → 59/59` progress bar | Captions active; `reverse-whoosh-short-strong` → `bass-808-short` |
| B05 (`0:27–0:35`) | "It even boosted OpenAI's own **Codex** speed by **thirty percent**, hit **ninety-one percent** on MirrorCode, and helped physicists model quantum particles." | Mode B: Official `How physicists are using GPT-Ada` clip + mobile-width `openai.com/index/gpt-ada-physics/` screenshot with `multiply` highlight + `+30%` / `91%` stats | Captions active; `writing-highlighter` (`sfx: null` on second half) |
| B06 (`0:35–0:46`) | "Here's the catch: **you can't use it yet.** GPT-Ada is locked inside invite-only **OpenAI Voyager** for enterprises—while everyone else stays on GPT-6.3 Astra. Would you trust an AI to ship your next game or chip?" | Mode C/B: Voyager invite-gate mobile screenshot + `96.97% vs 96.59%` GPQA comparison card + `OpenAI` Voyager badge | Captions active through closing CTA; `impact-medium-firm` + clean BGM resolve |

## 4. Audio Plan
- **BGM:** `02_references/audio_library/bgm/duru-bed-rhythm-perspective.mp3`
- **Voice:** Elora (`af_heart`) with `2.5–4 kHz` presence EQ (+3 dB), compression, and `-23 dB` BGM ducking under speech.
- **3 Audio States:** Hook (`0–4s`) → Development (`4–18s`) → `0.28s` silence drop + `808` payoff (`18–27s`) → Science proof (`27–35s`) → Catch & CTA (`35–46s`).
- **SFX:** Crisp `-14.5` to `-17.5 dB` synced via `sfx_index.json`, `>= 80 ms` spacing, `writing-highlighter` capped at `<= 2×`.

## 5. Gate 2 Status
- **Gate 2 Status:** `awaiting gate-reviewer-agent (Gate 2)`
