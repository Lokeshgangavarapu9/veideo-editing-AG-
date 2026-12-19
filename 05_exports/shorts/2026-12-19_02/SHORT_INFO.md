# Short Info — Video 10: OpenAI's "Skydive" Mac Voice Control & Open-Source Freefall

- **Title Idea:** OpenAI's "Skydive" Hit Voice Startups Overnight — Then Got Cloned in 30 Minutes (Freefall)
- **Hook:** "OpenAI just launched Skydive—Mac voice control up to twenty-six times faster than old agents."
- **Export Bundle:** `05_exports/shorts/2026-12-19_02/`
  - Video: `2026-12-19-openai-skydive-freefall.mp4` (`47.200s`, `1080×1920`, `60 fps`)
  - Thumbnail: `thumbnail.png` (`1080×1920`)
  - Info: `SHORT_INFO.md`

---

## Verified Technical & Audio Specs
- **Resolution / Aspect:** `1080×1920` (`9:16`)
- **Frame Rate:** `60 fps` constant (`2,832` frames)
- **Duration:** `47.200s`
- **Video Codec & Color:** H.264 High (`libx264 -crf 19 -preset slow`), `yuv420p`, `color_range=tv`, `color_space=bt709`, `color_primaries=bt709`, `color_transfer=bt709` (`-movflags +faststart`)
- **Audio Codec & Loudness:** AAC LC Stereo `48000 Hz` `160k`, `0.30s` silence breath (`28.829–29.129s`) before `bass-808-short` (`-14.5 dB`) Freefall twist reveal

---

## Voiceover, Music & Crisp Synced SFX Sources
- **Host / TTS:** Elora — local Kokoro-82M ONNX (`af_heart` @ `1.05x`, `123` spoken words, `word_timings.json`)
- **BGM:** `02_references/audio_library/bgm/duru-bed-rhythm-perspective.mp3` (modern editorial bed, entered at `6.254s`, `-22.0 dB` sidechained under VO, muted cleanly during silence dip; banned `duru-ai-ep2-music.mp3` NOT used)
- **Crisp Synced SFX (`02_references/audio_library/sfx/sfx-kit/`, `-14.5 dB` to `-17.0 dB`, `>= 100 ms` spacing):**
  - `pops/pop-large-in.wav` (`0.020s`), `impacts/impact-medium-firm.wav` (`2.320s`), `data/data-number-land.wav` (`4.200s`)
  - `whooshes/whoosh-fast-medium.wav` (`6.200s`, `18.590s`, `37.140s`), `swishes-and-zips/zip-in-medium.wav` (`8.200s`), `swipes/swipe-fast-firm.wav` (`12.780s`)
  - `interface/click-snap-firm.wav` (`11.113s`, `15.139s`, `39.000s`)
  - `writing-and-drawing/writing-marker-tick.wav` (`20.780s`), `writing-and-drawing/writing-highlighter.wav` (`24.910s`)
  - `reverse-whooshes/reverse-whoosh-short-strong.wav` (`28.300s`), `booms-and-bass/bass-808-short.wav` (`29.129s`)
  - `data/data-countup-medium.wav` (`30.800s`), `data/data-bar-grow.wav` (`34.050s`), `data/data-number-land.wav` (`17.039s`, `35.800s`, `41.232s`)
  - `booms-and-bass/bass-sub-drop-short.wav` (`42.279s`)

---

## Primary-Source References & Provenance (`0` Reused YouTube Creator Clips)
1. **Official OpenAI Skydive Demo Video (`Meet Skydive in ChatGPT`, `140s`):** `https://www.youtube.com/watch?v=PTuBIC_1tmc`
   - Extracted 4 clean muted clips: `hook_cal` (macOS Calendar voice control), `demo_mac` (hands-free Studio Display demo), `demo_map` (Oregon Coast interactive web page), `demo_orbs` (shader code + 4 glowing audio-reactive wireframe orbs).
2. **OpenAI Skydive Launch & Specs:** Dec 14, 2026 release inside ChatGPT macOS desktop app (`Control + Space`), GPT-6 family (`GPT-6.1 Terra`), live video + raw audio streaming, `17×` Default / `26×` Fastest (`~300 clicks/min`), ChatGPT Pro `$100–$500/mo` & Business Premium.
3. **Startup Shock (`VoiceOS`) & `$400M` Fact-Check Nuance:** VoiceOS co-founder Kai Brokering posted viral keynote reaction (*"6 months of work vanishes overnight"*), triggering record cancellations & panic VC calls. OpenAI also operates a `$400M` second startup fund (own capital) — accurately separated in the script and visual card so we never misstate VoiceOS's valuation.
4. **Open-Source Rival (`Freefall`):** `https://github.com/walidboulanouar/freefall` (MIT) by Walid Boulanouar — built in `~30 minutes` using Skydive itself, nearly `30,000` GitHub stars within days, supports OpenAI/Anthropic/Gemini/OpenRouter or local Ollama/LM Studio, default dry-run safety, `$0` software cost.

---

## Spoken Narration Script (123 Words · 7 Beats + Breath Dip)
1. **01_hook (`0.000–6.204s` · Mode A):** "OpenAI just launched Skydive—Mac voice control up to twenty-six times faster than old agents."
2. **02_how (`6.254–12.779s` · Mode B):** "Instead of slow screenshots, it streams live video straight to GPT-6—clicking three hundred times a minute."
3. **03_price (`12.829–18.590s` · Mode B):** "Control-Space opens it over any app, locked inside Pro plans up to five hundred dollars a month."
4. **04_startup (`18.640–28.829s` · Mode C):** "Startup VoiceOS watched live as six months of work vanished overnight—record cancellations hit, while OpenAI runs a four hundred million dollar startup fund."
5. **SILENCE_DIP (`28.829–29.129s`):** `[0.30s breath dip before bass-808-short reveal]`
6. **05_freefall (`29.129–37.142s` · Mode C):** "Then the twist: one developer used Skydive itself to clone it in thirty minutes. Freefall hit nearly thirty thousand GitHub stars."
7. **06_compare (`37.192–42.229s` · Mode C):** "It's MIT open source, works with any model or local Ollama, and costs zero."
8. **07_close (`42.279–47.200s` · Mode A):** "Big Tech clones your app, open source clones it back. Skydive or Freefall?"
