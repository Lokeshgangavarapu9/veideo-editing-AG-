# Active Learning Memory v2.1 (1-Page Taste & Craft Principles)

> Read in **Stage 0** before planning every video. Dated post-mortems live in `01_channel_brand/LESSONS_LEARNED.md` and `06_learn_audits/`. Max 10 validated, repeatable studio craft principles.

## 10 Core Taste & Storytelling Principles (v2.1)

1. **Two Isolated Research Routes → One Merge Gate:** Keep `ROUTE_1_VISUAL_QUALITY.md` (craft only) and `ROUTE_2_AI_CONTENT_NEWS.md` (topic demand & `$0.02–$0.20` Shorts RPM reality) strictly isolated during research; merge them at the Pre-Storyboard Merge Gate alongside `FACELESS_RULES.md` R1–R12 and `experiments.json`.
2. **Rotate 3 Original Visual Grammars (Never Copy One Reference Template):** Rotate every upload across **G1 (`Light Studio Card Stage`)**, **G2 (`Full-Screen Proof UI`)**, and **G3 (`Dark Terminal & Diagram Stage`)**, audited against the **last 20 planned/published videos**. Never use `cameraPan left` on every beat; never repeat the same grammar, hook, music, or CTA twice in a row.
3. **Max 3 Proofs (`40–44s`), Zero Feature-List Bloat:** Every Short follows one clean arc: `Cold Open Result → Old Problem → Reveal → Max 3 Proofs (or 2 Proofs + 1 Single Benchmark) → The Catch → Binary 2-Word Question + Visual Loop`.
4. **One Graphic Idea Per Screen (Including Frame 1):** Frame 1 = focal visual + Hook text ONLY (zero duplicate top status tags or card headers). Kill 50/50 beige split-screen dead zones permanently.
5. **Zero Scraped/Cropped Junk or Visual Mismatches:** Ban raw clips with cropped edge text, clipped nav bars, or off-topic B-roll. Every visual must prove the exact spoken word; recreated editorial UI cards must carry subtle source attribution and never imitate an official alert/notice.
6. **Kinetic Studio Typography (`_lib/captions.js` v2.0):** Scene-integrated `>= 68px` typography (mixed weight, *italic*, inverted highlight boxes, inline SVG brand logos, zero translucent pill clutter) inside YouTube Shorts safe zones (`top >= 16%`, `bottom >= 22%`, `right >= 14%`, `left >= 8%`).
7. **2.5D Motivated Motion (`_lib/motion.js` v2.0):** Varied grammar-matched transitions (`hardCut`, `shatterBreak`, `cardStackIn`, `zoomToHighlight`, `drawConnector`, `whipSlide`) with visual evolution every `1.5–2.5s`, zero looped clips, and zero static holds `> 3.5s`.
8. **Claim, Rights & AI Disclosure Ledger:** Every number/claim requires primary Source URL, date, exact allowed wording, proof asset, and confidence (`No source = remove claim`). Log rights for music, SFX, fonts, logos, and screenshots + YouTube AI disclosure decision.
9. **Staccato Elora Voice + Audible Silence/Dropout Contrast:** Short 3–6 word clauses (`af_heart`, `2.5–4 kHz` presence EQ), explicit `>= 0.25s` voice pause before Reveal, and `>= 0.30s` hard music dropout before Catch. Modern low-end electronic pulse (`22–25 dB` below voice; BANNED: `duru-ai-ep2-music.mp3`, `duru-reacts.mp3`).
10. **Evidence-Only QC (`evidence_qc.py`) & Post-Publish Learning Loop:** Zero Self-PASS. Draft Gate 2 requires attached 5-point safe-zone contact sheet, `390px` phone caption preview, measured isolated voice/music LUFS, `silencedetect`, sync drift (`<= 50 ms`), and storage check (`< 10 GB`). Log all 13 post-publish metrics into `experiments.json` (1 major variable per video).

## Active Regression Checks (Block Before Gate 1 & Gate 2)
- **No Split-Screen Beige Dead Zones:** Zero 50/50 top-video / bottom-cream layouts.
- **No Feature-List Overload:** Strictly `<= 3` proofs total; cut extra benchmarks/claims.
- **No Duplicate Frame 1 Info:** Focal visual + Hook text ONLY on Frame 1.
- **No Transition Spam:** Never use `cameraPan left` on every beat; rotate grammar `G1 → G2 → G3`.
- **No Unverified Claims or Self-PASS:** Missing source = delete claim; missing `evidence_qc.py` artifacts = instant Gate 2 REJECT.
