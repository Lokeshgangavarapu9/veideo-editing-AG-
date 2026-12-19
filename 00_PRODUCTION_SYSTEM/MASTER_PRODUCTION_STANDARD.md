# Master Production Standard — Single Source of Truth (Elora Editorial Studio)

> **Rule Hierarchy (Precedence Order):**
> 1. **`00_PRODUCTION_SYSTEM/MASTER_PRODUCTION_STANDARD.md`** *(this file — channel principles & editorial policy)*
> 2. **Per-Video Approved `BRIEF.md`** *(story-specific mode, pacing, visual, voice, and audio choices)*
> 3. **`00_PRODUCTION_SYSTEM/QUALITY_GATE.md`** *(hard technical, legal, and viewer-comprehension gates)*
> 4. **`.agents/skills/*`** *(execution mechanics; link back here instead of duplicating conflicting numeric quotas)*

## The Default Outcome

Create original, evidence-led, full-screen short-form and long-form creator videos with a real hook, clear story arc, verified primary-source proof, motivated camera motion, natural voice performance, and intentional sound contrast. **Optimize for viewer comprehension and retention—never for a checklist score or forced effect quota.**

---

## Core Editorial Standards

1. **Story-First Beat Design (One Primary Editorial Mode Per Video):**
   Before scripting, pick **one dominant editorial mode** that fits the topic rather than forcing the same template onto every story:
   - `live-product-demo` (real software/hardware action drives the reel)
   - `documentary-editorial` (reported timeline, primary docs, real-world proof)
   - `kinetic-data-explainer` (numbers, comparisons, clean `#F6F1EA` typography & charts)
   - `creator-led-commentary` (opinionated breakdown, rapid proof cuts, sharp turns)
   - `cinematic-conceptual` (abstract/future tech where selective photorealistic AI plates bridge gaps)
   Every beat in the brief must map to a **Beat Contract** (`spoken_line`, `viewer_takeaway`, `claim_id`, `asset_id` + `rights_status`, `visual_purpose`—including explicit `typography_or_data` when no image is needed—`camera_motion`, `caption_mode`, `audio_state` + `sfx` or `null`, and `transition_reason`).

2. **Primary-Source Research & Adaptive Media Sourcing (NO Forced Clip Quotas):**
   - Always trace claims to primary sources (official blogs, papers, GitHub repos, press kits, official demos). **NEVER** embed a third-party commentary YouTuber's face, voice, or edited video.
   - **Story-dependent clip share (0–6 clips, no universal minimum):** Use official video demos only when they genuinely prove the beat. A data or research story may use `0–2` clips and lean on crisp cropped evidence/diagrams instead of padding irrelevant B-roll.
   - **Mandatory Rights Status per Asset:** Short duration, muting, cropping, or deleting source files after render does **not** automatically guarantee permission or fair use. Log `rights_status` for every asset (`press_kit_permitted`, `open_license_mit_cc`, `original_capture`, `permission_verified`, or `editorial_screenshot_fallback`) and default to original captures, press kits, licensed media, or custom labelled diagrams whenever rights are uncertain.
   - **Selective Photorealistic AI Fallback (`0–3` max, NEVER everywhere):** Use photorealistic AI visuals only when no real visual exists AND the beat genuinely needs one. Clean `#F6F1EA` typography/data is a first-class visual choice.

3. **Brand Visual Identity & Flexible 3-Mode Framing (`#F6F1EA`):**
   - Maintain warm editorial brand cohesion (`#F6F1EA` / `#F3ECE4` warm paper with subtle grain, charcoal `#1F1B18` ink, zero pink haze over video, zero flat sterile `#FFFFFF` flashes, zero small `980×800px` floating boxes with dead space, zero raw Three.js primitives).
   - Use **Mode A** (100% Full-Bleed Follow-Cam), **Mode B** (55/45 Edge-to-Edge Split-Stage), and **Mode C** (Full-Canvas Kinetic Editorial) **as a flexible toolkit chosen per beat**—never force an A→B→A→C sequence on every video.
   - **1-Second Mobile Proof-Fit Test:** Every screenshot or chart must communicate **one fact or UI detail** readable in 1 second on a phone (`390–430px` mobile width at `3×` DPR or tight crop, dark `#111111` ink, `mix-blend-mode: multiply` highlights). If an original page is too dense, recreate a clean labelled diagram without pretending it is the raw screenshot.

4. **Motivated Camera & Motion Language (NO Compulsory Effect Every 2–4s):**
   - Direct cuts, J/L cuts, and intentional stillness are valid editorial tools.
   - When moving the camera or elements (push-in, subject follow-cam pan, speed ramp, parallax, mask reveal), every move must track a focal subject, include a natural settle, and serve comprehension—never add whip-slides or pops merely to keep pixels moving.

5. **Voice Performance & Prosody Direction (Elora):**
   - Keep **Elora** (`Kokoro-82M ONNX`, `af_heart` / `af_bella` / `af_nova`) as the brand voice, but direct the **performance per sentence** (emphasis, pauses, cadence, pronunciation overrides) instead of locking a single blind `--speed 1.05` pass.
   - Render 2–3 hook/speed candidates for the first 5 seconds, listen to the full voiceover, and rewrite awkward lines before locking `word_timings.json`.

6. **Dynamic Caption Hierarchy:**
   - Use word/phrase-synced captions inside safe zones (`top >= 18.5%`, `bottom >= 24.5%`, `sides >= 9%`), matched to the editorial mode (clean subtitles for narration, bold type only for key phrases, labels anchored to objects). Never duplicate a visible hero headline or freeze 4-second ALL-CAPS blocks.

7. **Intentional Audio & Sound Contrast (NO Mandatory SFX Per Beat):**
   - Narration always leads. Use sleek modern BGM (`02_references/AUDIO_CLIPS_REFERENCE.md`; **BANNED:** `duru-ai-ep2-music.mp3`, `duru-reacts.mp3`) with clear contrast (dry hook, subtle drive, designed silence before turns, clean resolve).
   - Place SFX **only where they add focus, momentum, or meaning** (`sfx: null` is explicitly valid). Mix by perceived loudness and context (`~ -14.0 LUFS` integrated, `<= -1.0 dBTP`, `>= 80 ms` spacing between unrelated cues) rather than forcing every beat to hit a rigid fader target.

8. **Fail-Closed Gates & Evidence-Based Self-Learning:**
   - **Gate 1** validates story arc, beat contracts, claim/rights integrity, and active past-defect prevention (not arbitrary visual quotas).
   - **Gate 2** inspects a **whole-video low-res proxy + dense `1–2s` & scene-boundary contact sheet** before final render, plus full technical QC and watch of the exact final MP4 (never approving from 6–8 frames alone).
   - **Gate 3 (Critic)** reports **material, timestamped findings only** (no forced `>= 3` defect quota; `"No material defect found"` is valid) and promotes rules to `LEARNING_MEMORY.md` only when a causal root cause is repeatable and validated.

---

## Technical Baseline (Preserve — Already Proven Clean)

- **Render Stack:** HTML/CSS/SVG/GSAP + Playwright lossless PNG pipe → FFmpeg `libx264 -crf 19 -preset slow`, `1080×1920` (Shorts) / `1920×1080` (Long), `60 fps` (or `30 fps` for documentary pacing), `yuv420p` TV range + explicit BT.709 tags, `AAC 48 kHz 160k` stereo, `+faststart`, `0` unintended `freezedetect` holds.
- **Storage Cap:** Strictly `< 10 GB` (`auto_cleanup.py --keep 5` rolling 5 Shorts / 5 Videos + prune `04_projects/` to 5).
