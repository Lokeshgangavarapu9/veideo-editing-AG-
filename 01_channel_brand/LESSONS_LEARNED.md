# AI Video Studio — Lessons Learned & Self-Improvement Ledger

> **Current policy override (2026-12-18):** `00_PRODUCTION_SYSTEM/MASTER_PRODUCTION_STANDARD.md`, `APPROVAL_GATES.md`, and `QUALITY_GATE.md` take priority over every older rule and post-mortem in this file. The earlier “always include BGM + punchy SFX,” fixed cyan/amber UI, silence-dip, and 2–3 second-reset conventions are retired as defaults. Use music, SFX, transitions, 3D and AI imagery only where the approved story requires them. The new default is real-media-first professional creator editorial.

> **Mandatory Pre-Flight Rule:** Antigravity MUST read the **Active "Never Repeat" Rules** below before planning or rendering any new Short or Long-Form Video. Updated automatically by `.agents/skills/learn/SKILL.md` after every video.

---

## Legacy "Never Repeat" Rules (Technical History Only)

> These rules document historical fixes. They are not a creative brief. When a legacy rule conflicts with the current policy override, the current policy wins.

1. **Always include real BGM + punchy SFX:** Never ship a video with only a faint synthesized sub-pulse or bare voiceover. Always use `.agents/skills/music/SKILL.md`, real CC0 tracks from `02_references/audio_library/bgm/`, categorized SFX from `02_references/audio_library/sfx/`, and `mix_audio.py` sidechain auto-ducking (`-17` to `-21 dB` under speech).
2. **Enforce strict `yuv420p` TV color range + BT.709 tags:** When piping JPEG frames from Playwright into FFmpeg (`image2pipe`), always add `-vf "scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p" -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709` so output is never tagged `yuvj420p` or `bt470bg` (prevents dark `#0B0F17` backgrounds from shifting on Instagram/Facebook).
3. **Read every caption aloud against the voiceover:** Never compress a caption into awkward grammar just to fit a line (e.g., use `"WHILE YOU SLEEP?"` instead of `"TO RUN YOUR PC ASLEEP?"`).
4. **Strict dated export bundles only:** Always export to `05_exports/shorts/YYYY-MM-DD/` or `05_exports/videos/YYYY-MM-DD/` containing `<slug>.mp4`, `thumbnail.png`, and `SHORT_INFO.md` / `VIDEO_INFO.md` (with all sources and resources). Never scatter files into separate `thumbnails/` folders.
5. **Zero CPU-hanging installs/tools:** Never run `rea-video decompose` ONNX stem separation (`UVR-MDX-NET`), never install heavy multi-GB local AI models, and cap reference clips to 45–60s at 720p.
6. **Check existing MCPs before installing:** Always audit `mcp_config.json` first and reuse already-connected MCPs instead of re-downloading or duplicating them.
7. **Rolling 5-item auto-cleanup + sharp space-efficient export:** Render Shorts at **60 fps** using a **lossless PNG pipe** (`-vcodec png`, never lossy JPEG double-compression) encoded at `libx264 -crf 19 -preset slow` (sharp text & fine grain, ~25–35 MB per 45s Short), and run `auto_cleanup.py --keep 5` after every export so storage never grows beyond the 5 most recent Shorts and 5 most recent Videos.
8. **Ban raw cartoon Three.js primitives for creator/news/podcast Reels:** Never build news, tech, or interview Reels out of basic coded Three.js boxes, cylinders, spheres, or plain text cards floating in an empty void. Default to `03_style_bibles/creator-ai-hybrid.md` (**HyperFrames 60 fps + lossless PNG pipe + real media + selective full-bleed AI scenes**) with smooth Ken Burns/parallax motion, film grain, frosted-glass editorial overlays, and zero white flash resets.
9. **Zero graphic-to-text collisions:** Never let orbiting particles, bar charts, or cards cross over headlines or captions; verify clean separation across every shot on the Playwright contact sheet.
10. **Real-First Media Rule (MCPs first, Nano Banana 3 only where needed):** Do NOT generate AI images for every shot. Whenever a shot covers a real person, company, article, tweet, Reddit post, product UI, or podcast/interview, use our connected MCP tools (`chrome-devtools` for real photos & clean screenshots, `youtube` + `yt-dlp` for 3–5s real clips/frames, `wikipedia`/`reddit` for real portraits/posts) to download and animate real-time media. Use Nano Banana 3 full-bleed AI scenes ONLY for abstract, microscopic, or conceptual shots where real photos don't exist (**0–3 AI plates max per Short**), and log every real media source URL in `SHORT_INFO.md`/`VIDEO_INFO.md`.
11. **Use Kokoro-82M (ONNX) with Elora's female voice instead of flat `edge-tts`:** Always generate narration using `py -3.11 .agents/skills/music/scripts/tts_kokoro.py` (`02_references/tts_models/kokoro/kokoro-v1.0.fp16.onnx`, 54 Apache-2.0 voices; default **Elora** female voice `af_heart`, or `af_bella`/`af_nova`, at `--speed 1.05`). Never default to a male voice unless explicitly requested. Keep `edge-tts` strictly as an emergency fallback.
12. **Playwright 60 fps Video Determinism & Speed:** Never drive 10+ HTML `<video>` tags directly in Chromium headless capture (causes seek stalls and ~4s/frame `backdrop-filter` / SVG `feTurbulence` software slowdown). Pre-extract short clip JPEG sequences (`assets/clips/seq/`) for `<img>` + `await img.decode()`, replace `backdrop-filter`/`mix-blend-mode` with crisp semi-opaque obsidian overlays + static `grain.png`, and render via isolated per-worker local HTTP servers + GPU CDP `Page.captureScreenshot(format="png", optimizeForSpeed=True)` (cleaning temp sequences immediately after render).

