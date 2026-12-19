# Master Production Standard — Professional Creator Editorial

## The default outcome

Create original, evidence-led, full-screen editorial videos with the clarity of strong creator explainers: a human story, real source material, deliberate visual hierarchy, restrained motion, and sound with contrast. Do not clone a particular creator’s footage, script, voice, recurring graphics, or signature sequence. Use references to learn measurable editorial principles.

## Non-negotiable editorial rules

1. **One visual thesis per video.** Choose one mode before scripting: creator commentary, interview/podcast breakdown, reported explainer, product/story demo, or cinematic concept. Do not mix several modes into a generic "AI news" skin.
2. **Multi-Clip Official Primary-Source Demo B-Roll (`15–25s` total / `35%–55%` of Reel) — NEVER reuse third-party commentary YouTubers.** When given a topic or reference URL, trace every **primary website, official launch/demo video, paper, repo, or original builder X post** where the work originated, and capture mobile-width (`390–430px`) dark-ink screenshots **plus `3–6` muted official demo clips totaling `15–25s` (`3–5s` avg, `6–7s` max per cut; `1.5–2.5s` real-demo hook teaser at `0:00–0:03`, physically cropped in FFmpeg with zero sidebars/baked-in captions, pre-extracted to smooth 60 fps sequences, credited in `SHORT_INFO.md`)**. **NEVER** embed a third-party commentary/news YouTuber's face, voice, or edited video inside our Short.
3. **Selective Photorealistic AI Fallback Only (`0–3` max, NEVER everywhere).** Use AI-generated images/video only when no real primary screenshot or official demo exists AND that beat genuinely needs a visual. Every AI visual must look photorealistic and natural (never fake/glossy AI slop), and clean Mode C kinetic typography/stats on `#F6F1EA` should carry proof beats rather than forcing an image onto every second.
4. **Host-Locked Golden Master 3-Mode Vertical Framing (`#F6F1EA`, ZERO Pink Haze Over Video, ZERO Floating Square Boxes).** Build every Short using **Mode A** (100% Full-Bleed Follow-Cam Hook & Visual Showcase), **Mode B** (55/45 Full-Width Edge-to-Edge Split-Stage with colored accent divider & progressive step pills on `#F6F1EA`), and **Mode C** (Full-Canvas Kinetic Editorial stats & 3-row summary card on `#F6F1EA`) with rich charcoal ink (`#1F1B18`). Never use flat sterile `#FFFFFF` voids, pitch-black themes, small `980×800px` floating boxes, or pink haze/blurry feather masks over video.
5. **Graphics explain; they do not decorate.** Every chart, highlighted quote, callout or transition needs a spoken or visual reason to exist. One focal hierarchy per shot: full-screen proof/subject first, highlight second, caption last.
6. **Pro Word-Synced Dynamic Captions (NOT static 4-second ALL-CAPS blocks).** Match the modern creator caption style of `@vaibhavsisinty/shorts` and `@VarunMayya/shorts`: render **word-by-word or tight 2–4 word phrase-synced captions** timed to Elora's exact spoken rhythm, with the **active spoken word** highlighted via smooth color/scale pop in clean modern typography (mixed-case or crisp editorial sans, zero dark boxes). Never freeze a static 2-line ALL-CAPS stamp for 4–5 seconds, and never duplicate the hero headline already visible on screen.
7. **Pacing follows comprehension.** Prefer 8–14 distinct story beats in 45–60 seconds. On silence beats, hold a sharp visual or 1–2 word punch (never a blank frame with a lone dot).
8. **Show before explaining.** First 1.5 seconds must contain a concrete visual event, result, or contradiction—not an abstract title card or decorative impact effect.
9. **Sleek modern BGM + clearly audible paired SFX (`-14 dB` to `-19 dB`).** Use sleek modern BGM (`duru-bed-rhythm-perspective.mp3`, `duru-bed-brainmap-leftpanel.mp3`, `duru-bed-frame-gap.mp3`; **BANNED:** `duru-ai-ep2-music.mp3`, `duru-reacts.mp3`). Pair every visual effect (whip-slides, zoom-punches, spring pops, counters, highlights, beat drops) with crisp local SFX (`-14 dB` to `-19 dB`, sync-offset aligned, `>= 80 ms` spacing — never buried below `-22 dB`).
10. **Autonomous Gate 1 & Gate 2 Review (`gate-reviewer-agent`).** Submit Stage 3 research packet (Gate 1) and Stage 4 Unified Full-Timeline Keyframes (Gate 2 — NO separate 10–12s proof video) to `.agents/skills/gate-reviewer-agent/SKILL.md`. Advance automatically on `APPROVE` (max 2 auto-fix retries; pause for human approval only if the user says `"manual gates"` or `ESCALATE_TO_USER`).

## Standard visual recipe

| Element | Default | Never default to |
|---|---|---|
| Canvas | **Warm textured editorial palette (`#F7EDE2` skin-cream / `#FCEEE8` soft blush / `#FAF0E6` peach / `#EDE7DF` warm stone) with subtle floating ambient glows & paper grain, 100% full-screen** | Flat sterile pure `#FFFFFF` blank pages, pitch-black/obsidian backgrounds, or small screen-in-screen floating cards |
| Motion | Full-screen smooth push, pan, crop zoom, subtle floating background depth, and marker highlight sweeps | Static flat backgrounds, constant shake, harsh particles, or every-cut whip |
| Captions & Type | **Pro word/phrase-synced dynamic captions** (2–4 words per beat, active-word color/scale pop, clean modern sans, warm ink `#1F1B18`, never repeating on-screen titles) | Static 4-second ALL-CAPS subtitle blocks, dark caption boxes, neon glows, or faux HUD type |
| Evidence | Original screenshots/data pulled directly from primary websites, papers, repos, and UIs (blended warmly into canvas) | Reused reference YouTuber clips or AI icons pretending to prove facts |
| Transition | Direct cut, J-cut/L-cut, subtle directional move | White flash, outdated loud whoosh, glitch, or boom on every beat |
| Grade | Warm, inviting, editorial light with natural paper grain and soft pastel depth | Flat clinical pure white, dark cyan/amber, or black-and-white template grade |

## Audio direction

- Narration is the lead. Use a natural tested voice (**Elora** — female Kokoro-82M `af_heart` / `af_bella` / `af_nova`); revise wording that sounds synthetic when read aloud.
- **Adaptive BGM:** Pick modern creator BGM from `02_references/AUDIO_CLIPS_REFERENCE.md` that adapts to Elora's pacing across 3+ energy states (hook → development drive → twist silence/drop → payoff lift). Avoid sleepy flat loops.
- **Clearly Audible Paired SFX (`-14 dB` to `-19 dB`) + Hero Accents:** Pair crisp local SFX (`whoosh-fast-medium`, `move-zoom-in`, `zip-in-medium`, `impact-light-hard`, `impact-medium-firm`, `writing-highlighter`, `bass-808-short`) at **`-14 dB` to `-19 dB`** with exact `sync` offsets and `>= 80 ms` spacing (never buried at `-25` to `-28 dB`).
- Master delivery near -14 LUFS integrated and <= -1 dBTP, with audible dynamic contrast.

## Technical baseline

- Reels: 1080x1920, 60 fps when motion benefits from it; 30 fps is acceptable for sourced footage or documentary pacing.
- Use lossless PNG capture only for generated HTML/graphics. Do not re-encode real footage unnecessarily.
- Deliver `yuv420p`, TV range, BT.709 matrix/primaries/transfer explicitly tagged.
- Use FFmpeg/ffprobe for validation. Do not install a model, browser extension, or large package to make a reel.
