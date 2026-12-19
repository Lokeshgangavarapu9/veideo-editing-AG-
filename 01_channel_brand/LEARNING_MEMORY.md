# Active Learning Memory (1-Page Taste & Craft Principles)

> Read in **Stage 0** before planning. Dated post-mortems and one-off incidents live in `01_channel_brand/LESSONS_LEARNED.md`; this file holds only `<= 10` validated, repeatable principles plus active numeric regression checks.

## 10 Core Taste & Storytelling Principles

1. **Hook in Frame 1, Proof by 0.8s:** Run the **3-Variant Hook Lab** (`A`: striking real visual, `B`: bold number/claim, `C`: question/contradiction) at Gate 1. Put the strongest real clip or visual in `0–3s` (data cards come after), with immediate motion (`first_1s_mean_diff >= 1.0`) and `thumbnail.png` reusing the same real visual.
2. **One Editorial Mode, Zero Template Theater:** Follow `00_PRODUCTION_SYSTEM/MASTER_PRODUCTION_STANDARD.md` as single source of truth. Pick **one primary editorial mode** per video (`live-product-demo`, `documentary-editorial`, `kinetic-data-explainer`, `creator-led-commentary`, or `cinematic-conceptual`)—never force identical A→B→A→C templates or arbitrary clip/SFX quotas.
3. **Directed Motion on Seekable GSAP Timelines:** Always build on `04_projects/_lib/motion.js` (`punchIn`, `whipSlide`, `springPop`, `numberCount`, `cursorFollowPan`, `parallaxDrift`, `impactShake`, `highlightSweep`, `flashThroughPaper`) so `window.renderAt(t)` stays deterministic and dead holds stay `<= 2.5s` (`near_static_pct <= 20%`).
4. **1-Second Mobile Proof-Fit:** Isolate one readable fact per beat. Redraw dense tables natively as 1–3 big numbers; frame screenshots at `390–430px` (`3×` DPR, dark `#111111` ink, `mix-blend-mode: multiply` over `#F6F1EA` warm paper, `>= 40px` word-edge margins).
5. **72–96px Punchy Captions, Never Duplicated:** Use `04_projects/_lib/captions.js` (1–3 words per page, active-word highlight, safe zones `top >= 18.5%`, `bottom >= 24.5%`, `sides >= 9%`) and suppress captions whenever they repeat a visible headline or quote.
6. **Permanent Visual & Sourcing Bans:** Zero pink haze over video, zero flat `#FFFFFF` flashes, zero pitch-black HUDs, zero `980×800px` floating boxes with dead space, zero raw Three.js primitives, and **zero third-party commentary YouTuber clips/faces/voices**. Photorealistic AI fallbacks strictly `0–3` max only where no real visual exists.
7. **Rights-Logged Beat Contracts:** Every beat maps `spoken_line` → `viewer_takeaway` → `claim_id` → `asset_id` + explicit `rights_status` (`press_kit_permitted`, `open_license_mit_cc`, `original_capture`, `permission_verified`, or `editorial_screenshot_fallback`).
8. **Shaped Elora Voice Prosody:** Keep female **Kokoro-82M ONNX** (`af_heart` / `af_bella` / `af_nova`) via `segments.schema.json` with per-line `speed` (`0.98–1.12`) and `emphasis` words. Trim silence only at segment edges—never amplitude-trim mid-phrase—and audition 2–3 takes for the first 5 seconds.
9. **Audio Contrast Over Flat Loudness:** Master to `-14.0 LUFS` / `<= -0.9 dBTP`, but build **2–3 intentional 0.25–0.35s drops, silences, or risers** (`LRA >= 2.5 LU` target) using approved sleek BGM (**BANNED:** `duru-ai-ep2-music.mp3`, `duru-reacts.mp3`) and selective SFX (`sfx: null` allowed).
10. **Fail-Closed Numeric Gate 2 & Storage Hygiene:** Render a fast `--draft` proxy (`540×960`, 30 fps) and require `python 00_PRODUCTION_SYSTEM/qa_gate.py --draft` to PASS alongside a dense `1–2s` contact sheet (including final `1.5s` of every embedded clip) before final 60 fps BT.709 render. Run `auto_cleanup.py --keep 5` and keep `04_projects/` pruned to 5 folders (`< 10 GB`).

## Active Regression Checks (Check Before Gate 1 & Gate 2)
- Visually inspect the **final `1.5s` payoff frames** of every embedded video clip (prevents dark/black UI modals at climax).
- Enforce `>= 40px` margin on all follow-cam pans and `thumbnail.png` crops (prevents mid-word edge clipping).
- Never stack consecutive identical chart/card compositions without a real story turn or source proof between them.
