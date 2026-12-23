# Quality Gate v2.1 (Evidence-Only Hard Checks — Zero Self-PASS)

Run against `00_PRODUCTION_SYSTEM/MASTER_PRODUCTION_STANDARD.md` (v2.1) and `EVIDENCE_QC_AND_BUDGET.md`. Every item starts as `PENDING_EVIDENCE` and flips to `PASS` **only when concrete render/measurement proof is attached**.

## 1. Pre-Build Story, Merge Gate & Rights Checks (Gate 1)
- [ ] **Merge Gate Completed:** Route 2 topic demand + Route 1 visual grammar (`G1 / G2 / G3`) + `FACELESS_RULES.md` R1–R12 + active `experiments.json` single variable logged.
- [ ] **20-Video Anti-Sameness Audit:** Title, hook structure, visual grammar, transition set, music track, and CTA verified distinct against last 20 planned/published videos.
- [ ] **Max 3 Proofs (`40–44s`):** Strictly `<= 3` proofs total (or 2 proofs + 1 single benchmark). Zero feature-list bloat.
- [ ] **Frame 1 Cleanliness:** Focal visual + Hook text ONLY (zero duplicate top tag or card header).
- [ ] **Claim & Rights Ledger Complete:** Every claim/number has primary Source URL, date, exact allowed wording, proof asset, and confidence (`No source = remove claim`). Music, SFX, font, logo, and screenshot rights logged + YouTube AI disclosure set. Recreated UI does not imitate an official alert/notice.

## 2. Draft Visual, Typography & Motion Evidence (Gate 2)
- [ ] **5-Point Contact Sheet (`0s, 1s, 3s, midpoint, final`) Attached:** Zero clipped cards, zero leftover cropped source text, zero 50/50 beige split-screen dead zones, zero looped clips, final frame loops cleanly to Frame 1.
- [ ] **Safe-Zone Overlay Attached:** Red YouTube Shorts UI mask (`top 16%`, `bottom 22%`, `right 14%`, `left 8%`) shows `0` text/card overlap.
- [ ] **`390px` Phone-Size Caption Preview Attached:** Kinetic typography (`_lib/captions.js` v2.0, `>= 68px` on 1080w canvas, zero pill clutter) is effortlessly readable at mobile width.
- [ ] **Varied Transitions & 1.5–2.5s Cadence (`_lib/motion.js` v2.0):** Mixed grammar-matched transitions (never `cameraPan left` every beat); `qa_gate.py --draft` confirms `0` black frames, `0` freezes, `first_1s_mean_diff >= 1.0`, `longest_low_motion_run_s <= 2.5s`.

## 3. Measured Audio, Sync & Storage Evidence (Gate 2 & Export)
- [ ] **Isolated Voice & Music LUFS Attached:** `voice.wav` (`-14.5` to `-13.5 LUFS`), `bgm_ducked.wav` (`-36` to `-39 LUFS`, `22–25 dB` below voice), final mix (`-14.0 ± 0.5 LUFS`, `LRA >= 2.5 LU`, True Peak `<= -1.0 dBTP`).
- [ ] **Pause & Dropout `silencedetect` Attached:** Verified `>= 0.25s` voice pause before Reveal and `>= 0.30s` hard music dropout before Catch (zero digital clicks).
- [ ] **Caption Sync & Phone Intelligibility Attached:** Max word sync drift `<= 50 ms`; `250 Hz–6 kHz` phone-speaker check confirms crisp, unmasked Elora voice.
- [ ] **Render & Storage Budget Verified:** Draft `<= 45s` & `<= 8 MB`; Final 60fps BT.709 MP4 `<= 180s` & `<= 40 MB`; `assets/ <= 120 MB`; `auto_cleanup.py --keep 5` keeps workspace strictly `< 10 GB`.
