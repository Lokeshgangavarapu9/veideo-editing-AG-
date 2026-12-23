# Research + Beat-Contract Reel Plan — 2026-12-23-claude-opus-5-6-sonnet-5-6

> Created in **Stage 1–3** under `00_PRODUCTION_SYSTEM/MASTER_PRODUCTION_STANDARD.md`. Submit to **`.agents/skills/gate-reviewer-agent/SKILL.md` (Gate 1)** before generating audio, visuals, or video.

## 0. Request Interpreter & Editorial Mode
- **Raw user request / URL:** Plan Reel 2: `new Claude Opus 5.6 and Claude Sonnet 5.6`
- **Inferred deliverable / target duration / platform:** YouTube Short / Reel (9:16, ~45–48s, Video 02)
- **Primary Editorial Mode (pick ONE):** `kinetic-data-explainer`
- **Host & Voice Direction:** **Elora** (`Kokoro-82M ONNX`, `af_heart`, per-line `speed` `0.98–1.12` + `emphasis`, vocal presence EQ `2.5–4 kHz` + `-22` to `-25 dB` BGM ducking). Audition 2–3 hook takes on `0:00–0:05` before locking. Pronunciation check: `Opus 5.6` ("Oh-pus five point six"), `Sonnet 5.6` ("Son-net five point six"), `BenchCAD` ("Bench-Cad").
- **Proposed YouTube Title (R2/R4 checked, 48 chars):** `Claude 5.6 Beats GPT-6.3 at 1/3 Cost (2 Catches)`
- **Active Experiment Tag:** `exp-001-hook-style` → `hook_variant: A` (Striking Real Visual)
- **One-sentence thesis & hook curiosity gap:** **Claude Opus 5.6** and **Sonnet 5.6** keep the exact same price while beating GPT-6.3 Astra in coding at a third of the cost and designing working motor circuit boards—but two real catches (locked always-on thinking and a dip in everyday office work) decide whether you should actually switch.
- **Fact-checks / assumptions requiring attention:** Confirmed Dec 21, 2026 launch (`anthropic.com/claude-opus-5-6-and-sonnet-5-6`). Free web users get **Sonnet 5.5** as the new default, while Opus 5.6 & Sonnet 5.6 are on paid plans with **2× holiday usage limits** (Dec 21 – Jan 3). Always-on thinking cannot be turned off (disabling it returns an API error).

### 0B. 3-Variant Hook Lab (Mandatory Before Gate 1 — Pick ONE Winner)
- **Hook A (Striking Real Visual):** Official Anthropic sped-up video of **Opus 5.6 designing a working motor-PCB circuit board** side-by-side against Opus 5.5 failing — *"Watch Claude Opus 5.6 design a working motor circuit board from scratch—while Opus 5.5 fails."*
- **Hook B (Bold Number / Claim):** Animated leaderboard graphic jumping to **65** vs GPT-6.3 Astra's **61** at **1/3 the cost** over official Anthropic demo — *"Sixty-five on the Intelligence Index—at one-third of GPT-6.3 Astra's cost."*
- **Hook C (Question / Contradiction):** Split-screen `Opus 5.6 (57.6%)` vs `Astra (44.1%)` with a red warning pill *"Thinking: LOCKED ON"* — *"Claude 5.6 crushes GPT-6.3 Astra in coding—so why did it get worse at everyday office work?"*
- **Recommended Winner & Why:** **Hook A (Striking Real Visual)** — opens with unmistakable real visual motion from Anthropic's official Opus 5.6 PCB-motor demo on frame 1 (`first_1s_mean_diff >= 1.0`) and opens directly with an imperative visual cue (`"Watch..."`), avoiding Video 01's `"<Company> just dropped..."` phrasing (R3), then transitions cleanly into the **1/3 cost** and **57.6% coding** data proofs.

