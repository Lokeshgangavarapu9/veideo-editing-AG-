# Side-by-Side Comparison Audit — 2026-12-18-meta-brain-perception-decoder

- **Export Audited:** `05_exports/shorts/2026-12-18_04/2026-12-18-meta-brain-perception-decoder.mp4`
- **Reference Channels Inspected:**
  - `@vaibhavsisinty/shorts` — `https://www.youtube.com/shorts/o3wQChrh56k` (*Muse Demo*)
  - `@VarunMayya/shorts` — `https://www.youtube.com/shorts/XYjgmrHa4xs` (*Meta's AI Turned a Brain Scan Into a Movie*)
- **Audit Date:** `2026-12-18`

## 1. Six-Point Side-by-Side Scorecard (Pass / Fail + Exact Notes)

| Dimension | Status | What Our Video Did vs. Reference Channels | Exact Timecodes to Fix Next Time |
|---|---|---|---|
| **1. Background & Canvas** (Warm editorial cream/blush/peach `#F7EDE2`/`#FCEEE8`/`#FAF0E6` + floating texture, zero flat `#FFFFFF`, zero dark drift) | **PASS** | Warm floating pastel glows, subtle paper grain (`paper_grain.png`), and gentle parallax dot-grid ran seamlessly under `mix-blend-mode: multiply` visuals (`B01–B16`), matching Vaibhav's warm daylight cleanliness while feeling richer and less sterile than flat white. | Notice at `B08` (`23.06s`) and `B09–B10` (`26.70–30.01s`) Meta's source `hero.webp` off-white `#F5F4F0` inner background left a soft pale-tan card rectangle under multiply; clamp source figures gently around `>= 235` or feather figure edges next time if zero card boundary is desired. |
| **2. Full-Screen Framing** (`1080×1920` edge-to-edge, mobile-readable zoom, zero screen-in-screen boxes) | **PASS** | Zero screen-in-screen rounded boxes (`#s1` lifted `-150px`, `@JeanRemiKing` cropped crisp, `paper_p1_top.png` cropped clean without Fig. 1, `fig1_pipeline.png` full-height horizontal pan, cropped single-column `fig1_bill_left.png` without half-clipped `"Langu"`). | At `B07` (`19.62s`), tightening `fig1_pipeline.png` left/right ease (`x: 480 -> -480` slower through Step 3 `"Brain Perception Decoder"`) gives viewers slightly longer readability on Step 4 `"That can't be right."`. |
| **3. Real-Time Originality** (100% original primary-source screenshots & open paper figures, zero reused creator clips) | **PASS** | Zero TechBoyDeepak, Vaibhav, or Varun video clips used. Every chart/paper asset came directly from Meta FAIR's open MIT repo (`github.com/facebookresearch/brain-perception-decoder`), Careil et al. (2026) manuscript, and `@JeanRemiKing` (`Dec 10, 2026`) + 1 conceptual white opener (`plate_01_mri_clean.png`). | Consider pulling 1 clean browser view of the interactive UI caption/concept tags (without copyrighted movie streams) on text-heavy explainers. |
| **4. Elora Voice & Script** (Female `af_heart` @ `1.05x`, natural phrasing & pronunciation) | **PASS** | Gate 1 script fix (`"Meta FAIR's neuroscience team"` over `@JeanRemiKing` post) avoided Kokoro `"Jean-Rémi"` mispronunciation while staying faithful to source attribution. Natural 3-state story pacing across `53.20s`. | Watch total duration (`53.20s`) — trimming 10–12 words in future scripts hits an even punchier `44–48s` Reels retention sweet spot. |
| **5. Storytelling, Edits & Highlights** (1 clear idea/shot, marker highlights, zero collisions) | **PASS** | Two-line pastel marker captions stay cleanly below every visual (`top: 1215px`, strictly inside `top 18.5% / bottom 24.5% / sides 9%`). Two yellow title highlight bars lock via `%` coordinates directly onto Paper p.1 title lines; zero overlaps confirmed across `16/16` QA tiles and `final_look.png`. | Consider animating subtle SVG line-draw underlines onto the coral highlights at `B15` (`44.72s`) so static quote reading feels just as kinetically alive as Beats 1–6. |
| **6. Music/SFX & Technical QC** (`-14 LUFS`, `<= -1 dBTP`, `<= 6` SFX, 3 audio states, `yuv420p` BT.709, 60 fps) | **PASS** | Hook dry voice (`0–4.65s`, 1 soft materialise cue) → soft lo-fi acoustic bed `duru-roomscene-lofi.mp3` (`-24.0 dB` sidechained) → crisp `0.30s` digital silence beat (`39.34s–39.64s`, `-91.0 dB`) → near-dry catch & clean `1.15s` fadeout (`5` restrained SFX total). Delivered `-14.0 LUFS`, `-1.1 dBTP`, `60 fps`, `14.9 MB`, `0` black/freeze frames. | Test slightly warmer acoustic plucked BGM (e.g. `duru-zoneout-01-melty-afternoon.mp3`) for future human-interest/science Shorts to maintain sonic variety across the series. |

## 2. Three-Tier Deviation Plan (For Next Video — Video 06)

### Maximum Change (Must Fix Before Next Reel)
- **CSS `mix-blend-mode: multiply` isolation rule:** Always apply `mix-blend-mode: multiply` directly on root un-isolated `.full-scene` containers (never inside nested `will-change` / `opacity` wrappers) AND clamp white/off-white source figure margins to `RGB(255,255,255)` before rendering so paper boxes never create faint off-white/gray rectangles on the warm canvas.

### Average Change (Medium Structural Upgrade)
- **Tighter target word count (`~105–120` words → `42–48s`):** Aim future **Elora (`af_heart` @ `1.05x`)** scripts ~15 words tighter than `128` words so every Short lands smoothly in the high-completion `42–48s` zone, and animate sequential word/phrase highlight sweeps on any quote beat.

### Minimum Change (Quick Polish)
- **Micro-check wide multi-column paper crops at 1:1 preview:** Always inspect zoomed figure crops (like `fig1_bill_left.png` / `fig5b_cross_person.png`) via `read_file` before HTML assembly so split multi-column headers (like `"d   Langu"`) never bleed into a mobile vertical frame.

## 3. Loop Closure Checklist (Stage 6)
- [x] Audited finished export against `@vaibhavsisinty/shorts` and `@VarunMayya/shorts`
- [x] Updated Section 5 of `02_references/AUDIO_CLIPS_REFERENCE.md`
- [x] Appended findings to `01_channel_brand/LESSONS_LEARNED.md` & marked Video 05 `rendered` in `01_channel_brand/CONTENT_SCHEDULE.md`
- [x] Promoted repeatable CSS/blending + crop discipline rule into `01_channel_brand/LEARNING_MEMORY.md`
- [x] Deleted temporary 12s proof & contact sheets and verified `auto_cleanup.py --keep 5` (`<10 GB` cap verified)
