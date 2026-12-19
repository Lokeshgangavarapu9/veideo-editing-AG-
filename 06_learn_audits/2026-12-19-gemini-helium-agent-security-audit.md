# Side-by-Side Comparison Audit — 2026-12-19-gemini-helium-agent-security (Video 08)

- **Export Audited:** `05_exports/shorts/2026-12-19/2026-12-19-gemini-helium-agent-security.mp4` (`1080×1920`, `60 fps`, `45.000s`, `9.7 MB` / `1,816 kb/s`, `h264 yuv420p` TV `bt709/bt709`, `aac 48000 Hz stereo`)
- **Reference Channels Benchmarked Against:** `@vaibhavsisinty/shorts` & `@VarunMayya/shorts` (pacing, hook-to-visual alignment, zero dead holds, crisp edge-to-edge UI cropping)
- **Audit Date:** `2026-12-19`
- **Verified Automated QC:**
  - `check.py --platform reels --json`: `ok: true, failed: 0, warnings: 1` (optional muxed subtitle track WARN), `-14.0 LUFS`, `-1.1 dBTP`
  - `ebur128`: `I: -14.0 LUFS`, `LRA: 2.0 LU`, `Peak: -1.1 dBFS`
  - `silencedetect (-45dB, d=0.20)`: `3.731–3.946s (0.215s)`, `25.116–25.432s (0.315s)`
  - `blackdetect (d=0.1, pix_th=0.1)`: `0` black frames
  - `freezedetect (n=-60dB, d=0.4)`: **7 freeze holds (`3.40s` total frozen!)** — `4.40–4.85s (0.45s)`, `25.90–26.63s (0.73s)`, `28.23–28.68s (0.45s)`, `28.68–29.17s (0.48s)`, `32.52–32.98s (0.47s)`, `38.45–38.85s (0.40s)`, `39.12–39.57s (0.45s)`

## 1. Six-Point Side-by-Side Scorecard (Pass / Fail + Exact Notes)

