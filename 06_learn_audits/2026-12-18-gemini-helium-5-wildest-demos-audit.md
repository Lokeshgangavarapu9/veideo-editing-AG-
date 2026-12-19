# Side-by-Side Comparison Audit — 2026-12-18-gemini-helium-5-wildest-demos

- **Export Audited:** `05_exports/shorts/2026-12-18_07/2026-12-18-gemini-helium-5-wildest-demos.mp4` (`47.850s`, `1080×1920`, `60 fps`, `17.5 MB` / `18,316,061 bytes`, `yuv420p` TV + `bt709`)
- **Reference Channels Benchmarked:**
  - `@vaibhavsisinty/shorts` — `3kBpX1WSlls` (`-14.4 LUFS`, tight demo-first visual cuts, zero double-captions)
  - `@VarunMayya/shorts` — `kq3iwpaVQY0` (`-16.7 LUFS`, crisp visual proof matching spoken hook claim)
- **Audit Date:** `2026-12-18`

## 1. Six-Point Side-by-Side Scorecard (Pass / Fail + Exact Notes)

| Dimension | Status | What Our Video Did vs. Reference Channels | Exact Timecodes to Fix Next Time |
|---|---|---|---|
| **1. Background & Atmosphere** (Warm textured `#F7EDE2`/`#FCEEE8`/`#FAF0E6` + floating depth & `multiply` blend, zero flat `#FFFFFF`, zero dark drift) | **PASS** *(minor dark-pane leak)* | Warm drifting blush/peach/sky canvas + `dot-grid` + `paper_grain.png` looks clean and cohesive across the entire reel. However, the uncropped dark IDE code editor on `#3 Balloon Arcade` breaks the warm canvas rhythm with a ~30% black rectangle on the right. | `23.53–29.26s` (`f_24_80.png`, `f_27_60.png`) |
| **2. Full-Screen Framing & Official Demo Motion** (`1080×1920` edge-to-edge, mobile-readable zooms, smooth 60 fps 2–5s official demo clips, zero screen-in-screen boxes) | **FAIL** | **3 framing/clip bugs:** (a) `#clip-balloon` comment claims the dark right pane is cropped out, but `transform-origin: center center` leaves the dark `<svg>` code pane covering the right ~30% of the frame; (b) `setClip('clip-hats', 'hats', t, 36.50, 22, 82)` wraps `% 180` back to frame `0001` at `40.95s`, landing on a **nearly blank white prompt screen (`"Working..."`)** and triggering the sole `freezedetect` hold (`41.25–41.683s`, `0.433s`); (c) `#4` Slides clip leaks the left thumbnail rail. | `23.53–29.26s`, `32.50–36.50s`, `40.95–43.41s` (`freezedetect: 41.25–41.683s`) |
| **3. Real-Time Originality** (Primary screenshots + official launch/demo clips credited in `SHORT_INFO.md`, zero third-party commentary YouTuber clips) | **PASS** *(baked-in captions & missing payoff)* | 100% official Google launch demos credited in `SHORT_INFO.md` (`0` third-party commentary YouTubers). **Gap:** `dino` clip (`clip-hook` + `clip-dino` reuse the same 180 frames) shows **baked-in YouTube captions** (`"We printed every part,"`, `"and started assembling it by hand!"`) and `"3D printing"` / `"Human assembly"` corner pills, and **never shows the finished Chrome Dino robot actually walking** despite the hook promise. | `0.00–15.26s` (`f_0_80.png`, `f_4_20.png`, `f_14_50.png`) + `thumbnail.png` |
| **4. Elora Voice & Script** (Female `af_heart`, tight ~105–120 words / ~44–48s, natural phrasing & clean pronunciation) | **PASS** | Crisp 118-word script delivered cleanly by Elora (`af_heart @ 1.05x`), `47.850s` total runtime, sharp `#1`–`#5` listicle pacing, natural `"S-V-G"` phonetic spelling. | Minor polish: `15.26s`–`43.41s` could hit each visual payoff tighter if `dino` showed walking footage. |
| **5. Pro Captions, Highlights & Pacing** (Word/phrase-synced 2–4 word Pro Captions with active-word pop, zero static ALL-CAPS blocks, zero duplicate titles, zero blank-dot silence frames, zero overlaps) | **FAIL** | Dynamic 2–4 word Pro Captions look sharp overall, **but**: (a) on `29.263–29.563s` (`f_29_40.png`), `tl.set('#s5', { scale: 1.15 })` pushes `.stat-kicker` (`"ZERO"`) directly **under the coral `#4` caption pill** (real overlap!); (b) double-subtitles collide visually with Google's baked-in captions inside `dino`; (c) `thumbnail.png` coral highlight box slightly touches descenders of `"5 Insane Builds"`. | `0.00–15.26s`, `29.263–29.563s` (`f_29_40.png`), `thumbnail.png` |
| **6. Adaptive BGM, Micro-SFX & Technical QC** (Adaptive modern BGM, crisp `-14` to `-19 dB` synced SFX, `-14 LUFS`, `<= -1 dBTP`, `yuv420p` BT.709, 60 fps) | **PASS** *(big upgrade over Video 06)* | `duru-bed-brainmap-leftpanel.mp3` (`start: 5.942s`, `-22.0 dB` sidechained), `23` crisp `-14.5` to `-17.5 dB` SFX with **zero collisions** (smallest gap `0.813s`!), `writing-highlighter.wav` reduced from `7×` → `2×`, `-14.0 LUFS` (`-14.1 LUFS` via `check.py`), `-1.2 dBFS` True Peak, `0` black frames, verified **`0.341s` silence dip (`29.272–29.613s`)**. `check.py`: `0 failed, 1 WARN` (`subtitles: none`). `05_exports/shorts/` sits at `6` folders (above `--keep 5`). | `41.25–41.683s` (freeze hold from `hats` loop bug — audio itself passed cleanly) |

