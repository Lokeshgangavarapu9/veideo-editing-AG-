# Quality Gate (Hard Checks Before Export)

Run this gate against `00_PRODUCTION_SYSTEM/MASTER_PRODUCTION_STANDARD.md` and the per-video approved `BRIEF.md` before finalizing any export in `05_exports/`.

## 1. Story, Evidence & Rights Checks
- [ ] Approved Gate 1 research packet exists in `02_references/research/`; all claims and source URLs match it.
- [ ] **Hook Visual Promise (`0:00–0:02`):** Opens on the most visually surprising, unmistakably relevant subject, action, or contradiction—not a generic title card or unrelated clip.
- [ ] **Beat-to-Proof Fit:** Every visual proves or advances the exact line being spoken (no decorative detours or back-to-back identical charts without new story turns).
- [ ] **Rights & Source Hygiene:** Every external asset has a logged `rights_status` (`press_kit_permitted`, `open_license_mit_cc`, `original_capture`, `permission_verified`, or `editorial_screenshot_fallback`), credited in `SHORT_INFO.md`. **Zero** third-party commentary YouTuber faces, voices, or clips.
- [ ] **Selective AI Restraint:** Photorealistic AI visuals are `0–3` max and used only where no real visual exists and the beat genuinely needs one.
- [ ] **1-Second Mobile Readability:** Screenshots/diagrams highlight one clear fact (`>= 36–48px` on `1080×1920`, crisp dark `#111111` ink, `mix-blend-mode: multiply` highlights, `>= 40px` word-edge margin).
- [ ] **Payoff Ending:** Lands a genuine implication or sharp question, not a hollow summary card.

## 2. Motion, Captions, Voice & Audio Checks
- [ ] **Brand Framing & Zero Blank Text-Card Walls:** Warm editorial palette (`#F6F1EA` / `#F3ECE4`), zero pink haze over video, zero flat `#FFFFFF` flashes, zero small `980×800px` floating boxes, zero raw Three.js primitives, and **zero multi-second plain-cream text-only walls** (use graphical visual intros like maps/switches, real official YouTube demo backdrops, and colorful brand/app logo popups synced word-by-word whenever naming apps/brands).
- [ ] **Motivated Motion (`_lib/motion.js`):** Seekable GSAP timeline; camera moves (push, pan, track, ramp) follow the focal subject and settle cleanly; direct cuts and intentional stillness are allowed—no artificial effect spam.
- [ ] **Dynamic `72–96px` Captions (`_lib/captions.js`) & Safe Zones:** Word/phrase-synced 1–3 word captions stay inside `top >= 18.5%`, `bottom >= 24.5%`, `sides >= 9%`, with zero overlap at peak scale, zero duplication of visible hero titles, and stay active all the way through the closing CTA line.
- [ ] **Bold Voice Performance (Elora):** Full voiceover listened to and verified for loud, forward, confident presence (`2.5–4 kHz` vocal presence EQ + `-22` to `-25 dB` BGM ducking under speech), natural per-line `speed` (`0.98–1.12`) & `emphasis`, and clean pronunciation.
- [ ] **Intentional Sound Mix:** Sleek modern BGM (BANNED: `duru-ai-ep2-music.mp3`, `duru-reacts.mp3`), selective purposeful SFX (`sfx: null` allowed; `>= 80 ms` spacing; sync-offset aligned), `~ -14.0 LUFS` integrated, `<= -0.9 dBTP`, and audible dynamic contrast (`LRA >= 2.5 LU` recommended).

## 3. Whole-Video Proxy, Numeric QA Gate & Technical Delivery Checks
- [ ] **Numeric QA Gate (`qa_gate.py`) PASS:** `python 00_PRODUCTION_SYSTEM/qa_gate.py <video.mp4>` returns `PASS` in `qa_gate.json` (`0` black frames, `0` freezes, `near_static_pct <= 20%`, `low_motion_pct <= 45%`, `longest_low_motion_run_s <= 2.5s`, `first_1s_mean_diff >= 1.0`, `LUFS` & `dBTP` in range).
- [ ] **Pre-Render `--draft` Proxy Inspected:** Whole-video low-res proxy (`render_video.py --draft`) watched at normal speed + dense contact sheet (`1–2s` intervals + every scene boundary + final `1.5s` payoff frame of every video clip) verified before final render.
- [ ] **Final MP4 Inspected:** Exact final MP4 verified for `1080×1920` (Shorts) / `1920×1080` (Long), `60 fps` (or `30 fps` documentary), `yuv420p` TV range + explicit BT.709 tags, `AAC 48 kHz` stereo, and `qa_gate.json` PASS.
- [ ] **Export Bundle & Storage Hygiene:** `05_exports/shorts/YYYY-MM-DD/` contains `<slug>.mp4`, `thumbnail.png` (`>= 40px` word-edge margins), and `SHORT_INFO.md`; temp clips deleted and `auto_cleanup.py --keep 5` + `04_projects/` pruned to 5 (`< 10 GB` total).
