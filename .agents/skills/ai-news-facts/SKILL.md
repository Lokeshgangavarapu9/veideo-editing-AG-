---
name: ai-news-facts
description: Fast-paced 45s 9:16 AI News & Facts hybrid production workflow (Cleo Abram / Varun Mayya / Zack D. style) using Three.js deterministic rendering, Nano Banana 3 cutouts, edge-tts narration-first sync, 0.40s pre-twist silence dip, and safe-zone kinetic captions.
---

# AI News & Facts Reel Production Skill

Use this reusable workflow whenever producing a **high-retention AI News / Tech Facts 9:16 Short/Reel** (`1080x1920`, 30fps, 35–45s) for YouTube Shorts, Instagram Reels, and Facebook Reels.

## 1. Visual & Pacing Formula
- **Studio Palette:** Dark obsidian `#0B0F17` backdrop, electric cyan `#38BDF8` rim light, warm amber `#F59E0B` & emerald `#10B981` brand highlights, red `#EF4444` tension/twist accent.
- **Cut Cadence:** Visual reset every **1.5–2.5s** using continuous `shot-director` camera motion (`push in`, `quarter orbit`, `pedestal`, `whip-tilt`, `dolly zoom`). Zero static hard cuts.
- **Frame 0 Poster & Seamless Loop:** Open on a composed 3D terminal/hero frame (never black) and converge Shot 18 back into Shot 1's exact camera pose at `t = duration`.
- **Safe Zones (YT/IG/FB):** Lock HUD pill + 2–4 word kinetic captions (`text-wrap: balance`, ~46px bold) strictly inside the middle 60% vertical band (`top: 18.5%` to `bottom: 24.5%`, `left/right >= 9%`).

## 2. Anti-Lag & <10 GB Pipeline
1. **Narration First (`edge-tts`):** Generate per-beat audio segments (`en-US-BrianMultilingualNeural`, `--rate="+8%"`) + `.vtt` subtitles, measure exact durations with `ffprobe`, and lock `TIMINGS.json` before animation.
2. **Pre-Twist Silence Dip:** Leave a clean **0.35–0.40s near-silence breath** (`<= -48 dB` on BGM & SFX) immediately before the core twist/takeaway.
3. **Visual Assets:** Generate clean zero-text 3D tech cutouts and cover background with Nano Banana 3 (`image-generator`), then combine with procedural Three.js (`node_modules/three`) geometry driven deterministically via `window.renderAt(t)` and `hf-seek` (no `requestAnimationFrame` clock, no unseeded `Math.random()`).
4. **Audio Master:** Mix VO + subtle low-passed 120 BPM sub-pulse bed (`-26 dB` vs VO) + crisp SFX (`shot.start + 0.033s`, excluding the silence dip) normalized to `-14.0 LUFS` / `<= -1.0 dBTP` via FFmpeg `loudnorm`.
5. **Playwright QA + Direct Pipe Render:** Inspect a 16-frame contact sheet (`qa_inspect.py`) for safe-zone bounds, clipping, and readability before rendering. Stream `1080x1920` PNG frames directly into FFmpeg `image2pipe` (`libx264`, `yuv420p`, `AAC 192k`) with **zero temporary frame files on disk**.
6. **Verify & Clean:** Probe final MP4 with `ffprobe` (duration, resolution, FPS, loudness) and clean any scratch/intermediate files to keep total workspace storage strictly under 10 GB.