## 2. Three-Tier Deviation Plan (For Next Video)

### Maximum Change (Must Fix Before Next Reel)
- **Verify actual frame content after `% CLIP_FRAMES` wrapping & run `freezedetect` before final sign-off:** Never let `offset + (dur * speed)` exceed `CLIP_FRAMES` unless looping is visually seamless. Clamp (`Math.min(CLIP_FRAMES, ...)`) or extract enough frames for the full shot duration so `#5 Hat Study` never snaps back to a blank `"Working..."` spinner (`40.95–43.41s`).
- **Pre-crop source clips with FFmpeg (`crop=...`) instead of CSS `scale()` from `center center`:** Physically remove baked-in YouTube captions (bottom ~10–14%), corner pills, left slide thumbnail rails, and dark right IDE sidebars (`Balloon Arcade` `23.53–29.26s`) **before** extracting `assets/clips/*/frame_*.jpg`. Never pair a hook claim (*"built a walking robot"*) with only assembly footage.
- **Audit peak-scale transition frames for caption collisions:** Extract frames at peak GSAP zoom states (like `29.40s` `scale: 1.15`) so `.stat-kicker` never collides with `#pro-cap-wrap`.

### Average Change (Medium Structural Upgrade)
- **Distinct visual beats for Hook vs. Demo #1:** Never reuse the exact same `180`-frame folder for both `clip-hook` and `clip-dino`—use the **payoff shot** (e.g., walking robot) for the `0–5s` hook and CAD/assembly for `#1`.
- **Enforce `auto_cleanup.py --keep 5` post-export:** Both `04_projects/` (`6` project folders + `_template`) and `05_exports/shorts/` (`6` dated folders) are 1 folder above the rolling 5-item cap.

### Minimum Change (Quick Polish)
- Add `line-height` / vertical gap on `thumbnail.png` so the coral highlight box behind `"From One Model"` does not touch the descenders of `"5 Insane Builds"`, and crop the baked-in `"Human assembly"` / `"and started assembling it by hand!"` overlays out of the thumbnail frame.
- Optional: mux a language-tagged `.srt` track to clear the single `check.py` `WARN`.

## 3. Loop Closure Checklist (Stage 6)
- [x] Updated Section 5 of `02_references/AUDIO_CLIPS_REFERENCE.md`
- [x] Appended findings to `01_channel_brand/LESSONS_LEARNED.md`
- [x] Promoted repeatable rule(s) to `01_channel_brand/LEARNING_MEMORY.md` (loaded at Stage 0)
- [ ] Run `auto_cleanup.py --keep 5` before Video 08 (`04_projects/` and `05_exports/shorts/` currently at `6` folders)