---

## Video Post-Mortems

### 2026-12-17 — Reel #01: "AI Just Stopped Waiting For Your Prompt" (`short`, `facts-3d`)
- **What Worked (Keep):**
  - Clean `1080x1920`, `30 fps`, exact `45.00s` (1,350 frames) render piped directly from Playwright into FFmpeg with zero temp-frame disk bloat.
  - Zero black frames and zero frozen segments across all 18 camera shots.
  - Exact `0.43s` silence dip (`30.44s–30.87s`) landed right before the twist; safe zones (`top 18.5%`, `bottom 24.5%`, `9%` sides) protected captions cleanly.
- **Mistakes Found:**
  1. **Missing real BGM & noticeable SFX:** Audio relied on a quiet synthesized sub-pulse instead of a real music bed and punchy transition/twist SFX.
  2. **Pixel format tagged `yuvj420p`:** Piping MJPEG into FFmpeg produced full-range `yuvj420p` instead of standard `yuv420p` TV range.
  3. **One compressed caption (`36.85s`):** `"TO RUN YOUR PC ASLEEP?"` read slightly awkwardly compared to `"WHILE YOU SLEEP"`.
  4. **Unbundled export layout:** Video, thumbnail, and `PUBLISH_KIT.md` were saved in three different folders.
- **Permanent Fixes Applied:**
  - Created `.agents/skills/music/SKILL.md` + `scripts/mix_audio.py` and stocked `02_references/audio_library/` with 43 CC0 BGM tracks + 701 CC0 SFX.
  - Migrated `05_exports/` to `shorts/YYYY-MM-DD/` and `videos/YYYY-MM-DD/` bundles with `SHORT_INFO.md` / `VIDEO_INFO.md`.
  - Added strict `yuv420p` TV-range filter and natural-caption rules above for all future renders.

