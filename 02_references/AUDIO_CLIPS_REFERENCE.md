# Reference Audio Clips & Music DNA Guide (`02_references/AUDIO_CLIPS_REFERENCE.md`)

> **MANDATORY AUDIO REFERENCE:** Read in **Stage 0** and **Stage 1** alongside `02_references/links.txt` and `.agents/skills/reference-dna-extractor/SKILL.md`.
>
> **Core Rule:** Extract the **music vibe, tempo, energy shifts, ducking, and SFX timing** directly by listening to the YouTube reference Shorts (`@vaibhavsisinty/shorts`, `@VarunMayya/shorts`) — then execute that exact sonic feel using our **royalty-free local library** below (`02_references/audio_library/`). **NEVER** rip or re-upload copyrighted audio from a reference YouTube Short.

---

## 1. Reference Channel Sonic Blueprint (What to Match)
When analyzing reference Shorts in Stage 1 (`reference-dna-extractor`), log these 4 sonic elements before choosing tracks:
1. **Adaptive Story-Matched BGM (Not Sleepy Generic Lo-Fi):** Match the exact modern creator energy of `@vaibhavsisinty/shorts` & `@VarunMayya/shorts` — music must **adapt** to what Elora is saying (subtle curiosity/tension pulse in the hook → crisp rhythmic drive during proof/demos → clean drop/cut on the twist → warm lift on the payoff).
2. **Clearly Audible Effects Sounds (SFX) Paired to Every Visual Effect (`-14 dB` to `-19 dB` — TOP PRIORITY):** Top reference Shorts feel punchy and alive because viewers clearly **see** a motion effect AND **hear** its crisp sound effect on phone speakers. **NEVER** bury SFX at `-25 dB` to `-28 dB` or rely on whisper-quiet `*-soft.wav` files under `-14 LUFS` voice + BGM.
   - **Transitions / Whip & Slide Cuts (`-15 dB` to `-17 dB`):** Crisp `whoosh-fast-medium`, `swipe-fast-firm`, or `move-zoom-in` synced to every major scene transition.
   - **Card / Stat / Visual Pop-Ins (`-15 dB` to `-17 dB`):** Punchy `zip-in-medium`, `pop-medium-in`, `pop-large-in`, or `impact-medium-firm` when cards, stats, or screenshots spring onto screen.
   - **Counter Rolls / Rapid Ticks (`-17 dB` to `-19 dB`):** Crisp `impact-light-hard`, `click-tap-firm`, or `click-button-firm` synced to animated number counters and scrolling lists.
   - **Highlighter Marker Sweeps (`-16 dB` to `-18 dB`):** Audible `writing-highlighter` synced exactly when a pastel highlight bar draws across a quote or line.
3. **Hero Beat Drops & Twist Accents (`-14 dB` to `-16 dB`):** Use `reverse-whoosh-short-strong` → `bass-808-short` or `bass-sub-drop-short` on major reveals, twists, and final payoffs so the beat actually lands.
4. **Sync-Point Subtraction & Silence Beat:** Always subtract each SFX's `sync` offset from `sfx_catalogue.md` (`start_time = visual_peak_time - sync_offset`) so the sound peak hits the exact visual frame. Drop the BGM bed cleanly (`0.25–0.35s`) before the twist, paired with a crisp visual punch.

---

