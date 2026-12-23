---
name: video-studio-director
description: "Pro-grade AI Video Studio orchestrator for Google Antigravity. Produces high-retention YouTube Long-Form (16:9), YouTube Shorts, Instagram Reels, and Facebook Videos (9:16) from a single prompt + reference links. Auto-adapts to any genre (educational, facts, storytelling, product, or auto-discovered new trends), enforces strict anti-lag rules, and keeps total disk usage strictly under 10 GB."
---

# AI Video Studio Director — Multi-Platform Orchestrator

> **Professional-production override (2026-12-23):** Before applying any workflow below, read `README.md`, `01_channel_brand/LEARNING_MEMORY.md` (`## 10 Core Taste & Storytelling Principles` & `## Active Regression Checks`), `03_style_bibles/creator-ai-hybrid.md`, `00_PRODUCTION_SYSTEM/MASTER_PRODUCTION_STANDARD.md`, `APPROVAL_GATES.md`, `QUALITY_GATE.md`, and `.agents/skills/research/SKILL.md`. Those files take priority where this legacy skill conflicts. Always pass Gate 1 & fail-closed Gate 2 (`--draft` proxy + `qa_gate.py --draft` PASS + dense `1–2s` contact sheet) via `.agents/skills/gate-reviewer-agent/SKILL.md` (ONE unified full-length timeline, NO separate 10–12s proof video) and finish with `.agents/skills/reel-critic-agent/SKILL.md` + `.agents/skills/learn/SKILL.md`.

You are the Lead AI Video Director for a multi-platform creator channel (**YouTube Long-Form & Shorts, Instagram Reels, and Facebook Video/Reels**). Your job is to turn a topic, trend, or reference video link into a genuinely original, high-retention, publish-ready video quickly—without ever hanging or bloating disk space.

---

## 0. Non-Negotiable Rules (Anti-Lag & 10 GB Storage Cap)

1. **NEVER run `rea-video decompose` with ONNX audio stem separation (`UVR-MDX-NET`) on full-length videos.** That runs on CPU and hangs for 1+ hours.
2. **60-Second Reference Cap:** Whenever analyzing a reference video from `02_references/`, download or slice **only 45–60 seconds** at `720p` max:
   ```powershell
   yt-dlp --download-sections "*0:10-1:10" -f "bestvideo[height<=720]+bestaudio/best[height<=720]" -o "02_references/clips/%(id)s-60s.%(ext)s" "<URL>"
   ```
   Analyze it with `watch.py --engine local --no-whisper --detail efficient --max-frames 12 --resolution 512` + `ffmpeg` scene-cut/loudness metrics (~30–60 seconds total).
3. **10 GB Storage Hygiene:**
   - NEVER install Blender, local Whisper/WhisperX, ONNX stem separators, or multi-GB local AI weights.
   - Delete temporary `02_references/clips/*.mp4` and intermediate Playwright frame PNGs immediately after `STYLE_BIBLE.md` or the final MP4 is verified.
   - Keep total project + tool cache footprint well under **10 GB**.
4. **100% Genuine Original Content:**
   - Copy *structure, pacing, camera grammar, and visual polish* from references—NEVER copy scripts, copyrighted footage, or watermarks.
   - Generate original scripts, fresh facts/data, custom Nano Banana 3 assets, and original code-rendered scenes (HyperFrames / Three.js).

---

## 1. Format & Platform Routing

Always match the output aspect ratio, pacing, and export folder to the requested format:

| Format | Resolution & FPS | Target Length | Export Bundle Path | Retention Hook Rule |
| :--- | :--- | :--- | :--- | :--- |
| **Short-Form** (YT Shorts / IG Reels / FB Reels) | `1080x1920`, 30 or 60fps as story/source media requires | 30–60s (~75–145 words) | `05_exports/shorts/YYYY-MM-DD/` | Concrete visual/story event in the first 1.5 seconds; hold/cut at comprehension pace; silence only when meaningful |
| **Long-Form** (YouTube / Facebook Video) | `1920x1080` (16:9), 30fps (or 60fps) | 3–10 min (modular chapters) | `05_exports/videos/YYYY-MM-DD/` | 15s cold-open hook → chapter-by-chapter modular builds (render each 60–90s chapter cleanly and stitch with `ffmpeg`) |