### 2026-12-18 — Reel #02: "Anthropic's $100M Bombshell: Genome Gazing (Dario Amodei)" (`short`, `facts-3d`)
- **What Worked (Keep):**
  - **Swarm + Playwright QA loop caught 3D-vs-HUD overlaps early:** `qa-tester` flagged Shot 5 (`10.80s`), Shot 9 (`21.60s`), and Shot 12 (`29.20s`) 3D props colliding with `#hud-badge` / `#caption-box`; `visual-builder` scaled them down (`0.74x`, `0.58x`, `0.62x`) and re-verified zero overlaps before rendering.
  - **Clause-pause VO alignment:** Detecting internal `< -38 dB` pauses inside `edge-tts` WAVs gave exact millisecond phrase boundaries (`Shot 16: FORCES A 14-DAY`, `Shot 17: CONTROL ROD DELAY`).
  - **Space-efficient CRF 22 slow + `yuv420p` TV range:** `20.5 MB` (`19.55 MB` MiB) vs `30.9 MB` on Reel #01 (~34% smaller), with `0` black frames, `0` frozen segments, `-14.0 LUFS`, and `-1.2 dBFS` True Peak.
- **Mistakes Found:**
  1. **`mix_audio.py` single-pass `loudnorm` + `alimiter` auto-makeup (`level=true` default):** Initial mix hit `-12.7 LUFS` / `0.0 dBFS` True Peak and only muted BGM (not SFX tails) during `silence_dip`.
  2. **Un-tagged BT.709 color metadata on HD pipe:** `ffmpeg-skill check.py` flagged `colour: WARN (bt470bg matrix, primaries/transfer untagged)` because `scale=in_range=full:out_range=tv` lacked `out_color_matrix=bt709` and `-colorspace/-color_primaries/-color_trc bt709`.
  3. **Thumbnail text slightly kissed the sphere halo in draft 1:** `.header` at `top: 448px` overlapped the upper vault-sphere glow; raised to `top: 424px` (`90px` title) inside the `1:1` center-safe square.
  4. **User Visual Review — Artificial/Cartoon 3D Look & Choppy Motion:** Relying on raw Three.js primitives (plastic cylinders, floating spheres, plain black name boxes for Cleo Abram/Dario Amodei, shrunk AI images in boxes) + 30 fps lossy JPEG pipe looked artificial compared to `@VarunMayya` / `@manavgolecha` creator style, and opening spheres/bars overlapped `"GENOME GAZING"` / `"A $100 MILLION BOMBSHELL"` at `0:00–0:01`.
- **Permanent Fixes Applied:**
  - Patched `.agents/skills/music/scripts/mix_audio.py` to run **two-pass linear `loudnorm`**, `alimiter=limit=0.87:attack=3:release=50:level=false`, and full-bus `silence_dip` muting (`-79.61 dBFS` RMS verified).
  - Updated Rule #2 in `LESSONS_LEARNED.md`, `render_video.py`, and `.agents/skills/video-studio-director/SKILL.md` to enforce `out_color_matrix=bt709` + explicit `-colorspace bt709 -color_primaries bt709 -color_trc bt709` on all future HD encodes.
  - Created `03_style_bibles/creator-ai-hybrid.md` as the new default playbook (HyperFrames 60 fps + lossless PNG pipe + `crf 19` + 8–12 full-bleed photorealistic Nano Banana 3 scenes + real 3–5s source clips via `yt-dlp`/`ffmpeg-skill`), redirected `ai-news-facts.md`, and added Active Rules #8 and #9 above.

### 2026-12-18_02 — Reel #03: "xQc's 'Rage Coding' & 53-Agent AI Swarms" (`short`, `creator-ai-hybrid`)
- **What Worked (Keep):**
  - **100% Real-First Media + 3 Selective Nano Banana Plates:** Captured clean `chrome-devtools` screenshots (Gizmodo, Economic Times), pulled real moving clips via `yt-dlp` (`sOTJA_XfWUA`, `I_DQY3v5Hfo`: Roblox Studio, `53 agents working`, Tibo `@thsottiaux` 128-subagent tweet, Astra Live wall, floor roll, `"How to escape my owner?"`), and used only 3 Nano Banana 3 9:16 plates.
  - **Kokoro-82M (`am_michael`, `1.06x`) + Fresh BGM (`hyak-ep1-rhythm.mp3`) + Clause-Pause Sync:** Hit `-14.1 LUFS`, `-1.1 dBTP`, `-180 dB` digital silence dip (`33.72s–33.94s`), `0` black frames, `0` frozen segments, `22.5 MB` (`60 fps`, `1080x1920`, `yuv420p` TV + `bt709`).
