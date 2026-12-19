---
name: music
description: "Background music (BGM), sound effects (SFX), and timeline audio-mixing director for Google Antigravity video production. Automatically selects genre-matched BGM and SFX, places cues on the exact video timeline (hooks, cuts, HUD pops, pre-twist silence drop, risers), applies FFmpeg sidechain auto-ducking under voiceover, and masters to -14 LUFS—using lightweight CC0 / CPU-only GitHub tools (<250 MB total, zero GPU lag)."
---

# Music & Sound Design Director (`music`)

Every Short (`9:16`) and Long-Form Video (`16:9`) **must** ship with three active, balanced audio layers:
1. **Voiceover (VO)** — Crisp narration (`edge-tts`), lead track.
2. **Background Music (BGM)** — Real melodic/rhythmic music bed matched to genre & energy, dynamically auto-ducked under speech so it is **clearly audible and energetic** (never a barely audible hum, never drowning out voice).
3. **Sound Effects (SFX)** — Purposeful timeline hits (whooshes on camera cuts, subtle UI clicks/pops on captions/HUD, risers before reveals, sub-bass impacts on hooks/twists).

---

## 1. Genre-to-BGM & SFX Routing

| Genre / Playbook | BGM Mood & Tempo | Core SFX Palette | Silence Drop Rule |
| :--- | :--- | :--- | :--- |
| **`facts-3d`** (AI News / Viral Facts) | Dark-tech synth pulse, cyber-electronic, crisp percussion (`115–128 BPM`) | Fast whoosh, glass/UI click, data tick, sub-boom, short riser | `0.25s–0.40s` hard mute of BGM + SFX right before the twist |
| **`educational-vox`** (Explainer / Finance / Docs) | Lo-fi percussive beat, marimba/plucked acoustic-electronic groove (`95–112 BPM`) | Paper flip, marker highlight, soft pop, map-pin click, gentle swoosh | `0.20s–0.30s` BGM dip before key stat or conclusion |
| **`storytelling-zelva`** (Mystery / History / Twist) | Minimal atmospheric piano/strings, low tension drone (`75–95 BPM`) | Heartbeat thud, metallic riser, distant boom, room tone, reverse cymbal | `0.35s–0.50s` full drop before the plot twist |
| **New / Trending Genre** | Match tempo/energy of the 60s reference clip in `02_references/` | Pull matching family from `earshot` or CC0 SFX packs | Always leave 1 breathing beat before the main payoff |

---

## 2. Timeline Cue-Sheet Rules (`AUDIO_PLAN.json`)

Before mixing audio in Step 3/4, always write an `AUDIO_PLAN.json` inside the project folder (`04_projects/<slug>/AUDIO_PLAN.json`) locked to `TIMINGS.json`:

1. **Frame 0 Hook (`0.00s–0.50s`):** Start BGM immediately (`0.25s` fade-in, never dead air) + place an opening impact/click on the first visual motion.
2. **Shot Cuts & Camera Resets:** Place a lightweight transition SFX (`whoosh`, `swoosh`, or `air-sweep`) at `cut_time - 0.05s` to `cut_time + 0.03s` on major scene changes (every 2–4 seconds; avoid spamming identical whooshes on every single cut—alternate 2–3 takes).
3. **HUD / Caption / Stat Reveals:** Add subtle tactile UI hits (`click`, `pop`, `tick`) at `-10 dB` to `-14 dB` relative to VO.
4. **Pre-Twist Silence Drop:** If the storyboard includes a twist/payoff, cut BGM + SFX cleanly (`0.03s` micro-fade out/in to prevent clicks) across the `0.25s–0.40s` dip window, then land a `riser` leading into the dip and a `sub-impact` or `boom` on the first word of the twist.
5. **Outro / Loop Tail (`last 1.5s`):** Let BGM swell smoothly into the CTA/loop (`0.4s` fade-out at end if not seamlessly looping).

---

## 3. Target Mix Levels & Loudness Spec (Mandatory QC)