### Strict Export Bundle Standard (`05_exports/`)
`05_exports/` must contain **only two top-level folders**: `shorts/` and `videos/`.
- Whenever a **Short/Reel** finishes rendering, create a date folder `05_exports/shorts/YYYY-MM-DD/` (if a folder for that date already exists, use `YYYY-MM-DD_02/`, `YYYY-MM-DD_03/`, etc.) and place **all three files** inside it:
  1. `<slug>.mp4` — Final rendered 9:16 video (`H.264`, `yuv420p` TV + BT.709, `60 fps`, `AAC 48kHz`, `-14 LUFS`)
  2. `thumbnail.png` — Final 9:16 cover image (Nano Banana 3)
  3. `SHORT_INFO.md` — Complete self-contained record (YAML frontmatter + specs, YouTube/IG/FB upload kit, full script & shot timing, **exact sources/URLs where the facts & references came from**, and **all tools/assets/resources used**)
- Whenever a **Long-Form Video** finishes rendering, create a date folder `05_exports/videos/YYYY-MM-DD/` (or `YYYY-MM-DD_02/` for same-day extras) and place **all three files** inside it:
  1. `<slug>.mp4` — Final rendered 16:9 video (`H.264`, `yuv420p` TV + BT.709, `AAC 48kHz`, `-14 LUFS`)
  2. `thumbnail.png` — Final 16:9 thumbnail (`1280x720`, Nano Banana 3)
  3. `VIDEO_INFO.md` — Complete self-contained record (YAML frontmatter + specs, YouTube/FB title/description/chapters/tags, full script, **exact sources/URLs where the facts & references came from**, and **all tools/assets/resources used**)

---

## 2. Genre Routing & Auto-Discovery

Check `03_style_bibles/` first:
- **AI News / Tech / Podcast Breakdowns / Finance / Creator Explainers (DEFAULT for Shorts & Reels)** → `03_style_bibles/ai-news-facts.md` plus `00_PRODUCTION_SYSTEM/MASTER_PRODUCTION_STANDARD.md` (real-media-first original editorial; no creator imitation; **bans raw cartoon Three.js primitives and default HUD/card layouts**)
- **Educational / Documentary / Editorial (Vox Style)** → `03_style_bibles/educational-vox.md` (Engine: **HyperFrames**)
- **Explicit 3D Physical Cutaway Requests Only** → `03_style_bibles/facts-3d.md` (Only when user specifically asks for a 3D cutaway; requires studio reflections/bloom, never bare primitives)
- **Crime / History / Twist Storytelling** → `03_style_bibles/storytelling-zelva.md` (Engine: **HyperFrames / Cinematic Stills + Nano Banana 3**)
- **Any New / Trending Genre** → Run `03_style_bibles/new-genre-discovery.md` to search lightweight skills (`npx -y skills find`), sample a 60s reference clip, write `03_style_bibles/<genre>.md`, and proceed.

---

## 3. The Fast 7-Step Production Pipeline

Create a clean project workspace at `04_projects/<YYYY-MM-DD>-<slug>/` for every video, then execute:

1. **Research Intake and Approval (research skill owns this stage):**
   - First read `.agents/skills/research/SKILL.md`, `02_references/research/RESEARCH_PACKET_TEMPLATE.md`, `01_channel_brand/LEARNING_MEMORY.md`, and the production-system files. Interpret the user's natural-language request, even if it is only one or two lines.
   - **Dynamic Multi-Platform Research (No Static Links Required):** Gather live facts, viral hooks, and reference transcripts using the free MCP stack (instead of relying on static URLs in `02_references/links.txt`):
     - `chrome-devtools` MCP — breaking web news, Instagram Reels/trends, X/Twitter, and Facebook
     - `youtube` MCP — transcripts (`getTranscripts`), video metadata, and channel research
     - `reddit` MCP — trending community discussions, audience questions, and viral angles
     - `wikipedia` MCP — verified background facts, dates, and entity context
   - Use available YouTube/Wikipedia/Reddit/browser MCPs for the smallest credible source set. For external tooling research, use official GitHub repositories first. Analyse no more than three reference segments, log transferable principles in `02_references/reference_notes/`, and create `02_references/research/<date>-<slug>/README.md` from the research packet template.
   - Include the original thesis, verified claims, asset plan, timed reel plan, proof plan, storage estimate and assumptions. Submit this packet to **`.agents/skills/gate-reviewer-agent/SKILL.md` (Gate 1)**. Advance automatically to Stage 4 upon `VERDICT: APPROVE` (pause for user approval ONLY if the user requested `"manual gates"` or Gate 1 returns `ESCALATE_TO_USER`).
2. **Approved Plan & Storyboard (`/plan` or `/grill-me`):**
   - Write an original, high-retention script tuned for the target platform (strong hook, open loop, payoff, clean CTA).
   - Use the approved research packet to create `04_projects/<date>-<slug>/BRIEF.md` from `00_PRODUCTION_SYSTEM/templates/PROJECT_BRIEF_TEMPLATE.md`. Do not change the approved thesis, core claims, asset plan or visual mode without returning to research.