- **Mistakes Found & Caught During Build:**
  1. **Python 3.14 vs `cp311` Kokoro `pylibs`:** `python` defaulted to 3.14 while `pylibs` contains `cp311` wheels — fixed by invoking `py -3.11`.
  2. **Chromium `<video>` seek stalls + `backdrop-filter`/SwiftShader bottleneck (`2.9–4.4s/frame`):** Early QA flagged `Shot 3` (`mean_diff=0.33`) when Chromium `<video>` lagged and `backdrop-filter` + SVG `feTurbulence` slowed PNG screenshots; also 6 workers hitting 1 shared `http.server` port caused a 30s timeout.
  3. **Slight clip-window drift on `clip_tibo_tweet.mp4` (`3.5s` vs `9.5s`) and `clip_roblox` full-bleed background:** Caught on QA contact sheet #1 (`S01` yellow subtitle bleed & `S09` Berman framing) and fixed before final render.
- **Permanent Fixes Applied:**
  - Added Active Rule #12 above (pre-extracted 60 fps JPEG sequences + `img.decode()`, static `grain.png`, no `backdrop-filter`/`mix-blend-mode`, and isolated per-worker HTTP servers + CDP `optimizeForSpeed` PNG capture, achieving ~11.8 min total for 2,910 lossless 60 fps frames).

### 2026-12-18_03 — Reel #04: "Uncensored Abliterated AI Explained" (`short`, `creator-ai-hybrid`)
- **What Worked (Keep):**
  - **Rule #12 Pipeline Stability:** Pre-extracted 60 fps JPEG sequences (`clip_hook`, `clip_policy`, `clip_adb`, `clip_legal`), static `grain.png`, and 4 isolated HTTP server Playwright workers produced zero frozen frames (`mean_rgb_diff=68.10..125.98`), `0` black frames, and `18/18` safe-zone PASS on the first QA pass.
  - **Real-First Multi-Source Grounding:** Combined Vaibhav's video clips (`roVkl8UGkEI`) + `stayingahead.com/uncensored-ai-playbook` + live `huggingface.co/models?search=abliterated` (`10,579` checkpoints) + `arxiv.org/abs/2406.11717` + `lmstudio.ai` + 3 selective Nano Banana 3 plates.
  - **Audio Calibration:** Kokoro-82M `am_michael` (`1.06x`) + fresh BGM (`duru-ai-ep2-music.mp3`) hit `-14.1 LUFS`, `-1.1 dBTP`, with a crisp `0.30s` pre-twist silence dip (`38.096s–38.396s`).
- **Friction Observed:**
  - **Bot-gate on rapid second `yt-dlp` call + `python` vs `py -3.11` venv difference:** `python` lacked `numpy` for inline numpy helpers, while `py -3.11` is required for Kokoro (`cp311`). Solved grain generation cleanly via pure `PIL.Image` + `random` and sliced all 4 real scenes directly from the already-downloaded bounded 55s stream clip (`vaibhav_0_55.mp4`).
  - **3,237-frame headless screenshot + CPU `libx264 -preset slow` wall-clock:** Total render time on 4 workers reached ~74 min (`~16.9 MB`). Keeping lossless chunks fast on local temp and considering `-preset medium` if faster turnaround is requested remains an option, though `-preset slow` kept file size compact at `16.9 MB` with `crf 19`.