- **Final Master:** `48 kHz`, Stereo (`2ch`), EBU R128 **`-14.0 LUFS`** (`±1.0 LU`), True Peak **`<= -1.0 dBTP`**.
- **Voiceover (VO):** High-pass `80 Hz`, gentle vocal compression, anchor at `0 dB` reference.
- **BGM Auto-Ducking (FFmpeg `sidechaincompress`):**
  - **During speech:** `-17 dB` to `-21 dB` below VO (clearly felt and heard on phone speakers!).
  - **During non-speech gaps / transitions:** swells up to `-10 dB` to `-13 dB` below VO.
- **SFX Bus:** `-7 dB` to `-12 dB` below VO (punchy impacts at `-7 dB`, subtle UI clicks at `-13 dB`).
- **QC Gate:** Never ship a render where BGM is inaudible (RMS < `-35 dBFS` during active sections) or where `sfx` cues are empty.

---

## 4. Curated Lightweight GitHub Audio Stack (Under 10 GB · Zero Lag)

Check `02_references/audio_library/` (`bgm/` and `sfx/`) first. If a needed sound isn't cached locally, use these verified CC0 / CPU-only GitHub tools (never install multi-GB local GPU music models like MusicGen/AudioCraft):

1. **Procedural SFX in Code (CPU-Only, 922 Sounds):** `Leonxlnx/earshot` (`https://github.com/Leonxlnx/earshot`)
   - Generates any SFX from plain English (`earshot "crisp dark tech whoosh" -o whoosh.wav`) on CPU with zero AI model downloads.
   - Install skill + CLI (lightweight, skip `[listen]` extra to save 2.2 GB):
     ```powershell
     npx skills add Leonxlnx/earshot
     pip install "earshot @ git+https://github.com/Leonxlnx/earshot"
     ```
2. **CC0 Video Music Beds + SFX Kit (149 MB · 25 BGM Beds + 297 SFX):** `soundza/soundkit` (`https://github.com/soundza/soundkit`)
   - 100% CC0 1.0 (commercial YouTube/IG/FB safe, no credit required). Built for programmatic video transitions, hits, risers, UI clicks, and full music beds.
3. **CC0 Video Editing SFX Pack (67.5 MB · 320 SFX):** `wyzowl/sfx-kit` (`https://github.com/wyzowl/sfx-kit`)
   - Whooshes, hits, risers, UI clicks, data count-ups, and logo stings.
4. **Tiny CC0 Motion Graphics SFX Pack (2.4 MB · 109 SFX):** `Barty-Bart/motion-graphics` (`https://github.com/Barty-Bart/motion-graphics`)
   - Instant whoosh, pop, click, tick, riser, impact, typing, and room tone.
5. **Reference Architectures:**
   - `bestagentkits/motion-video-skill` (beat-grid alignment & mix-balance verification)
   - `argus-metis/hermes-video-editing` (local FFmpeg `audio_toolkit.py` ducking & loudness patterns)
   - Built-in `media-use` skill (Openverse CC0/CC-BY search fallback).

---

## 5. Fast Automated Mixing (`scripts/mix_audio.py`)

Run the bundled mixer from any project folder to combine VO + auto-ducked BGM + timestamped SFX + silence drop + two-pass `-14 LUFS` mastering in ~2 seconds:

```powershell
python .agents/skills/music/scripts/mix_audio.py --plan 04_projects/<slug>/AUDIO_PLAN.json --out 04_projects/<slug>/assets/audio/master_audio.wav
```

### `AUDIO_PLAN.json` Schema
```json
{
  "duration": 45.0,
  "voiceover": "assets/audio/vo_full.wav",
  "bgm": {
    "file": "../../02_references/audio_library/bgm/dark-tech-pulse.mp3",
    "base_db": -12.0,
    "duck_ratio": 4.5,
    "duck_threshold": 0.025,
    "fade_in": 0.25,
    "fade_out": 0.6
  },
  "silence_dip": {
    "start": 30.45,
    "end": 30.85
  },
  "sfx": [
    { "file": "../../02_references/audio_library/sfx/impact-sub.wav", "time": 0.05, "gain_db": -8.0 },
    { "file": "../../02_references/audio_library/sfx/whoosh-fast.wav", "time": 3.85, "gain_db": -10.0 },
    { "file": "../../02_references/audio_library/sfx/riser-short.wav", "time": 29.60, "gain_db": -9.0 },
    { "file": "../../02_references/audio_library/sfx/boom-twist.wav", "time": 30.85, "gain_db": -7.0 }
  ]
}
```
