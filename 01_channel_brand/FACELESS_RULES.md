# Faceless YouTube Channel Compliance Rules (`FACELESS_RULES.md`)

> **Channel:** Elora (`@eliora-h2z`) · **Location:** `01_channel_brand/FACELESS_RULES.md`
> **Mandatory Read:** Read this file before **topic selection, script, title, thumbnail, visual generation, and upload metadata** for every video (enforced at **Stage 1 `research`** and **Gate 1 `gate-reviewer-agent`**).
> **Source Reference:** *"YouTube's NEW Rules Are KILLING Faceless Channels (Do This Fast)"* (`https://www.youtube.com/watch?v=XvJb8liRYV0`), cross-checked against official YouTube Channel Monetization / Inauthentic Content Policy (July 2025 rename + July 2026 categories) and YouTube Partner Program eligibility rules (including Feb 1, 2027 threshold update).

---

## Core Understanding

- **R1 — Sameness Is the Enemy (Not AI or Faceless):** YouTube does **not** ban AI tools, AI voices, or faceless channels. Its **Inauthentic Content** policy demonetizes channels whose videos look mass-produced, template-made, or repetitive. If our last 5 videos look interchangeable in title, structure, narration, and visuals, we are at risk.
- **How This Works With `07_youtube_analytics/`:** Analytics (`reports/next_video.md` & `reports/benchmarks.md`) finds **demand and retention signals**. `FACELESS_RULES.md` governs **how we execute differently** so the channel stays monetizable. Never let an outlier topic override R2–R5.

---

## Hard Rules (Patterns 1–4 + AI Monetization)

- **R2 — Pattern 1 (No Recycled Title Formula):** Never repeat the same title template over and over with only one noun, brand, or number swapped. Check every new title against the **last 20 titles** (`01_channel_brand/CONTENT_SCHEDULE.md` & `07_youtube_analytics/data/videos.json`) and vary angle, structure, and promise.
- **R3 — Pattern 2 (No Same Story, Different Background):** Never reuse the same narration template, opening phrasing (e.g., repeating `"<Company> just dropped <Model>..."` back-to-back), beat order, or scene sequence with only the topic or background swapped. Vary editorial mode (`live-product-demo`, `kinetic-data-explainer`, `documentary-editorial`, etc.), narrative arc, and visual rhythm across consecutive videos. Competitor outlier *topics* are allowed; copying competitor titles, scripts, hook wording, or scene order is **banned**.
- **R4 — Pattern 3 (Zero Unfulfilled Clickbait Promises):** Title and thumbnail must promise **only** what the video literally proves and delivers. Before final render and upload, log:
  `Promise = <exact title/hook claim> / Delivered at timestamp = <MM:SS–MM:SS>`
  If there is no verified delivery timestamp (or if a word like *"Secret"* exaggerates a public *"Invite-Only"* announcement), rewrite the title or script before generating.
- **R5 — Pattern 4 (Sensitive Topics Flagged for Human Review):** Faceless AI content on sensitive topics—especially **health/medical, personal finance/money claims, legal, politics, or breaking safety/news** (and any AI persona posing as an expert)—faces heightened monetization scrutiny. Never auto-publish; flag for explicit human review with a one-line risk note. Never make false health, income, news, or safety claims for clicks.
- **R6 — AI Monetization Discipline:** Keep AI in the production workflow, remove repetition. Disclose realistic altered/synthetic visuals in YouTube Studio when applicable (`Attributes → Altered content`).

---

## Business & Channel Strategy Rules

- **R7 — Do Not Depend Only on Ad Revenue:** Ad revenue can pause after a single policy review. Plan long-term diversification (e.g., digital products, community, or services) when the channel matures, but **never** invent products, prices, income claims, or sales promises in scripts or descriptions.
- **R8 — Dubbing Over Duplicate Re-Uploads:** Proven original videos can be dubbed for other language audiences to expand reach. Prefer adding a dubbed audio track to the **same video** where supported; never re-upload the same video repeatedly as duplicate uploads.
- **R9 — Timing & YPP Threshold Reality (Feb 1, 2027):** Starting **February 1, 2027**, YouTube officially raises new-applicant YPP ad-revenue thresholds from `4,000 watch hours / 10M Shorts views` to **`8,000 qualified watch hours (365 days)` or `20M qualified Shorts views (90 days)`** (still `1,000` subscribers; Tier 1 fan funding/Shopping remains `500 subs + 3,000 watch hours or 3M Shorts views`). Treat this as motivation to ship quality consistently—**never** mass-produce low-difference slop to chase the date.
- **R10 — Format-Correct Monetization Goals:** Shorts Feed watch hours do **not** count toward the 4,000/8,000 long-form watch-hour threshold; Shorts qualify via **qualified Shorts views** (engaged public Shorts views in 90 days), while long-form videos qualify via public watch hours. Never use bots, fake engagement, bought views, or bought watch time.
- **R11 — Remonetization & Audit Protocol:** If monetization is ever paused or rejected, first audit existing uploads against **Patterns 1–4** and report which specific videos match which pattern. **Never** delete, private, or edit any published video without explicit user approval.
- **R12 — No Unverified Creator Claims:** Creator income examples ($50k/$20k/$15k/month), "11M views" claims, and the "480+ channels study" from reference videos are unverified creator claims—never repeat them as guaranteed results in titles, scripts, descriptions, or planning.

---

## Mandatory 7-Row Pre-Generation Compliance Table

Output this table inside every Gate 1 research packet (`02_references/research/<YYYY-MM-DD>-<slug>/README.md`) **before** generating audio, visuals, or final video:

| # | Compliance Check | PASS / FAIL | Evidence |
|---|---|---|---|
| 1 | Title different from last 20 titles (not a one-word swap) | | |
| 2 | Story structure & opening phrasing different from last 5 scripts | | |
| 3 | Visual style & editorial mode distinct (not same scenes + new background) | | |
| 4 | Title/hook promise literally delivered (`Promise = ... / Delivered at MM:SS`) | | |
| 5 | Sensitive topic risk checked (human-review flag if health/finance/legal/politics/news) | | |
| 6 | Zero copied competitor title, script, hook wording, or scene sequence | | |
| 7 | Zero fake income, health, money, or guaranteed-result claims | | |

**Fail-Closed Rule:**
- If **any** check is `FAIL` → **STOP** and fix that item before generating.
- If **2 or more** checks are weak/borderline → **DO NOT GENERATE**; propose a fresh angle or editorial mode first.