### 2026-12-18_04 — Video 05 (Loop Run #1): "Meta's Brain Perception Decoder" (`short`, `Elora af_heart`, warm paper full-screen)
- **What Worked (Keep):**
  - **Warm Skin-Cream / Blush-Pink / Peach Drifting Canvas + `mix-blend-mode: multiply`:** Putting `mix-blend-mode: multiply` directly on un-isolated root `.full-scene` containers (without intermediate `will-change` wrappers) and white-normalizing (`RGB >= 238 -> 255`) source figures blended `@JeanRemiKing` X post, Careil et al. (2026) paper crops, and `plate_01_mri_clean.png` organically into the floating pastel backdrop in `5m 12s` total (`14.9 MB`, `3,192` frames @ `60 fps`).
  - **Gate 1 + Gate 2 Self-Correction:** Gate 1 caught Kokoro pronunciation (`"Jean-Rémi"` → `"Meta FAIR's neuroscience team"` while keeping `@JeanRemiKing` on screen); Gate 2 visual inspection caught parent stacking-context isolation, horizontal zoom clipping, and multi-column header bleed (`"d   Langu"`), fixing all 5 before full render.
  - **Delayed BGM Entry (`mix_audio.py` `bgm.start`):** Added optional `start` offset to `mix_audio.py` so Elora (`af_heart @ 1.05x`) led dry on `0–4.65s`, transitioning cleanly into `duru-roomscene-lofi.mp3` (`-24.0 dB` ducked), hitting `-14.0 LUFS`, `-1.1 dBTP`, and `-91.0 dB` silence dip (`39.34s–39.64s`).
- **Mistakes Caught & Promoted to `LEARNING_MEMORY.md`:**
  - Never isolate `mix-blend-mode: multiply` inside intermediate `will-change` wrappers, and always inspect tight single-column figure crops via `read_file` before final HTML build.

---

### Video 06 (`2026-12-18`): GPT-6.3 Astra's Wildest Real-World Experiments
- **Export:** `05_exports/shorts/2026-12-18_05/2026-12-18-gpt-6-3-astra-wildest-experiments.mp4` (`51.15s`, `1080x1920`, `60 fps`, `-14.1 LUFS`, `-1.2 dBTP`, `0` failed checks, `0` black/freeze frames)
- **What Worked:** Warm editorial paper (`#F7EDE2` / `#FCEEE8` + `paper_grain.png`) with root `mix-blend-mode: multiply` over unwatermarked primary X posts, dynamic 2–4 word Pro Captions with pastel word-pill highlights, adaptive groove (`duru-reacts.mp3`) + tactile counter micro-ticks (`click-hover-soft.wav`), and balanced inclusion of `@HumanHarlan`'s cup-geometry skepticism reply.
- **Verification Note:** Validated the `0.312s` silence dip (`36.384s–36.696s`) reliably using FFmpeg `silencedetect` and input-seeking `-ss` before `-i`. In Video 07, add explicit `-color_primaries bt709 -color_trc bt709` check alongside `out_color_matrix=bt709` and pad wide CAD diagrams inside the inner `6%` side safe margin.

### Video 06 (`2026-12-18_06`): Google Just Replaced Gemini Hydrogen After 5 Weeks — Meet Gemini Helium
- **Export:** `05_exports/shorts/2026-12-18_06/2026-12-18-gemini-helium-speed-cost-shock.mp4` (`44.300s`, `1080×1920`, `60 fps`, `13.6 MB`, `-14.0 LUFS` / `-14.1 LUFS` check.py, `-1.2 dBFS` TP, `0` failed checks)
- **What Worked (Keep):**
  - **Crisp Audible SFX + Adaptive BGM:** `duru-bed-rhythm-perspective.mp3` (`start: 5.290s`, `-22.0 dB` sidechained), verified `0.356s` silence dip (`27.038–27.394s`), and `27` `-14.5` to `-17.5 dB` SFX cues (`pop-large-in`, `whoosh-fast-medium`, `swipe-fast-firm`, `bass-808-short`, `data-countup`) cut through clearly on the waveform.
  - **Warm Floating Canvas + Elora `af_heart` (`1.05x`) + Pro Word-Synced Captions:** Seamless root `.multiply-scene` integration over `#F7EDE2 → #FCEEE8 → #FAF0E6` with zero caption safe-zone violations and 100% primary-source grounding (`blog.google`, DeepMind evals, official `Parking Bench` `mMWs1oEBRTE`).
