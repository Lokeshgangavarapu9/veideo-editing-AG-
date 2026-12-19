# Protocol: Auto-Discovering Any New Trending Genre

Whenever a new trend or genre is requested that does not yet have a file in `03_style_bibles/`, run this fast 3-minute discovery pipeline:

## Step 1: Search & Import Lightweight Skills
1. Convert the requested style into a clean slug (e.g., `saas-launch`, `anime-recap`, `horror-lore`, `tech-review`).
2. Search for lightweight community skills:
   ```powershell
   npx -y skills find "<genre keywords>"
   ```
3. Install ONLY lightweight Markdown/JS/Python skills project-locally into `.agents/skills/` (`-a antigravity -p -y`).
   - **NEVER** install local Whisper, ONNX stem separators, Blender, or multi-GB ML models.

## Step 2: 60-Second Fast Reference Analysis (Anti-Lag)
1. Take 1–3 reference links from the user (or `02_references/links.txt`).
2. Download **only a 60-second slice** at 720p max:
   ```powershell
   yt-dlp --download-sections "*0:10-1:10" -f "bestvideo[height<=720]+bestaudio/best[height<=720]" -o "02_references/clips/%(id)s-60s.%(ext)s" "<URL>"
   ```
3. Run `watch.py --engine local --no-whisper --detail efficient --max-frames 12 --resolution 512` + `ffmpeg` scene cuts (`select='gt(scene,0.3)'`). **NEVER run `rea-video decompose` ONNX stem separation.**

## Step 3: Save Style Bible & Clean Up
1. Write `03_style_bibles/<genre-slug>.md` with palette, typography, cut cadence, camera moves, engine choice (`HyperFrames` vs `Three.js`), and audio dip rules.
2. Delete the temporary clip from `02_references/clips/` immediately after extraction to preserve the 10 GB storage cap.
3. Proceed straight into the 7-step production pipeline in `.agents/skills/video-studio-director/SKILL.md`.
