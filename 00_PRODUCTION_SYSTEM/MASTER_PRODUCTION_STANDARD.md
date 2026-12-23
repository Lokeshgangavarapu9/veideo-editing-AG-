# Master Production Standard v2.1 — Fail-Closed Studio Architecture (Elora / `@eliora-h2z`)

> **Rule Hierarchy:**
> 1. **`00_PRODUCTION_SYSTEM/MASTER_PRODUCTION_STANDARD.md`** *(this file — v2.1)*
> 2. **`01_channel_brand/FACELESS_RULES.md`** *(R1–R12 monetization & anti-sameness guardrails)*
> 3. **Two Isolated Research Routes → One Production Merge Gate:**
>    - Research Isolation: `02_references/ROUTE_1_VISUAL_QUALITY.md` (Visual/Audio craft ONLY) and `02_references/ROUTE_2_AI_CONTENT_NEWS.md` (AI News demand/monetization ONLY).
>    - **Production Merge Gate:** Every video MUST pass a single pre-storyboard Merge Gate combining Route 2 topic demand + Route 1 visual grammar + `FACELESS_RULES.md` R1–R12 (audited against last 20 planned/published videos) + active analytics experiment variable.
> 4. **`00_PRODUCTION_SYSTEM/EVIDENCE_QC_AND_BUDGET.md`** *(NO Self-PASS; evidence required for every check)*

---

## Non-Negotiable Production Rules (v2.1)

1. **Max 3 Proofs Per Short (40–44s Target):** Never turn a Short into a 6-item feature list. Structure: `Cold Open Result → Old Problem → Reveal → 3 Proofs Max (or 2 Proofs + 1 Single Benchmark) → The Catch → Binary Question + Visual Loop`.
2. **One Graphic Idea Per Screen (Including Frame 1):** Never duplicate the same fact across a top status tag, card header, and caption.
3. **3 Rotating Visual Grammars (Anti-Sameness):** Rotate across **G1 (Light Studio Card Stage)**, **G2 (Full-Screen Proof UI)**, and **G3 (Dark Terminal & Diagram Stage)** with distinct transition sets (`hardCut`, `shatterBreak`, `punchIn`, `zoomToHighlight`, `drawConnector`, `whipSlide`—never `cameraPan left` on every beat). Audit title, hook structure, visual grammar, music, and CTA against the **last 20 planned/published videos**.
4. **Claim, Rights & AI Disclosure Ledger Required Before Approval:** Every number and claim needs a verified primary source URL, date, exact allowed wording, proof asset, and confidence. **No source = remove claim.** Log rights for music, SFX, fonts, logos, and screenshots, plus explicit YouTube AI-content disclosure decision. Recreated UI must never imitate an official notice in a misleading way.
5. **Shorts vs. Long-Form Business Discipline:** Shorts drive **discovery & subscriber growth** (`~$0.02–$0.20` est. Shorts RPM); serious revenue comes from long-form, affiliates, sponsors, or digital products.
6. **Evidence-Based QC Only (Zero Self-PASS):** No rule may be marked `PASS` prior to rendering. Draft approval requires attached contact sheet (`0s, 1s, 3s, midpoint, final`) with safe-zone overlay, `390px` phone-size caption preview, measured audio report (voice LUFS, music LUFS under voice, integrated LUFS, true peak dBTP, silence-gap verification, phone-speaker intelligibility), caption sync drift check, render time, output MP4 size, and project asset size.
7. **Post-Publish Learning Loop:** Log every upload in `07_youtube_analytics/data/experiments.json` with `hook_type`, `first_frame_type`, `visual_grammar`, `music_track`, `cta_type`, `one_variable_changed`, and post-publish metrics (`views`, `retention`, `AVD`, `shares`, `saves`, `comments`, `subs_gained`). Change **one major variable per video**.
8. **Storage & Render Budget:** Strictly `< 10 GB` total workspace; draft proxy `< 8 MB`; final Short `< 40 MB`; per-project `assets/` `< 120 MB`; prune temp files immediately after verified export (`auto_cleanup.py --keep 5`).