- **Mistakes Caught by Independent Critic (`reel-critic-agent`):**
  1. **Misaligned Highlighters (`31.80–35.19s` & `36.80–40.37s`):** `#hl-gw` (`top: 81.8%`) highlighted `Terminal-Bench Science` (`61.0%` / `52.9%`) instead of `GraphWalks` (`86.8%` / `58.5%`) two rows up; `#hl-arena-t` clipped `"and at"` and `#hl-arena-c` (`width: 25.5%`) cut off on `"median cost ($1."` before `$1.25 vs. $2.42`.
  2. **Parking Bench Desktop Sidebar + Clip/End-Card Freezes (`21.28–27.03s` & `41.00–44.30s`):** Right 30% of `s4` showed an illegible desktop trace sidebar, `* 38` fps sequence stepping + source pauses triggered **5 `freezedetect` holds (`3.73s` frozen)** in `22.45–26.58s`, and `#s6b` froze for **4 holds (`3.16s+`)** while ghosted `evals_table_clean.png` collided behind the end-card kicker.
  3. **Tiny Desktop-Width Paragraphs & Sparse Chart Framing (`5.34–21.28s`, `35.19–40.37s`):** Full `944px` paragraphs (`12–16` words/line) left 55% blank canvas and `swe_sweep_clean.png` compressed lines into the `$0–$20` corner; `5.34–13.11s` held a single screenshot for `7.77s`.
  4. **SFX Repetition & Overlap:** `writing-highlighter.wav` fired `7×` (including `0.90s` over hook speech) and two SFX pairs collided `10–12 ms` apart (`39.84s` & `40.35s`).
- **Fixes Enforced for Video 07 (`LEARNING_MEMORY.md`):** Require full-res (`>= 540px`) visual inspection of every highlighted shot + `freezedetect=n=-60dB:d=0.4` gate before export; crop desktop UI sidebars and zoom paragraphs (`1.35×–1.65×`) to mobile-readable size; rotate marker SFX (`<= 3×`) with `>= 80 ms` spacing; run `auto_cleanup.py --keep 5` (`04_projects/` and `05_exports/shorts/` currently have `7` folders).

### Video 07 (`2026-12-18_07`): 5 Insane Things Google Just Built With Gemini Helium
- **Export:** `05_exports/shorts/2026-12-18_07/2026-12-18-gemini-helium-5-wildest-demos.mp4` (`47.850s`, `1080×1920`, `60 fps`, `17.5 MB`, `-14.0 LUFS` / `-14.1 LUFS` check.py, `-1.2 dBTP`, `0` failed checks, `1 WARN` no SRT track, `0` black frames)
- **What Worked (Keep):**
  - **Best Audio Mix Yet:** `duru-bed-brainmap-leftpanel.mp3` (`start: 5.942s`, `-22.0 dB` sidechained), `23` crisp synced SFX (`-14.5` to `-17.5 dB`, smallest gap `0.813s` — `0` collisions!), `writing-highlighter.wav` reduced from `7×` → `2×`, and exact `0.341s` silence dip (`29.272–29.613s`).
  - **Strong Multi-Clip Official Sourcing & Animated Close:** All 5 demos sourced directly from Google's official launch clips (`0` third-party commentary YouTubers), plus animated `#1–#5` checklist end card (`43.408–47.850s`) eliminated the previous Video 06 end-card freeze holds.
  - **Warm Floating Editorial Canvas + Elora `af_heart` (`1.05x`) + Dynamic Pro Captions:** Cohesive blush/peach/sky warmth and clean 2–4 word word-pill pacing.
