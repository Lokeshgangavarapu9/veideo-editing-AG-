# Studio Rebuild Priority Matrix (100% Impact → 0.1% Micro-Polish)

Complete engineering & creative rebuild checklist for `equitypoint-reels` (`@eliora-h2z`), ordered strictly from highest retention/quality impact down to `0.1%` finishing details.

---

## P0 — Structural Foundation (40%–100% Impact)
1. **Two Isolated Reference Routes (No Cross-Comparison):**
   - **Preference 1 (`02_references/ROUTE_1_VISUAL_QUALITY.md`):** Visual quality, lighting, 2.5D motion, kinetic type, camera, and audio craft ONLY.
   - **Preference 2 (`02_references/ROUTE_2_AI_CONTENT_NEWS.md`):** High-view / high-RPM AI news topics, hooks, angles, and content strategy ONLY.
2. **Kill the 50/50 Split-Screen Beige Template:** Retire top-video / bottom-cream framing completely. Move to a unified `#F5F5F7` studio canvas with subtle dotted engineering grid and floating high-DPI UI/terminal/proof cards.
3. **Kill Feature-List Storytelling:** Enforce the 7-beat narrative arc (`Cold Open Result → Old Problem → Reveal → 3 Proofs Max → Hero Numbers → The Catch → Binary Question`) targeting **40–48 seconds**.
4. **Zero Scraped/Cropped Junk Footage:** Ban raw clips with cropped edge text (`"plex"`, `"t hinge"`), clipped nav bars, or mismatched B-roll (e.g., motherboard robot during piano line). Every visual must literally prove the exact spoken word.

## P1 — Visual Quality & Motion Engine (15%–40% Impact)
5. **Unified Elevation & Lighting System:** Consistent directional soft 3D drop shadows (`0 24px 60px rgba(0,0,0,0.14)`), `20px` card radius, and `1px` crisp borders across every floating card, terminal, and icon.
6. **2.5D Motion Camera (`04_projects/_lib/motion.js` v2.0):** Replace flat hard cuts with `cardStackIn`, `shatterBreak` (on the turn), directional `cameraPan`, `zoomToHighlight`, `drawConnector` (SVG concept diagrams), and `staggerBullets`.
7. **Strict 1.5–2.5s Visual-Change Ceiling:** Never loop the same clip twice. Never hold a static screen > 3.5s without an active zoom, pan, or highlight sweep.
8. **Kinetic Motion Typography (`04_projects/_lib/captions.js` v2.0):** Replace small low-position pill subtitles with scene-integrated black sans-serif mixing regular, **bold**, *editorial italic*, **inverted `#111111` highlight boxes**, and **inline brand logos**.

## P2 — Audio, Voice Cadence & Tension (5%–15% Impact)
9. **Staccato Voice Cadence (Elora):** Rewrite long compound sentences into punchy 3–6 word clauses with explicit `0.25–0.35s` silence gaps before the **Reveal** and before **The Catch**.
10. **Modern Low-End Electronic/Bass Music Bed:** Replace airy corporate pluck loops with a tight, modern bass/tech-trap pulse ducked `-22` to `-25 dB` under voice, with a **hard `0.3s` music dropout** right before *"The catch?"*.
11. **Purposeful Tactile SFX:** Riser into Reveal, glass/impact break on turn, soft whoosh on pans, crisp click/pop on highlights and bullets (`-14.0 LUFS`, `<= -1.0 dBTP`).

## P3 — Framing, Hierarchy & Retention Mechanics (1%–5% Impact)
12. **One Graphic Idea Per Screen:** Never stack top pill badges + progress bars + stat cards + captions together. One hero stat per screen.
13. **Mobile Safe-Zone Discipline:** Keep all focal visuals and kinetic text inside the center 55–65% safe zone (`top >= 16%`, `bottom >= 22%`, `sides >= 8%`) so YouTube Shorts UI never overlaps content.
14. **Binary 2-Word Comment CTA + Visual Loop:** Replace generic trust questions with a 2-word binary debate (`"Trust it or pass?"`) and visually bridge the final frame back to Frame 1 for seamless looping.
15. **R1–R12 Compliance (`01_channel_brand/FACELESS_RULES.md`):** Zero clickbait drift (`"invite-only"`, never `"secret"`), zero recycled openings vs. last 5 videos, mandatory 7-row compliance check.

## P4 — Craft & Polish (0.5%–1% Impact)
16. **Typography Kerning & Line-Height Tuning:** `-0.025em` tight display tracking, `1.18` line-height, and optical baseline alignment for inline SVG brand logos (`vertical-align: -0.12em`).
17. **Subtle Engineering Dot Grid Motion:** Drift the `#F5F5F7` dot grid slightly opposite the `cameraPan` direction (`0.3x` parallax speed) to sell 2.5D depth without distracting the eye.
18. **Color Restraint:** Strictly `#F5F5F7` canvas, `#111111` primary ink, `#0D1117` dark terminal cards, and **one** accent color (`#E85D04` or brand-specific accent) per video.

## P5 — 0.1% Micro-Polish (The "Why Does This Feel Expensive?" Layer)
19. **1–2 Frame Anticipation & Overshoot:** Micro `scale(1.03)` pop on active spoken power words and `back.out(1.7)` settle on hero icons.
20. **Audio Micro-Fades (`12–20ms`):** Eliminate digital clicks on music dropouts and SFX entrances/exits.
21. **Sub-Pixel Anti-Aliasing & 2× DPI Card Rendering:** Crisp `-webkit-font-smoothing: antialiased` and vector SVG icons (zero blurry PNG logos).
22. **Subtle Brand Watermark Anchor:** Clean, low-opacity (`0.22`) `@eliora-h2z` studio mark centered at the lower safe-zone edge—never competing with focal cards.
23. **Pre-Render Storyboard Lock:** Zero frames rendered until the full second-by-second storyboard table receives explicit `APPROVE`.