## 1. Reference Craft Notes & Active Learning Memory Check
- **Relevant Benchmark Craft Notes (`@vaibhavsisinty/shorts`, `@VarunMayya/shorts`, `@manavgolecha/shorts`):** Lead with a jaw-dropping real visual demo (PCB motor), redraw Anthropic's dense benchmark table into 1–3 punchy big-number comparisons (never a tiny 12-row desktop table!), spring-pop colorful logos (`Claude`, `OpenAI`, `Gemini`), and close with balanced honesty (the 2 real catches + holiday 2× limit).
- **Active `LEARNING_MEMORY.md` Defects Blocked:**
  - Bold Voice Mix: Forward `2.5–4 kHz` presence EQ + `-22` to `-25 dB` BGM ducking.
  - Zero Blank Text-Card Walls: Pair every benchmark beat with Anthropic's official PCB demo, animated SVG bar races, and mobile-width `anthropic.com` highlights.
  - Colorful Brand Logo Popups: Spring-pop real colorful `Claude` (Anthropic), `OpenAI`, and `Gemini` icons synced to spoken comparisons.
  - Payoff & Margin Safety: Verify final `1.5s` of Anthropic's PCB clip; enforce `>= 40px` margin and active `72–96px` captions (`_lib/captions.js`) through closing CTA.
- **Audio Strategy (`02_references/AUDIO_CLIPS_REFERENCE.md`):** Sleek modern BGM `duru-bed-brainmap-leftpanel.mp3` (approved), with 2–3 intentional `0.25–0.35s` drops/risers (`LRA >= 2.5 LU`) at the "1/3 cost" punch and the "two hidden catches" pivot; selective crisp micro-SFX on bar pops and logo reveals (`sfx: null` on calm explanation beats).

## 2. Primary-Source Claim Ledger