- **Mistakes Caught by Independent Critic (`reel-critic-agent`):**
  1. **Hat Study `% CLIP_FRAMES` Loop Reset → Blank `"Working..."` UI + `0.433s` Freeze (`40.95–43.41s`, `freezedetect: 41.25–41.683s`):** `offset=82` wrapped modulo `180` back to frame `0001` at `40.95s`, showing a nearly empty white agent screen (`f_41_50.png`) right during *"stopped wearing hats."*
  2. **Baked-In YouTube Subtitles & Missing Walking-Robot Payoff (`0.00–15.26s` & `thumbnail.png`):** Reusing one `dino` clip left `"We printed every part,"` / `"and started assembling it by hand!"` captions and corner pills visible beneath our Pro Captions, and **never showed the finished robot walking** despite the hook claim.
  3. **Balloon Arcade Dark Code Editor Bleed & Slides Rail Leak (`23.53–29.26s`, `32.50–36.50s`):** CSS `scale()` from `center center` failed to crop out the dark `<svg>` IDE pane covering the right ~30% of `#s4` (`f_24_80.png`, `f_27_60.png`), and the left Slides thumbnail rail leaked into `#s5` (`f_33_80.png`).
  4. **Silence-Dip Zoom Collision (`29.263–29.563s`):** `tl.set('#s5', { scale: 1.15 })` pushed `"ZERO"` under the coral **`#4`** caption pill (`f_29_40.png`).
- **Fixes Enforced for Video 08 (`LEARNING_MEMORY.md`):** Clamp frame indices (never wrap back to loading frames), physically `crop=` baked-in subtitles/sidebars/rails in FFmpeg before sequence extraction, show the actual payoff footage in the hook, inspect peak-scale transition frames for caption clearance, and run `auto_cleanup.py --keep 5` (`6` folders currently in `04_projects/` & `05_exports/shorts/`).