| Dimension | Status | What Our Video Did vs. Reference Channels | Exact Timecodes to Fix Next Time |
|---|---|---|---|
| **1. Background & Atmosphere** (Warm textured `#F7EDE2`/`#FCEEE8`/`#FAF0E6` + floating depth & `multiply` blend, zero flat `#FFFFFF`, zero dark drift) | **WARN / PARTIAL** | Warm drifting blush/peach/sky canvas + paper grain + dot grid looks cohesive and clean. However, `.clip-edge.blend-soft` did **not** fully eliminate bright white horizontal bands behind the 3D ornament renders (`#clip-hook`, `#clip-canvas`), creating a visible pale stripe across the canvas. | `0.00–7.35s` (`4.60s`), `19.54–25.10s` |
| **2. Full-Screen Framing & Official Demo Motion** (`1080×1920` edge-to-edge, mobile-readable zooms, smooth 60 fps 2–5s official demo clips, zero screen-in-screen boxes) | **FAIL** | **Severe mis-cropping & 7 freeze holds.** `pdf_slides` leaks a thick dark left rail and runs at a choppy `11 fps`. `gmail_vet` shows a giant black consent modal chopped mid-word on both edges (`"i share info..."`, `"t allow"`), and `"ut Your Pet"` clipped left at `18.00s`. `hook_tree` leaks a right-edge carousel `>` arrow & `"Gadrooned Berry Bauble 1/8"` web caption. **7 `freezedetect` holds (`3.40s` total)** across `s1`, `s5`, and `s6` because `y: -10px` over `3.8–4.5s` (`~2.2 px/s`) rounds to identical pixels. | `4.40–4.85s`, `7.35–14.21s`, `14.21–18.00s`, `25.90–26.63s`, `28.23–29.17s`, `32.52–32.98s`, `38.45–39.57s` |
| **3. Real-Time Originality** (Primary screenshots + official launch/demo clips credited in `SHORT_INFO.md`, zero third-party commentary YouTuber clips) | **PASS** | `0` third-party commentary YouTubers; all 3 demos (`pdf_slides`, `gmail_vet`, `canvas_tree`) and both security benchmarks (Gray Swan 2.0, TrustyWebBench v1.8) sourced from Google's Dec 18, 2026 announcement and credited in `SHORT_INFO.md`. **Hook mismatch:** opening with a Christmas tree / pink bauble & `thumbnail.png` duck ornament weakens the `"98.7% BLOCKED"` security hook. | `0.00–7.35s` & `thumbnail.png` |
| **4. Elora Voice & Script** (Female `af_heart`, tight ~105–120 words / ~44–48s, natural phrasing & clean pronunciation) | **PASS** | Tight `117` words (`45.000s`), natural pacing, strong `0.315s` breath dip (`25.116–25.432s`) right before the Gray Swan `808` drop. | None |
| **5. Pro Captions, Highlights & Pacing** (Word/phrase-synced 2–4 word Pro Captions with active-word pop, zero static ALL-CAPS blocks, zero duplicate titles, zero blank-dot silence frames, zero overlaps) | **WARN / PARTIAL** | Pro Captions are crisp, legible, pastel-pill synced, and completely collision-free (`scale: 1.06` cap fixed Video 07's `#4` collision!). **However**, pacing stalls on `s5` (`25.40–26.55s`): all 3 Gray Swan bar tracks sit completely empty (`scaleX(0)`) for `1.15s` after the `808` drop, and `14.67s` (`33%` of the video) is just 2 static flat bar charts. | `25.40–26.65s`, `25.10–39.77s` |
| **6. Adaptive BGM, Micro-SFX & Technical QC** (Adaptive modern BGM, `-14` to `-19 dB` crisp synced SFX, `-14 LUFS`, `<= -1 dBTP`, `yuv420p` BT.709, 60 fps) | **PASS** | Strongest technical audio profile: `-14.0 LUFS`, `-1.1 dBTP`, `LRA: 2.0 LU`, `0.315s` silence dip, rotated `duru-ai-ep2-music.mp3` (`-22.0 dB` sidechained), `20` crisp SFX (`-14.5` to `-17.5 dB`, marker SFX capped at `2×`), `yuv420p` TV `bt709`. Only hygiene gap: `04_projects/` has `8` folders and `05_exports/shorts/` has `6` folders (`auto_cleanup.py --keep 5` not run). | Workspace hygiene (`auto_cleanup.py --keep 5`) |

## 2. Three-Tier Deviation Plan (For Next Video)

### Maximum Change (Must Fix Before Next Reel)
- **Eliminate `freezedetect` regressions (`7` holds → `0`):** Never rely on micro-drifts (`y: -10px` over `4s`). Animate chart bars immediately on reveal (`<= 0.15s` delay after `808` drop, never `1.15s` empty gray tracks!), add active continuous kinetic zoom (`scale: 1.00 → 1.06`) or animated micro-counter/callout ticks during hold beats, and **hard-fail** Gate 2/Export if `freezedetect=n=-60dB:d=0.4` returns `> 0` holds.
- **Stop mid-word UI modal clipping & rail leaks:** Inspect full-size extracted frames from the **middle and edges** of every `assets/clips/<name>/` sequence before HTML assembly. Physically `crop=` left dark rails (`pdf_slides`), right-edge web arrows (`>`), captions (`"Gadrooned Berry Bauble 1/8"`), and skip/trim past clipped dark modal overlays (`gmail_vet` `"i share info..."`).

### Average Change (Medium Structural Upgrade)
- **Match Hook & Thumbnail visual directly to the headline claim:** Never open a `"98.7% Hack Attacks Blocked"` security Short with a pink Christmas ornament or put a 3D duck ornament on the thumbnail. Use a real primary-source visual of the core claim (e.g., prompt-injection / benchmark screenshot or agent action frame) in both `0.00–3.50s` and `thumbnail.png`.
- **Break up long bar-chart stretches (`14.67s`):** Intersperse a primary-source blog/eval table crop or kinetic split-stat card between charts so the second half doesn't feel like two static slides back-to-back. Also white-normalize (`RGB >= 238 -> 255`) 3D studio-render clip frames so `mix-blend-mode: multiply` erases the bright white band completely.

### Minimum Change (Quick Polish)
- Avoid slow `11 fps` stepping on `pdf_slides` (`setClipClamped` should run at `>= 24 fps` with enough frames extracted).
- Run `auto_cleanup.py --keep 5` to trim `04_projects/` (`8` → `5`) and `05_exports/shorts/` (`6` → `5`).

## 3. Loop Closure Checklist (Stage 6)
- [x] Updated Section 5 of `02_references/AUDIO_CLIPS_REFERENCE.md`
- [x] Appended findings to `01_channel_brand/LESSONS_LEARNED.md`
- [x] Updated `01_channel_brand/LEARNING_MEMORY.md` (`## Previous Reel Mistakes — DO NOT REPEAT IN NEXT CHAT`)
- [x] Deleted all temporary `_critic_*.png` inspection images
- [ ] Run `auto_cleanup.py --keep 5` (flagged for builder / next session: `04_projects/` has `8` folders, `05_exports/shorts/` has `6`)

---

# Rebuilt v2 Audit — 3-Mode True 9:16 Framing System (2026-12-19)

- **Export Audited:** `05_exports/shorts/2026-12-19/2026-12-19-gemini-helium-agent-security.mp4` (`1080×1920`, `60 fps`, `45.00s`, `10.2 MB`, `h264 yuv420p` TV `bt709/bt709`, `aac 48000 Hz stereo`)
- **Verified Automated QC:**
  - `check.py --platform reels --json`: `ok: true, failed: 0, warnings: 1` (optional muxed subtitle track WARN)
  - `ebur128`: `I: -14.0 LUFS`, `LRA: 2.0 LU`, `Peak: -1.2 dBTP`
  - `silencedetect`: `0.323s` silence dip (`25.109–25.432s`)
  - `blackdetect`: `0` black frames
  - `freezedetect (n=-60dB, d=0.4)`: **`0` freeze holds** (FIXED from `7` holds / `3.40s` in v1!)
  - `05_exports/shorts/`: cleaned to **`5`** folders (`04_projects/` still has **`8`** folders)

## v2 Scorecard vs. `@vaibhavsisinty/shorts`, `@VarunMayya/shorts` & 3-Mode Rules

| Dimension | v2 Status | What Improved vs. v1 & Remaining Gap | Exact Timecodes |
|---|---|---|---|
| **1. Background & Atmosphere** | **WARN / PARTIAL** | Clean `#F6F1EA` warm paper + dot grid + grain on Mode B/C with zero pink haze! **Gap:** `#s4` (`duck_full`) sits on a stark flat `#FFFFFF` background (`.mode-a-bg { background: #FFFFFF; }`) with no `mix-blend-mode: multiply`, creating a blinding white flash between `#s3` and `#s5`. | `19.54–25.10s` |
| **2. 3-Mode True 9:16 Framing & Motion** | **WARN / PARTIAL** | Massive leap: **`0` `freezedetect` holds**, full-width `940px` Mode C bars, crisp `55/45` Mode B split-stage, zero floating rounded boxes. **Gaps:** (a) `#clip-gmail` ends on a **solid black screen** showing only `"Help m"` during *"fills the form"* (`~19.1s`), missing the form-fill payoff; (b) Mode A follow-cam clips form headers mid-word on the left (`"et Insurance"`, `"ll Us About Your Pet"`, `"out Your Pet"`, `"ption Details"`). | `0.00–7.35s`, `18.30–19.54s` |
| **3. Hook, Thumbnail & Visual Payoff** | **WARN / PARTIAL** | Live Gemini agent form in the hook matches the headline far better than v1's Christmas tree, and `thumbnail.png` swapped out the duck ornament. **Gap:** `thumbnail.png` inherits the same mid-word left/right edge clipping (`"et Details"`, `"ll Us About Your Pet"`, `"ceball"`, `"merican Shorthair"`, `"4. Confir"`). | `0.00–7.35s`, `thumbnail.png` |
| **4. Audio & SFX Sync** | **PASS** | Banned `duru-ai-ep2-music.mp3` replaced with sleek **`duru-bed-rhythm-perspective.mp3`** (`start: 7.297s`, `-22.0 dB` sidechained). **`data-bar-grow.wav` pulled to `25.600s`** (`0.198s` after `bass-808-short.wav` at `25.402s`) — bar fills animate immediately with zero empty-track stall! `-14.0 LUFS`, `-1.2 dBTP`, `0.323s` silence dip (`25.109–25.432s`). | None |
| **5. Pacing & Chart Variety** | **WARN / PARTIAL** | Giant `148px` hero metrics (`1.3%`, `5.0×`) and continuous `scale`/`y` drift keep Mode C visually alive. **Gap:** `25.10–39.77s` (`14.67s` / `33%` of the Short, **7 consecutive contact-sheet tiles**) stays on two back-to-back bar-chart layouts without an intervening primary-source screenshot or visual cut. | `25.10–39.77s` |
| **6. Workspace Hygiene** | **WARN** | `05_exports/shorts/` trimmed to `5` folders; `04_projects/` still holds **`8`** directories (including abandoned `2026-12-18-gemini-helium-default-agent-brain-reel` and `2026-12-18-uncensored-abliterated-ai-reel`). | `04_projects/` |

## v2 Concrete Mistakes Blocked for Video 09
1. **Black `"Help m"` modal payoff failure (`18.30–19.54s`):** Never let a demo clip cut onto a dark prompt box mid-typing at the climax of *"fills the form"* — trim/select frames that show the completed form UI.
2. **Mid-word left/right edge cropping (`0.00–7.35s` & `thumbnail.png`):** Center or zoom-out Mode A follow-cam keyframes and thumbnail crops so headline labels (`"Tell Us About Your Pet"`, `"Select Plan"`) read whole without sliced characters.
3. **Flat `#FFFFFF` Mode A flash on `#s4` (`19.54–25.10s`):** White-normalize (`RGB >= 238 -> 255`) + apply `mix-blend-mode: multiply` over `#F6F1EA` warm paper instead of stark `#FFFFFF`, and omit microscopic baked labels like `"Pondside Mallard"`.
4. **Back-to-back chart stretch (`25.10–39.77s`) & `04_projects/` cleanup:** Interleave a real primary-source eval screenshot between charts and trim `04_projects/` down to `5` active folders.
