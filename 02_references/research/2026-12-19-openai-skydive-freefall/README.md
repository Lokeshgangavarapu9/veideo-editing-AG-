# Research Packet — Video 10: OpenAI's "Skydive" Mac Voice Control & Open-Source Freefall

- **Date:** 2026-12-19
- **Project Folder:** `04_projects/2026-12-19-openai-skydive-freefall-reel/`
- **Export Target:** `05_exports/shorts/2026-12-19_02/`
- **Format:** `1080×1920` (`9:16`), `60 fps`, `~45s` (`123` spoken words + `0.30s` silence dip)
- **Voiceover:** Elora — local Kokoro-82M ONNX (`af_heart @ 1.05x`)
- **BGM:** `02_references/audio_library/bgm/duru-bed-rhythm-perspective.mp3` (modern editorial bed, `-22 dB` sidechained; **NOT** banned `duru-ai-ep2-music.mp3`)

---

## 1. Original Thesis
OpenAI's **Skydive** killed the old screenshot-loop era of computer-use agents overnight—turning live Mac desktop video into 26× faster voice control, squeezing voice-OS startups like **VoiceOS** while OpenAI runs a $400M startup fund—only for one developer to use Skydive itself to ship **Freefall**, a free MIT open-source rival that exploded to nearly 30,000 GitHub stars in days.

## 2. Verified Facts & Sources
| Claim | Verified Value | Primary / Credible Source |
| :--- | :--- | :--- |
| Launch date & platform | Dec 14, 2026, ChatGPT desktop app for macOS (`Control + Space`, `Command + D`, `Esc`×2) | `openai.com` official Skydive release |
| Speed vs older agents | `17×` faster (Default) / `26×` faster (Fastest), up to `~300 clicks/min` | OpenAI announcement, TechCrunch, MLQ.ai |
| Architecture | Continuous live desktop video + raw audio tokens into GPT-6 family (`GPT-6.1 Terra`) | OpenAI announcement & YouTube keynote `PTuBIC_1tmc` |
| Pricing / access | ChatGPT Pro (`$100–$500/mo`) & Business Premium (initially excluding EEA/UK/CH) | Clash Report, Entrepreneur, OpenAI |
| Founders behind Skydive | Ari Weinstein & Conrad Kramer (ex-Apple Workflow / Sky startup acquired by OpenAI) | TechCrunch, Economic Times |
| Startup disruption ("VoiceOS") | Co-founder Kai Brokering posted viral clip: *"6 months of work vanishes overnight"* — record cancellations + panic VC calls + inbound acquisition interest | The State of AI / The Top Voices |
| `$400M` fact-check nuance | **Accurate framing:** OpenAI launched a `$400M` second startup fund (own capital). VoiceOS itself is **not** publicly reported as a `$400M` valuation—so the script accurately separates VoiceOS's reaction from OpenAI's `$400M` startup fund. | KuCoin News / Dealroom |
| Open-source rival **Freefall** | `github.com/walidboulanouar/freefall` (MIT) by Walid Boulanouar, initial version built in `~30 min` using Skydive itself, nearly `30,000` GitHub stars within days | GitHub, Notebookcheck, Cybernews, Trendshift |
| Freefall features | macOS 14+ (Win/Linux preview), BYOK (OpenAI, Anthropic, Gemini, OpenRouter) or local Ollama/LM Studio, default dry-run safety, `Esc`×2 killswitch | GitHub / Ayautomate / OpenSourceAlternatives |

## 3. Official Primary-Source B-Roll (`0` Third-Party Commentary YouTubers)
- **Clip Source:** Official OpenAI YouTube video `Meet Skydive in ChatGPT` (`https://www.youtube.com/watch?v=PTuBIC_1tmc`, `140s`)
- **Planned Cuts (3–5s each, cropped clean with zero dark sidebars / zero baked-in subtitles):**
  - `hook_live`: Live Skydive voice control action (`0:00–6.0s`, Mode A full-bleed follow-cam)
  - `demo_stream`: Multi-app cursor clicking / window control (`Mode B` 55/45 split-stage)
  - `demo_overlay`: Visual overlay / shortcut bar interaction (`Mode B` 55/45 split-stage)
  - `demo_payoff`: Clean completed UI action (`Mode A` full-bleed close — verified non-black payoff frames!)

## 4. Video 08 Critic Fixes Enforced
1. **Zero dark prompt frames at demo climax:** Inspect extracted payoff frames directly before building `index.html`.
2. **Zero mid-word edge clipping:** Keep `>= 40px` margin around complete words in Mode A pans and `thumbnail.png`.
3. **Zero flat `#FFFFFF` flash:** Every Mode A/B/C canvas rests on warm `#F6F1EA` neutral cream paper with `mix-blend-mode: multiply` where paper grain applies.
4. **No back-to-back flat charts:** Interleave the **VoiceOS dark-ink quote card** (`#s4`) between the speed/price split-stage and Freefall's Mode C `30,000 STARS` + Skydive vs Freefall comparison!
5. **Storage hygiene:** Delete raw downloaded `skydive_official.mp4` after frame extraction and run `auto_cleanup.py --keep 5` after export.