### Video 08 (`2026-12-19`): Why Gemini Helium Runs Google's New Agent (Beat 98.7% of Hack Attacks)
- **Export:** `05_exports/shorts/2026-12-19/2026-12-19-gemini-helium-agent-security.mp4` (`45.000s`, `1080×1920`, `60 fps`, `9.7 MB` / `1,816 kb/s`, `-14.0 LUFS`, `-1.1 dBTP`, `LRA: 2.0 LU`, `0` failed checks, `1 WARN` no SRT track, `0` black frames)
- **What Worked (Keep):**
  - **Clean Audio & Fixed Transition Scale:** Rotated `duru-ai-ep2-music.mp3` (`start: 7.297s`, `-22.0 dB` sidechained) + `20` crisp SFX (`-14.5` to `-17.5 dB`, marker SFX capped at `2×`), exact `0.315s` silence dip (`25.116–25.432s`), `0` caption collisions (`scale: 1.06` cap fixed Video 07's `#4` overlap), and `0` end-card freeze holds (`39.77–45.00s`).
  - **100% Primary-Source Grounding + Frame Clamping:** Clamped `setClipClamped()` completely eliminated Video 07's `% CLIP_FRAMES` wrap-back to loading frames.
- **Mistakes Caught by Independent Critic (`reel-critic-agent`):**
  1. **7 `freezedetect` Holds (`3.40s` Total Frozen — Regression from Video 07):** `4.40–4.85s (0.45s)`, `25.90–26.63s (0.73s)` (all 3 Gray Swan bars completely empty `scaleX(0)` for `1.15s` after the `808` drop!), `28.23–28.68s (0.45s)`, `28.68–29.17s (0.48s)`, `32.52–32.98s (0.47s)`, `38.45–38.85s (0.40s)`, `39.12–39.57s (0.45s)` — `y: -10px` over `3.8–4.5s` (`~2.2 px/s`) was too slow to defeat `freezedetect`.
  2. **Clipped Modal Overlay, Left Dark Rail & Web Arrows (`4.40–18.00s`):** `#clip-gmail` displayed a giant black modal chopped mid-word (`"i share info..."`, `"t allow   Allow"`) and clipped `"ut Your Pet"` left at `18.00s`; `#clip-pdf` leaked a thick dark vertical left rail at choppy `11 fps`; `#clip-hook` leaked a stray right-edge carousel `>` arrow and `"Gadrooned Berry Bauble 1/8"` web UI caption.
  3. **Hook/Thumbnail Visual Mismatch & White Band Leakage (`0.00–7.35s`, `19.54–25.10s`, `thumbnail.png`):** Opening a `"98.7% BLOCKED"` security Short with a Christmas tree / pink bauble (and putting a **3D duck ornament** on `thumbnail.png`) disconnects visually from the security hook and leaves bright white horizontal bands across the warm cream canvas.
  4. **Workspace Hygiene Regression:** `04_projects/` grew to `8` folders and `05_exports/shorts/` to `6` folders (`auto_cleanup.py --keep 5` not run).
- **Fixes Enforced for Video 09 (`LEARNING_MEMORY.md`):** Hard-fail export on `freezedetect > 0`, animate chart bars within `0.15s` of reveal drops with visible continuous motion, inspect middle/edge clip frames to crop rails/arrows/modals, keep clip playback `>= 24 fps`, match hook & thumbnail directly to the headline claim, interleave primary-source screenshots between charts, and run `auto_cleanup.py --keep 5`.

### Video 08 v2 Rebuild (`2026-12-19`): 3-Mode True 9:16 Framing System
- **Export:** `05_exports/shorts/2026-12-19/2026-12-19-gemini-helium-agent-security.mp4` (`45.00s`, `1080×1920`, `60 fps`, `10.2 MB`, `-14.0 LUFS`, `-1.2 dBTP`, `LRA: 2.0 LU`, `0` failed checks, `1 WARN` no SRT track, `0` black frames, **`0` freeze holds**)
- **What Worked (Keep):**
  - **Zero `freezedetect` Regression Fixed:** Continuous `scale`/`y` drift on `#s5-canvas`, `#s6-canvas`, and `#s7-canvas` plus immediate `data-bar-grow` (`25.600s`, `0.198s` after `808` drop) reduced `7` freeze holds (`3.40s` frozen) to **`0` holds**.
  - **3-Mode True 9:16 Visual Leap:** Deleting floating rounded boxes and pink haze in favor of Mode A (full-bleed), Mode B (`55/45` edge-to-edge split), and Mode C (full-canvas `148px` hero numbers + `940px` bars on clean `#F6F1EA` paper) matched `@vaibhavsisinty`/`@VarunMayya` legibility dramatically better.
  - **Sleek BGM Upgrade:** Swapped banned `duru-ai-ep2-music.mp3` → `duru-bed-rhythm-perspective.mp3` (`-22.0 dB` sidechained), `0.323s` silence dip (`25.109–25.432s`), `05_exports/shorts/` trimmed to `5` folders.
- **Mistakes Caught by Independent Critic (`reel-critic-agent`):**
  1. **Black `"Help m"` Modal Typing Frame (`18.30–19.54s`):** `#clip-gmail` ends on a near-solid black overlay with `"Help m"` typed in tiny white text right as Elora says *"fills the form"*.
  2. **Mid-Word Edge Clipping (`0.00–7.35s` & `thumbnail.png`):** Mode A horizontal follow-cam slices `"et Insurance"`, `"ll Us About Your Pet"`, `"out Your Pet"`, and `"ption Details"` on the left; `thumbnail.png` carries the same sliced edges (`"et Details"`, `"ceball"`, `"merican Shorthair"`, `"4. Confir"`).
  3. **Stark Flat `#FFFFFF` Mode A Flash (`19.54–25.10s`):** `#s4` renders `duck_full` over solid `#FFFFFF` without `mix-blend-mode: multiply`, flashing bright white between warm `#F6F1EA` scenes.
  4. **Back-to-Back Chart Stretch (`25.10–39.77s`) & `04_projects/` Cleanup:** Two consecutive bar charts span `14.67s` (`33%` of the Short), and `04_projects/` still contains `8` folders.
- **Fixes Enforced for Video 09 (`LEARNING_MEMORY.md`):** Visually verify the final `1.5s` payoff frame of every demo clip, pad Mode A follow-cam and thumbnail crops to preserve full words, use white-normalized `multiply` blending over `#F6F1EA` instead of `#FFFFFF` backgrounds, interleave a primary-source screenshot between charts, and trim `04_projects/` to `5` folders.