## 2. Local Royalty-Free BGM Catalog (`02_references/audio_library/bgm/`)
Match the extracted Stage 1 reference mood directly to these verified local tracks (and automate volume/EQ/energy shifts across beats so the track adapts to Elora's delivery):

| Reference Vibe / Reel Mood | Recommended Local BGM Track (`02_references/audio_library/bgm/`) | Best Use Case | Suggested Bed Level (Sidechained) |
|---|---|---|---|
| **Crisp Modern Tech / Smart Pulse** *(Default for AI news, tools & demos)* | `duru-bed-rhythm-perspective.mp3`, `duru-bed-brainmap-leftpanel.mp3`, `duru-bed-colorkit-template.mp3` *(**BANNED:** `duru-ai-ep2-music.mp3` — cheesy/cartoonish synth)* | Product launches, AI agent benchmarks, security & company breakdowns | `-23 dB` to `-21 dB` |
| **Dynamic / High-Momentum Narrative** *(Rivalry, startup vs. big tech)* | `duru-bed-frame-gap.mp3`, `duru-bed-tspin-fake.mp3`, `duru-bed-galaxy-spin.mp3` | Competitive showdowns, fast chronological reveals | `-22 dB` to `-20 dB` |
| **Warm Editorial Lo-Fi** *(Use ONLY for calm/emotional medical or human stories)* | `duru-roomscene-lofi.mp3`, `duru-zoneout-01-melty-afternoon.mp3`, `duru-zoneout-11-warm-milk-nocturne.mp3` | Thoughtful human-impact closers or calm explainers | `-24 dB` to `-22 dB` |
| **Playful / Lighthearted Groove** *(Avoid on serious tech news)* | `duru-bed-bgm-free.mp3`, `duru-zoneout-06-sleepy-bossa.mp3` *(**BANNED:** `duru-reacts.mp3` & `duru-ai-ep2-music.mp3`)* | Lighthearted fun demos only | `-23 dB` to `-21 dB` |

---

## 3. Crisp Audible SFX Kit (`02_references/audio_library/sfx/` — Verified Local Files)
Full index lives in `02_references/audio_library/sfx_catalogue.md` and `sfx_index.json`. **BANNED:** Mixing SFX below `-22 dB` or using faint `click-hover-soft` / `swish-soft` as primary effects. Use these verified crisp files with exact `sync` offset alignment (`start = hit_time - sync`):

| Visual Effect / Moment | Verified Crisp SFX (`sfx_catalogue.md`) | Sync Offset | Target Mix Level |
|---|---|---|---|
| **Whip / Slide / Scene Transition** | `whoosh-fast-medium`, `whoosh-fast-hard`, `swipe-fast-firm`, `swipe-medium-firm` | `0.096s` / `0.092s` / `0.000s` | **`-15 dB` to `-17 dB`** |
| **Zoom-In / Zoom-Out Punch** | `move-zoom-in`, `move-zoom-out`, `swish-medium` | `0.489s` / `0.000s` / `0.076s` | **`-15 dB` to `-17 dB`** |
| **Spring Card / Stat / Screenshot Pop** | `zip-in-medium`, `zip-in-hard`, `pop-medium-in`, `pop-large-in`, `impact-medium-firm` | `0.233s` / `0.188s` / `0.011s` / `0.012s` | **`-15 dB` to `-17 dB`** |
| **Counter Roll / List Tick / Tap** | `impact-light-hard`, `click-tap-firm`, `click-button-firm`, `click-latch-firm` | `0.010s` / `0.009s` / `0.021s` | **`-17 dB` to `-19 dB`** |
| **Highlighter Pen Draw / Marker Sweep** | `writing-highlighter`, `writing-marker-draw`, `writing-marker-tick` | `0.000s` / `0.000s` / `0.150s` | **`-16 dB` to `-18 dB`** |
| **Snap Cut / Instant Switch** | `click-snap-firm`, `click-toggle-on-firm`, `appear-flip-quick` | `0.015s` / `0.025s` / `0.155s` | **`-15 dB` to `-17 dB`** |
| **Twist Build → Drop / Big Payoff** | `reverse-whoosh-short-strong` (or `riser-1s-soft`) → `bass-808-short` / `bass-sub-drop-short` | `0.340s` / `0.982s` → `0.011s` / `0.021s` | **`-14 dB` to `-16 dB`** |

---

## 4. Audio Mix & Loudness Targets
- **Voice Lead:** **Elora** (`py -3.11 .agents/skills/music/scripts/tts_kokoro.py --voice af_heart --speed 1.05`) always dominates cleanly above BGM.
- **3 Audio States Required:** (1) Hook state → (2) Development state → (3) Payoff / twist state (including at least 1 quiet/near-dry moment or `0.25–0.35s` silence beat).
- **Delivery Spec:** `~ -14.0 LUFS` integrated, true peak `<= -1.0 dBTP`, `AAC 48 kHz stereo`.

---

## 5. Self-Improving Audio Log (Updated After Every Stage 5–6 Audit)
> After each finished reel, log what reference music vibe was matched, which local track/SFX worked best, and what to improve next time.

| Date & Reel | Reference Audio Vibe Observed | Local BGM & SFX Used | Stage 5 Audit Verdict & Upgrade for Next Reel |
|---|---|---|---|
| `2026-12-18` Video 05: Meta Brain Perception Decoder | Dry editorial hook (`0–4.65s`) → calm lo-fi development pulse → `0.30s` silence beat before reality check (`@vaibhavsisinty` / `@VarunMayya` pacing) | `duru-roomscene-lofi.mp3` (`start: 4.65s`, `-24.0 dB` sidechained) + 5 soft SFX (`appear-materialise.wav`, `swish-soft.wav` ×2, `click-hover-soft.wav`, `click-latch-soft.wav`) | **PASS (`-14.0 LUFS`, `-1.1 dBTP`, `-91 dB` silence dip), but BGM felt slightly mellow & lacked counter/scroll micro-SFX.** |
| `2026-12-18` Video 06 (Export #05): GPT-6.3 Astra Wildest Experiments | User + forensic audit flagged **missing effects & inaudible SFX** + quirky BGM | `duru-reacts.mp3` (`-22.5 dB`) + soft SFX buried at **`-22.5` to `-26.5 dB`** (`click-hover-soft`, `swish-soft`, `pop-small-in`) | **FAIL ON EFFECTS & SFX (TOP PRIORITY FIX):** Soft SFX at `-26 dB` were completely buried under voice & BGM, and shots used flat fades instead of punchy visual effects. Switch to sleek modern pulse (`duru-bed-rhythm-perspective.mp3`) + crisp SFX at **`-14 dB` to `-19 dB`** with exact `sync` alignment. |
| `2026-12-18` Video 06 (Export #06): Gemini Helium Speed & Cost Shock | High-energy creator tech pulse (`@vaibhavsisinty` `3kBpX1WSlls` `-14.4 LUFS`, `@VarunMayya` `kq3iwpaVQY0` `-16.7 LUFS`) | `duru-bed-rhythm-perspective.mp3` (`start: 5.290s`, `-22.0 dB` sidechained) + `27` crisp SFX (`-14.5` to `-17.5 dB`: `pop-large-in`, `whoosh-fast-medium`, `swipe-fast-firm`, `zip-in-medium`, `move-zoom-in`, `impact-medium-firm`, `data-countup`/`number-land`, `reverse-whoosh-short-strong` → `bass-808-short` / `bass-sub-drop-short`, `writing-highlighter` ×7) | **PASS (`-14.0 LUFS`, `-1.2 dBFS` TP, `0.356s` silence dip `27.038–27.394s`), with 2 polish upgrades for Video 07:** SFX finally cut through clearly (`-1.2` to `-3.4 dBFS` peaks), **but** `writing-highlighter.wav` repeated `7×` (including `0.90s` over hook speech) and 2 SFX pairs collided within `10–12 ms` (`39.838s`/`39.850s` and `40.351s`/`40.361s`). Next reel: rotate `writing-highlighter`/`writing-marker-draw`/`writing-marker-tick` (max `3×`) and enforce `>= 80 ms` spacing between non-paired SFX. |
| `2026-12-18` Video 07 (Export #07): Gemini Helium 5 Wildest Demos | Crisp creator tech pulse (`@vaibhavsisinty` `3kBpX1WSlls` `-14.4 LUFS`, `@VarunMayya` `kq3iwpaVQY0` `-16.7 LUFS`) | `duru-bed-brainmap-leftpanel.mp3` (`start: 5.942s`, `-22.0 dB` sidechained) + `23` crisp synced SFX (`-14.5` to `-17.5 dB`, `>= 0.813s` spacing, `writing-highlighter` ×2, `writing-marker-tick` ×1, `data-countup` ×3, `data-number-land` ×3, `click-snap-firm` ×3, `reverse-whoosh-short-strong` → `bass-808-short` / `bass-sub-drop-short`) | **PASS — BEST AUDIO MIX YET (`-14.0 LUFS` / `-14.1 LUFS` check.py, `-1.2 dBTP`, `0.341s` silence dip `29.272–29.613s`, `0` SFX collisions, `writing-highlighter` capped at `2×`).** Only visual timing note: the `29.263s` silence-dip zoom-punch scaled `.stat-kicker` onto the `#4` caption pill (`f_29_40.png`). Keep this exact audio recipe & spacing discipline for Video 08. |
| `2026-12-19` Video 08 (Export #08): Why Gemini Helium Runs Google's New Agent | Crisp creator tech pulse (`duru-ai-ep2-music.mp3` rotated from Video 07) | `duru-ai-ep2-music.mp3` (`start: 7.297s`, `-22.0 dB` sidechained) + `20` crisp synced SFX (`-14.5` to `-17.5 dB`: `pop-large-in`, `impact-medium-firm`, `data-number-land` ×3, `whoosh-fast-medium` ×3, `zip-in-medium`, `swipe-fast-firm`, `click-snap-firm` ×2, `move-zoom-in`, `reverse-whoosh-short-strong` → `bass-808-short` / `bass-sub-drop-short`, `data-bar-grow`, `data-countup-medium`, `writing-marker-tick` ×1, `writing-highlighter` ×1) | **PASS (`-14.0 LUFS`, `-1.1 dBTP`, `LRA: 2.0 LU`, `0.315s` silence dip `25.116–25.432s`, marker SFX capped at `2×`).** Visual sync fix for Video 09: `data-bar-grow` fired at `26.654s` (`1.25s` after the `25.402s` `808` drop), leaving the Gray Swan chart empty for over a second during audio peak. Start bar-grow visual + SFX within `0.15s` of the reveal drop. |
| `2026-12-19` Video 08 **v2 Rebuild** (3-Mode True 9:16): Why Gemini Helium Runs Google's New Agent | Sleek modern editorial pulse (banned `duru-ai-ep2-music.mp3` removed!) | **`duru-bed-rhythm-perspective.mp3`** (`start: 7.297s`, `-22.0 dB` sidechained) + `20` crisp synced SFX (`-14.5` to `-17.5 dB`, **`data-bar-grow.wav` pulled to `25.600s`** = `0.198s` after `bass-808-short.wav` at `25.402s`, marker SFX capped at `2×`) | **PASS — GOLD-STANDARD SYNC (`-14.0 LUFS`, `-1.2 dBTP`, `LRA: 2.0 LU`, `0.323s` silence dip `25.109–25.432s`, `0` freeze holds).** Replacing cheesy `duru-ai-ep2-music.mp3` with `duru-bed-rhythm-perspective.mp3` and triggering `data-bar-grow` at `25.600s` eliminated the empty-chart stall and nailed the `@vaibhavsisinty` / `@VarunMayya` tech-editorial groove. Keep this exact BGM + drop-sync formula for Video 09. |
