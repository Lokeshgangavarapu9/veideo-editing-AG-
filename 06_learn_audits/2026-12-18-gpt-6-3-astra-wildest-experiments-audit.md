# Stage 5 Comparison Audit — Video 06: GPT-6.3 Astra's Wildest Real-World Experiments

- **Date:** `2026-12-18`
- **Exported Short:** `05_exports/shorts/2026-12-18_05/2026-12-18-gpt-6-3-astra-wildest-experiments.mp4` (`51.15s`, `1080x1920`, `60 fps`, `13.1 MB`)
- **Host / Voice:** Elora (`af_heart` @ `1.05x`, local Kokoro-82M ONNX)
- **Reference Channels Inspected (Stage 1):**
  - `@vaibhavsisinty/shorts` (`https://www.youtube.com/watch?v=-gJImjAJ9mM` — kinetic pacing, clean paper framing, modern tactile SFX)
  - `@VarunMayya/shorts` (`https://www.youtube.com/watch?v=kq3iwpaVQY0` — sharp proof cuts, rhythmic underscore, reality-check turn)

---

## Side-by-Side Comparison Matrix

| Dimension | Benchmark Reference Channels (`@vaibhavsisinty` / `@VarunMayya`) | Video 06 Build (`2026-12-18-gpt-6-3-astra-wildest-experiments.mp4`) | Parity / Delta |
|---|---|---|---|
| **Background & Surface** | Warm textured canvas with seamless asset integration and zero jarring black bars or boxy white cutouts | Warm skin-cream (`#F7EDE2`) / blush-pink (`#FCEEE8`) / peach (`#FAF0E6`) radial glows + `paper_grain.png` + parallax dots + root `mix-blend-mode: multiply` over unwatermarked light-mode X captures | **Match / Exceeds** — zero visible white cards or isolated blending boxes across all `7` shots |
| **Music & Tactile SFX** | Dry 0–4.7s hook -> modern groove underscore -> subtle micro-ticks on UI/counters + hard silence breath before twist | Dry `0–4.70s` hook -> `duru-reacts.mp3` (`-22.5 dB` sidechained) -> `0.312s` full-bus silence dip (`36.384s–36.696s`) -> `13` resolved micro-SFX cues (`click-hover-soft`, `writing-highlighter`, `swish-soft`, `pop-small-in`, `pop-medium-in`, `notification-alert-soft`) | **Strong Match** — upgrades Video 05's mellow beat to modern pulse + counter micro-ticks (`-14.1 LUFS`, `-1.2 dBTP`) |
| **Edits & Pro Captions** | Fast 2–4 word highlighted captions synchronized to vocal emphasis; tight zoomed mobile-legible crops with animated marker sweeps | `31` GSAP-synced 2–4 word Pro Caption chunks with pastel word-pill highlights (`rgba(255,213,128)` / `rgba(255,158,170)` / `rgba(147,210,247)` / `rgba(167,232,189)`), counter escalations (`0% -> 100%`, `0.0M -> 51.9M`), and cup-geometry punch zoom (`36.64–45.20s`) | **Strong Match** — zero ALL-CAPS blocks, zero blank-dot frames, `16/16` QA samples & `12/12` `final_look.png` frames in Reels safe zone |

---

## 6-Point Studio Scorecard

1. **Hook & First 3 Seconds (`9.5/10`):** Dry-voice mystery (`"Four cross-cut shredded documents—10,000 tiny pieces"`) paired immediately with reconstructed shredded card visual + ascending `0% -> 100% MATCH` micro-ticks (`1.95s–2.49s`).
2. **Pacing & Retention Loop (`9.5/10`):** `7` beats (`118` words) across `51.15s` (~`7.3s` average shot span with mid-shot thread cards, counter climbs, and `36.384s–36.696s` breath pause before skepticism turn).
3. **Visual & Motion Polish (`9.5/10`):** Smooth GSAP micro-motion at `60 fps`; clean primary light-mode X captures (`openai_post_clean.png`, `thijs_post_clean.png`, `thijs_scan_clean.png`, `timbi_post_clean.png`, `timbi_dice_sim.png`, `closedmind_axle_cad.png`); `0` AI-generated filler plates; `0` reused creator footage.
4. **Audio & Voiceover Quality (`9.5/10`):** Local Kokoro `af_heart` (`1.05x`), `-14.1 LUFS`, `-1.2 dBTP`, verified `0.312s` silence dip via `silencedetect`, zero clipped peaks or missing SFX inputs.
5. **Platform Compliance & Hygiene (`10/10`):** `check.py --platform reels --json` returned `ok: true, failed: 0`; `blackdetect` / `freezedetect` cleanly returned `0` events; total workspace disk usage `1.16 GB` (`<= 10 GB` limit, `auto_cleanup.py --keep 5` passed).
6. **Narrative Honesty & Primary Proof (`10/10`):** Highlights `@OpenAI`, `@thijs`, `@timbidefi`, `@cl0sedmind` **and** credits `@HumanHarlan`'s cup-geometry critique fairly without hyping unverified physics simulation.

---

## 3-Tier Improvement Plan for Video 07

- **Tier 1 (Must Fix Next):** Explicitly verify FFmpeg `bt709` `-color_primaries bt709 -color_trc bt709` flags survive muxing in `render_video.py` (currently `color_space=bt709` is tagged while `color_primaries`/`color_transfer` show `unknown` in `ffprobe`, though players infer `bt709`).
- **Tier 2 (Polish):** Check wide full-width technical diagrams (like exploded CADschematics) on left/right inner safe margins (`>= 6%` side padding) so side handles never sit right at the screen perimeter.
- **Tier 3 (Experiment):** Test an active micro-sound bed during text highlighter reveals paired with subtle subtle camera Z-drift (`1.00 -> 1.03`) to sustain hold rates past `0:30`.

---

## Stage 6 Closure Checklist
- [x] Export bundle verified (`2026-12-18-gpt-6-3-astra-wildest-experiments.mp4`, `thumbnail.png`, `SHORT_INFO.md`)
- [x] `AUDIO_CLIPS_REFERENCE.md` Section 5 updated
- [x] `CONTENT_SCHEDULE.md` Video 06 marked `[x] rendered`
- [x] `LESSONS_LEARNED.md` & `BRIEF.md` updated
- [x] Storage hygiene checked (`1.16 GB < 10 GB`)
