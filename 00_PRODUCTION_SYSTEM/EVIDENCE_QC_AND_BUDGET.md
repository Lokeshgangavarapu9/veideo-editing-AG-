# Evidence-Based QC & Render/Storage Budget Spec (`v2.1`)

> **NO SELF-PASS RULE:** No check may be marked `PASS` on a storyboard or script alone. Pre-render checks are `DESIGNED / PENDING_EVIDENCE`. Final `PASS` requires all concrete artifacts below attached from `draft_proxy.mp4` and the final export.

---

## 1. Required Visual Evidence Artifacts (Draft Gate 2)
1. **5-Point Contact Sheet (`draft_contact_sheet_v2.jpg`)** rendered at exact timestamps: `0.0s`, `1.0s`, `3.0s`, `midpoint`, and `final frame` (`duration - 0.1s`).
2. **Safe-Zone Overlay Check:** Semi-transparent red YouTube Shorts UI mask (`top 16%`, `bottom 22%`, `right 14%`, `left 8%`) composited over the 5-point contact sheet to prove zero text/card clipping.
3. **Phone-Size Caption Legibility Preview:** Downscaled `390px`-wide preview strip of frames `0.0s`, `midpoint`, and `final` proving kinetic type (`>= 68px` on 1080w canvas) is effortlessly readable on a mobile screen.

## 2. Required Audio & Sync Evidence (FFmpeg `ebur128` + `silencedetect`)
1. **Measured Voice Track Loudness (LUFS):** Isolated `voice.wav` integrated loudness (target `-14.5` to `-13.5 LUFS`).
2. **Measured Music Track Loudness Under Voice (LUFS):** Isolated ducked `bgm_ducked.wav` integrated loudness during speech windows (target `-36` to `-39 LUFS`, i.e., **`22–25 dB` below voice** — never an unanchored `-23 dB` number).
3. **Measured Final Mix:** Integrated `-14.0 ± 0.5 LUFS`, `LRA >= 2.5 LU`, True Peak `<= -1.0 dBTP`.
4. **Silence / Breath Verification:** `silencedetect` confirming `>= 0.25s` voice pause before Reveal and `>= 0.30s` music dropout before Catch.
5. **Caption Sync Drift Check:** Automated timestamp diff comparing `TIMINGS.json` word start/end vs rendered kinetic word activation (`max drift <= 50 ms`).
6. **Phone-Speaker Intelligibility Check:** High-pass (`250 Hz–6 kHz` phone-speaker simulation) listen/RMS check confirming Elora voice remains clear without low-end bass masking.

## 3. Render & Storage Budget Per Video
- **Draft Proxy (`540×960`, 30fps):** Target render time `<= 45s`, file size `<= 8 MB`.
- **Final Export (`1080×1920`, 60fps BT.709):** Target render time `<= 180s`, file size `<= 40 MB`.
- **Per-Project `assets/` Folder:** Strictly `<= 120 MB` during build; delete intermediate raw PNGs/WAV stems immediately after `qa_gate_final.json` PASS.
- **Channel Cap:** Total `equitypoint-reels` repo/workspace strictly `< 10 GB` (`auto_cleanup.py --keep 5`).
