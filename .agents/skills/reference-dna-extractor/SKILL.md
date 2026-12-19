---
name: reference-dna-extractor
description: Extracts complete Background DNA, Music/SFX DNA, and Edit/Motion DNA directly from the YouTube reference channels (@vaibhavsisinty/shorts, @VarunMayya/shorts) in Stage 1 and audits finished reels against that DNA in Stage 5-6.
---

# Reference DNA Extractor — Background, Music & Edits From YouTube References

## Purpose
Never guess backgrounds, music moods, or editing rhythm from scratch. Before scripting or designing any reel (**Stage 1**), watch 1–2 representative Shorts from the user's YouTube reference channels (`02_references/links.txt`) and extract their **3-Part Craft DNA**:
1. **Background & Visual Atmosphere DNA** (warm tones, textured paper/skin/blush/stone palettes, floating ambient depth, blending, lighting)
2. **Music & SFX DNA** (tempo, mood, entry/exit timing, ducking, silence beats, soft SFX grammar → mapped to `02_references/AUDIO_CLIPS_REFERENCE.md`)
3. **Edit & Motion DNA** (hook visual event in first 1.5s, shot duration, smooth pans/zooms, highlighter timing, mobile-readable framing, caption placement)

---

## Strict Legal & Originality Firewall
- **EXTRACT:** Visual atmosphere, color palette, floating background motion, music vibe/pacing, SFX restraint, cut rhythm, and highlight grammar.
- **NEVER COPY OR REUSE:** Reference creator's face, video clips, voice, script, or copyrighted audio track. All footage/screenshots must come 100% from primary websites/papers/repos, and all audio must come from our royalty-free `02_references/audio_library/` + Elora (`af_heart`).
- **STORAGE RULE (`<10 GB`):** Download max 60 seconds at 720p into a temp folder, extract contact sheet + audio stats, and **delete the temp clip immediately** once the DNA card is written.

---

## Stage 1 Execution Protocol (Run Before Stage 2–3 Planning)

### Step 1: Read Active References
1. Read `02_references/links.txt` (default channels: `@vaibhavsisinty/shorts` and `@VarunMayya/shorts`, plus any new reference channel/video link the user provides).
2. Read `02_references/AUDIO_CLIPS_REFERENCE.md` and `01_channel_brand/LEARNING_MEMORY.md`.

### Step 2: Sample & Inspect 1–2 Reference Shorts
- Fetch 1–2 recent or top-performing Shorts from the reference channels (max 60s, 720p via `yt-dlp`).
- Use `ffmpeg` / `watch` to generate:
  - A **visual contact sheet** (8–12 frames) to inspect background color, floating/ambient motion, framing, zoom scale, and caption zones.
  - A quick **audio energy/dynamics inspection** (hook entry time, BGM presence vs. dry moments, pace of SFX accents, tempo feel).
- Delete the temporary downloaded `.mp4` immediately after inspection.

### Step 3: Write the 3-Part Reference DNA Card
Paste a concise **Reference DNA Card** directly into the reel's Stage 3 Research Packet (`02_references/research/<YYYY-MM-DD>-<slug>/README.md`):

```markdown
## Reference DNA Extracted (Stage 1)
- **Sampled Reference Shorts:** <URL 1>, <URL 2>
- **1. Background & Atmosphere DNA:**
  - Base Palette: <e.g., warm skin-cream #F7EDE2 + soft blush #FCEEE8 / warm peach #FAF0E6 — NO flat sterile #FFFFFF, NO harsh pitch-black>
  - Floating Ambient Depth: <e.g., slow-drifting soft pastel radial glows + fine paper grain + subtle parallax>
  - Media Integration: <e.g., mix-blend-mode: multiply on light-mode tweets/papers so zero harsh white boxes appear>
- **2. Music & Modern Micro-SFX DNA (Mapped to `02_references/AUDIO_CLIPS_REFERENCE.md`):**
  - Reference Adaptive BGM Vibe: <modern energy arc: hook pulse -> proof groove -> twist drop -> payoff lift; avoid sleepy flat lo-fi>
  - Matched Local BGM: `<exact file in 02_references/audio_library/bgm/>`
  - Modern Tactile Micro-SFX (`-24 dB` to `-28 dB`): `<tick-tick for counters/scrolls, soft marker sweeps, gentle UI pops>` + `<= 5` Hero Accents
- **3. Edit, Motion & Pro Caption DNA:**
  - Hook (`0:00–0:01.5`): <concrete visual event>
  - Pro Captions: <word/phrase-synced 2-4 words per beat with active-word highlight/pop, clean modern font, NEVER static 4s ALL-CAPS stamps, NEVER duplicating hero headlines>
  - Mobile Readability & Motion: <zoom scale so text is readable on phone, continuous subtle push/pan, marker highlight sweeps, zero text/visual overlap, sharp punch frame on silence beat>
```

---

## Stage 5–6 Loop Closing (Audit & Upgrade)
After rendering the final Short in Stage 4:
1. Compare our finished Short side-by-side against the **3-Part Reference DNA Card** (Background + Music/SFX + Edits) inside `06_learn_audits/<YYYY-MM-DD>-<slug>-audit.md`.
2. Update `02_references/AUDIO_CLIPS_REFERENCE.md` (Section 5 Audio Log) with which local BGM/SFX matched the reference vibe best and what to refine next time.
3. Promote any repeatable background, audio, or editing lesson into `01_channel_brand/LEARNING_MEMORY.md` so the next reel automatically starts smarter at Stage 0.