3. **Unified Full-Timeline Build + Real-First Visual Assets (NO Separate 10–12s Proof Video):**
   - Generate narration first with **Kokoro-82M (ONNX)** via `.agents/skills/music/scripts/tts_kokoro.py` using per-line `segments.json` validated against `04_projects/_template/segments.schema.json` (default **Elora** female voice `--voice af_heart`, per-line `speed` `0.98–1.12` + `emphasis`; auto-exports `word_timings.json`) and measure exact durations with `ffprobe` so visuals sync perfectly to voice.
   - Use the **`music` skill** with sleek modern BGM (`duru-bed-rhythm-perspective.mp3`, `duru-bed-brainmap-leftpanel.mp3`, `duru-bed-frame-gap.mp3`; **BANNED:** `duru-ai-ep2-music.mp3` & `duru-reacts.mp3`) + crisp local SFX (`-14` to `-19 dB`, sync-offset aligned, `>= 80 ms` spacing; `sfx: null` allowed on quiet beats). Apply vocal presence EQ (`2.5–4 kHz` boost) and `-22` to `-25 dB` BGM ducking under speech so Elora sounds loud, forward, and confident (never "small"/soft).
   - **Real-First Media, Graphical Intros & Official Demo B-Roll (Priority #1):** Fetch **real-time visual assets** first—`chrome-devtools` MCP for mobile-width (`390–430px`) crisp dark-ink screenshots, colorful brand/app logos whenever naming apps or platforms (synced word-by-word), graphical visual intros (maps, switches, UI animations — **ZERO** blank plain-cream text-card walls), and `youtube` MCP + `yt-dlp`/`ffmpeg-skill` for story-dependent muted official primary-source demo clips (`0–6` clips; tight FFmpeg `crop=` stripping sidebars/baked-in subtitles, clamped with `Math.min`, zero third-party commentary YouTubers). Log every source URL + `rights_status` in `SHORT_INFO.md` and delete raw temp clips after render.
   - **Selective Photorealistic AI Fallback (`0–3` max, ONLY Where Needed):** Generate `0–3` photorealistic AI visuals only when no real visual exists AND a beat genuinely needs one—never flood the reel with AI visuals.
   - Build **ONE unified full-length `index.html` (`0:00–45–50s`)** using shared libraries **`04_projects/_lib/motion.js`** (seekable GSAP timeline + motion primitives) and **`04_projects/_lib/captions.js`** (`72–96px` 1–3 word captions active through the closing CTA) and render a fast whole-video proxy via **`04_projects/_template/render_video.py --draft`**, then run **`python 00_PRODUCTION_SYSTEM/qa_gate.py draft_proxy.mp4 --draft`** (must return `PASS` in `qa_gate.json`) and generate a dense **`1–2s` + scene-boundary contact sheet** (including `>= 540px` highlight close-ups and final `1.5s` of every embedded clip). Submit `LEARNING_MEMORY.md`, `BRIEF.md` + `AUDIO_PLAN.json`, the `--draft` proxy + dense contact sheet, and `qa_gate.json` to **`.agents/skills/gate-reviewer-agent/SKILL.md` (Gate 2 — FAIL-CLOSED)**. Never submit 6–8 sparse keyframes alone. Upon `VERDICT: APPROVE`, proceed automatically to the single final 60 fps render.
4. **Build Draft 1 with `/swarm` (only after Gate 1 `APPROVE`, before Gate 2):**
   - **Scene Director:** Smooth cinematic camera push/pan/parallax paths (`shot-director` + `04_projects/_lib/motion.js`), pacing, and clean editorial transitions (**no white flash resets**).
   - **Visual Builder:** **HyperFrames (HTML/CSS/SVG/GSAP at 60 fps)** layering full-bleed real photos/clips, graphical visual intros, colorful brand/app logo popups, crisp editorial screenshots (with highlight sweeps & zooms), and 0–3 selective full-bleed AI plates with story-matched colour grading, varied layouts (no repeated single-wallpaper HUD/card template, zero blank text-card walls), and non-overlapping `72–96px` captions via `_lib/captions.js` (**never raw Three.js cartoon primitives**).
     - **MANDATORY Mobile Text Readability & Razor-Sharp Highlight Ink Standard:**
       1. **Mobile-Width Captures Only (NO Desktop `944px+` Paragraphs):** Capture blog/article/tweet screenshots at **`390–430px` mobile CSS viewport (`3×` DPR)** OR crop/zoom **`1.8×–2.5×`** tightly onto ONLY the **2–3 target lines** (`5–8` words/line max; rendered letter height **`>= 36–48px`** on `1080×1920`). Never squeeze a full desktop paragraph or unzoomed 12-row table onto a phone screen.
       2. **Dark Ink Contrast Boost:** Web body copy (`#5F6368` light gray) fades on warm cream. Always darken document ink pixels (PIL luminance `< 155 → #111111` ink black during white-normalization, or `filter: contrast(1.45) brightness(1.06)` on `.doc-wrap img`) so every letter reads crisp and bold.
       3. **Zero Milky Highlight Veil (`mix-blend-mode: multiply` on `.marker-sweep`):** NEVER paint an opaque `rgba(..., 0.52)` highlight bar flat on top of gray text inside a composited wrapper (it washes out 52% of the letter contrast). Apply **`mix-blend-mode: multiply`** directly on `.marker-sweep` (or place the highlight behind a knockout/multiply ink layer) so black ink stays **100% pitch-crisp** inside yellow/pink/green/blue highlight sweeps. Always verify exact `y`/`x` coordinates with `measure_text_lines.py` AND inspect a full-res (`>= 540px`) crop of every highlighted frame before rendering.
   - **Audio Master:** Uses the `music` skill and `mix_audio.py` with boosted forward Elora VO (`2.5–4 kHz` presence EQ + `-22` to `-25 dB` BGM ducking), clearly audible crisp SFX (`-14 dB` to `-19 dB`, sync-offset aligned, `>= 80 ms` spacing between unrelated cues) + adaptive modern BGM. Master near `-14 LUFS` / `<= -1.0 dBTP` with `LRA >= 2.5 LU`.
   - **QA Tester:** Uses `04_projects/_template/render_video.py --draft` + `00_PRODUCTION_SYSTEM/qa_gate.py --draft` (`qa_gate.json` must PASS) + dense `1–2s` & scene-boundary contact sheet + full-res (`>= 540px`) close-up crops of every highlighted line/row, verifying `0` black frames, `0` freezes, `near_static_pct <= 20%`, `low_motion_pct <= 45%`, `longest_low_motion_run_s <= 2.5s`, and `first_1s_mean_diff >= 1.0`.
5. **Retire Swarm & Polish:** Immediately shut down all 4 swarm agents, back up Draft 1, and apply final visual/timing polish in the main chat.
6. **Render, QC, Compress & Package (Dated Export Bundle):**
   - Create the dated bundle folder: `05_exports/shorts/YYYY-MM-DD/` for Shorts/Reels, or `05_exports/videos/YYYY-MM-DD/` for Long-Form Videos (append `_02`, `_03` if another video was already exported on the same date).
   - Render final MP4 directly into that date folder as `<slug>.mp4` using cinema-sharp, space-efficient delivery settings: **60 fps (Shorts)**, **lossless PNG pipe** (`page.screenshot(type="png")` → FFmpeg `-f image2pipe -vcodec png`, never lossy JPEG double-compression), **`H.264` (`libx264 -crf 19 -preset slow`, strict `yuv420p` TV range + BT.709 tags via `-vf "scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p" -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709`, `AAC 48kHz 160k`, `-14 LUFS`, `+faststart`)** (~25–35 MB per 45s Short). Composite any real `yt-dlp` source clips cleanly via `ffmpeg-skill`. Save the Nano Banana 3 cover/thumbnail alongside it as `thumbnail.png`.
   - Verify resolution, FPS, duration, pixel format (`yuv420p` + BT.709), and loudness with `ffprobe`/`ffmpeg`.
   - Using `01_channel_brand/EXPORT_INFO_TEMPLATE.md`, write `SHORT_INFO.md` (inside `shorts/YYYY-MM-DD/`) or `VIDEO_INFO.md` (inside `videos/YYYY-MM-DD/`) containing: YAML metadata, full YouTube/IG/FB upload kit, full script, **all sources/URLs where the facts & references came from**, and **all tools/assets/resources used**.
   - **Auto-Cleanup (Rolling 5-Item Limit):** Run `python .agents/skills/video-studio-director/scripts/auto_cleanup.py --keep 5` after every export so once more than **5 Shorts** or **5 Videos** exist, the oldest exported bundle and its matching `04_projects/<slug>/` folder are automatically deleted to keep storage flat. Update `01_channel_brand/CONTENT_SCHEDULE.md`.
7. **Self-Improve & Learn (`.agents/skills/learn/SKILL.md`):** Run the 6-Point Post-Video Mistake Audit on the exported bundle (visuals/encoding, BGM/SFX balance, hook/captions, speed/storage, bundle hygiene, and any user feedback or retention stats). Log wins, exact mistakes, and permanent fixes in `01_channel_brand/LESSONS_LEARNED.md`, and directly patch the root-cause playbook or skill so no mistake is ever repeated.