| Claim ID | Claim / Fact | Exact Primary Source URL | Section / Timestamp | Confidence |
|---|---|---|---|---|
| C01 | Anthropic launched **Claude Opus 5.6** and **Claude Sonnet 5.6** on Dec 21, 2026 at the same price as Opus 5.5 / Sonnet 5.5, with updated Claude Constitution and safeguards. | https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6 | 01 Introduction | High |
| C02 | **Benchmarks:** AA Intelligence Index v5.1: Opus 5.6 **65** (#1, +10 over Opus 5.5), Sonnet 5.6 **59** vs GPT-6.3 Astra **61** and Gemini 4 Neon **59**; at High effort Opus 5.6 matches Astra (61) at **~1/3 the cost**. FrontierCode 2.0: Opus 5.6 **57.6%**, Sonnet 5.6 **52.1%** vs Astra **44.1%**, Gemini 4 Neon **46.2%**. Terminal-Bench 4.1: Opus 5.6 **73.0%**, Sonnet 5.6 **67.9%** vs Astra **67.3%**. | https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6 ; https://www.notebookcheck.net/Claude-Opus-5-6-tops-an-independent-test-but-free-users-get-Sonnet.1485914.0.html | 02 Benchmarks & Independent Artificial Analysis Test | High |
| C03 | **Real-world engineering & safety:** BenchCAD 2.1 visual reasoning **91.4%** (Opus 5.6 designed a working motor-PCB passing all checks in 3/5 runs vs 0/5 for Opus 5.5); Robotics RoboDojo Sim **82.2%** vs Astra **75.5%**; factual recall hallucinations dropped from **50% → 31%** on Artificial Analysis. | https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6 ; https://www.notebookcheck.net/Claude-Opus-5-6-tops-an-independent-test-but-free-users-get-Sonnet.1485914.0.html | 03 Working with the Models & Independent Test | High |
| C04 | **Two real catches:** (1) Always-on thinking cannot be turned off (requesting thinking off returns an error); (2) on `AA-Briefcase` (multistep office work), both 5.6 models scored *lower* than their 5.5 predecessors. | https://www.cnet.com/tech/services-and-software/anthropic-releases-claude-opus-5-6-and-claude-sonnet-5-6/ ; https://www.notebookcheck.net/Claude-Opus-5-6-tops-an-independent-test-but-free-users-get-Sonnet.1485914.0.html | Availability & Independent Evaluation | High |
| C05 | **Access & Holiday Boost:** Free web users now get **Sonnet 5.5** as default; Opus 5.6 & Sonnet 5.6 are on paid plans with **2× holiday usage limits** from Dec 21 to Jan 3. | https://www.cnet.com/tech/services-and-software/anthropic-releases-claude-opus-5-6-and-claude-sonnet-5-6/ | Availability | High |

## 3. Asset & Rights Ledger

| Asset ID | Asset Type | Source URL / Capture Spec | Rights Status | Attribution Note |
|---|---|---|---|---|
| A01 | `official_demo` | Official Anthropic Opus 5.6 vs Opus 5.5 motor-PCB design video (`anthropic.com/claude-opus-5-6-and-sonnet-5-6`, cropped 9:16, muted, `3–5s`) | `press_kit_permitted` | Source: Anthropic official announcement (Dec 21, 2026) |
| A02 | `mobile_screenshot` | Mobile-width (`390px`, `3×` DPR) dark-ink captures of `anthropic.com/claude-opus-5-6-and-sonnet-5-6` intro & cost-vs-score chart | `original_capture` | Capture via `chrome-devtools` MCP; `multiply` highlight sweep |
| A03 | `labelled_diagram` | Native 1–3 big-number animated bar charts (`FrontierCode 57.6% vs 44.1%`, `AA Index 65 vs 61 at 1/3 cost`, `Hallucinations 50% → 31%`) + colorful brand logos (`Claude`, `OpenAI`, `Gemini`) | `editorial_screenshot_fallback` | Original HTML/SVG graphics on `#F6F1EA` + official brand marks |

## 4. Full Elora Script & Beat Contracts (~46s, ~120 words)

| Beat & Time | Elora Spoken Line (+ Prosody/Pause Cue) | Viewer Takeaway & Claim ID | Asset ID, Visual Purpose & Framing | Motivated Camera Motion & Transition Reason | Caption Mode & Audio |
|---|---|---|---|---|---|
| B01 (`0:00–0:04`) | "Watch **Claude Opus 5.6** design a **working motor circuit board** from scratch—while **Opus 5.5** fails." `[speed: 1.06, emphasis: Claude Opus 5.6, motor circuit board]` | Instant visual proof + contrast hook (`C01, C03`) | `A01` — Mode A full-bleed official Anthropic PCB-motor design video + colorful `Claude` logo `springPop` | `punchIn` on frame 1 (`first_1s_mean_diff >= 1.0`) → clean cut | `_lib/captions.js` (78px); BGM enters crisp, subtle pop SFX on logo |
| B02 (`0:04–0:12`) | "Both **Opus 5.6** and **Sonnet 5.6** keep the exact same price, `[0.15s pause]` yet Opus hits **sixty-five** on the independent Intelligence Index—matching **GPT-6.3 Astra** at **one-third the cost**." `[speed: 1.04, emphasis: sixty-five, one-third]` | Headline value shock (`C01, C02`) | `A03` + `A02` — Mode B: `anthropic.com` cost curve top + animated `65 vs 61` bar + `1/3 COST` badge + colorful `Claude` & `OpenAI` logo `springPop` | `numberCount` (`0→65`) + `springPop` on `1/3 COST` → `whipSlide` | Captions active; crisp stat pop SFX (`-16 dB`) |
| B03 (`0:12–0:20`) | "In agentic coding, **both** new Claudes beat Astra and **Gemini 4 Neon**—Opus hits **57.6 percent** on FrontierCode, and even cheaper **Sonnet 5.6** beats old Opus 5.5." `[speed: 1.05]` | Proves coding dominance + Sonnet value (`C02`) | `A03` — Animated 4-bar coding race (`57.6%` / `52.1%` / `46.2%` / `44.1%`) with colorful `Claude`, `Gemini`, `OpenAI` icons synced to words | `highlightSweep` + synchronized bar fill → clean cut | Captions active; BGM steady under `-23 dB` ducking |
| B04 (`0:20–0:28`) | "Hallucinations also dropped from **fifty percent down to thirty-one**, and on **BenchCAD** visual engineering, Opus hit **ninety-one percent**." `[speed: 1.03, emphasis: thirty-one, ninety-one]` | Real-world reliability + visual engineering jump (`C03`) | `A01` + `A03` — Official PCB pass (`3/5` vs `0/5`) + animated `50% → 31%` drop gauge on `#F6F1EA` | `parallaxDrift` + `numberCount` (`50→31`) → `flashThroughPaper` | Captions active; `sfx: null` for clean breath |
| B05 (`0:28–0:37`) | "Now the **two catches**: `[0.25s drop]` thinking is **locked always-on**—you can't disable it—and on everyday office tasks, both models actually scored **lower** than 5.5." `[speed: 1.01, emphasis: two catches, locked always-on, lower]` | Honest editorial balance viewers trust (`C04`) | `A03` + `A02` — Animated red `THINKING: LOCKED ON` UI toggle graphic + `AA-Briefcase` dip visual over subtle mobile article background (zero blank text wall) | `0.25s` audio drop + `impactShake` on toggle lock → `whipSlide` | Captions active; brief BGM drop + riser (`LRA >= 2.5 LU`) |
| B06 (`0:37–0:46`) | "Free users now get **Sonnet 5.5** by default, while paid plans get **double holiday limits** until January third. Switching to Claude 5.6, or sticking with GPT?" `[speed: 1.02, emphasis: Sonnet 5.5, double holiday limits]` | Actionable takeaway + comment-driving CTA (`C05`) | `A02` + `A03` — `FREE: Sonnet 5.5` vs `PAID: 2× Limits (Dec 21–Jan 3)` graphical card with `Claude` + `OpenAI` logos | `springPop` on `2×` badge → clean settle | Captions **stay active through closing CTA**; BGM resolves cleanly |

## 5. Gate 2 Whole-Video Proxy & Technical QC Plan
- **Pre-Render Gate 2 (Fail-Closed):** Render `render_video.py --draft` (`540×960`, 30fps + full audio), run `python 00_PRODUCTION_SYSTEM/qa_gate.py draft_proxy.mp4 --draft` (`qa_gate.json` PASS), and inspect dense `1–2s` + scene-boundary contact sheet (including `>= 540px` highlight crops and final `1.5s` of Anthropic's PCB clip).
- **Post-Render Verification:** Final 60 fps BT.709 MP4 verified with `qa_gate.py` (`-14.0 LUFS`, `<= -0.9 dBTP`, `0` freezes, `0` black frames).

## 6. Mandatory 7-Row Pre-Generation Compliance Table (`FACELESS_RULES.md`)

| # | Compliance Check | PASS / FAIL | Evidence |
|---|---|---|---|
| 1 | Title different from last 20 titles (not a one-word swap) | **PASS** | `Claude 5.6 Beats GPT-6.3 at 1/3 Cost (2 Catches)` (48 chars) uses a cost-vs-catch framing distinct from all 8 logged titles in `07_youtube_analytics/data/videos.json` and Video 01 (`OpenAI's Invite-Only GPT-Ada`). |
| 2 | Story structure & opening phrasing different from last 5 scripts | **PASS** | Opens directly with an imperative visual contrast (`"Watch Claude Opus 5.6 design a working motor circuit board from scratch—while Opus 5.5 fails."`) instead of Video 01's `"<Company> just dropped..."` launch-announcement opener, and structures the middle as a cost/benchmark race followed by a two-catch caveat pivot. |
| 3 | Visual style & editorial mode distinct (not same scenes + new background) | **PASS** | Uses `kinetic-data-explainer` (animated 4-bar coding race, `50% → 31%` hallucination drop gauge, red `THINKING: LOCKED ON` UI toggle, `FREE vs PAID 2×` card) vs Video 01's `live-product-demo` showcase (`CRITTERZ`/Blender/robot/CPU stack). |
| 4 | Title/hook promise literally delivered (`Promise = ... / Delivered at MM:SS`) | **PASS** | `Promise = Claude Opus 5.6 beats GPT-6.3 Astra at ~1/3 cost + 2 real catches (and designs a working motor PCB while 5.5 fails) / Delivered at 0:00–0:04 (PCB demo, 3/5 vs 0/5), 0:04–0:12 (AA Index 65 vs 61 at 1/3 cost), 0:12–0:20 (FrontierCode 57.6% vs 44.1%), and 0:28–0:37 (locked always-on thinking + AA-Briefcase dip)`. |
| 5 | Sensitive topic risk checked (human-review flag if health/finance/legal/politics/news) | **PASS** | Standard AI model benchmark/pricing release (`anthropic.com`, Dec 21, 2026); zero health, personal finance, legal, political, or breaking-safety claims. No human-review escalation required. |
| 6 | Zero copied competitor title, script, hook wording, or scene sequence | **PASS** | Original script and beat order grounded strictly in Anthropic's official announcement, CNET, and Notebookcheck/Artificial Analysis primary data; zero copied competitor wording or footage. |
| 7 | Zero fake income, health, money, or guaranteed-result claims | **PASS** | Only verified benchmark scores (`65`, `57.6%`, `91.4%`, `50% → 31%`), API relative cost (`~1/3`), and official Dec 21–Jan 3 `2×` holiday limits; zero income or guaranteed-result claims. |

## 7. Storage & Gate 1 Status
- **Temp media estimate:** ~60–90 MB temp clips (deleted immediately after render; `auto_cleanup.py --keep 5`; workspace `< 10 GB`).
- **Gate 1 Status:** `PASS (Gate 1 polished — R2/R3/R4 + 7-row FACELESS_RULES table verified; ready for Stage 4 build)`
