# Clean-Clone Studio Setup (`SETUP.md`)

Large binaries (`kokoro-v1.0.fp16.onnx`, `voices-v1.0.bin`, BGM/SFX audio library, extracted clip sequences, and final MP4s) are intentionally excluded from Git via `.gitignore`. Follow these steps to make a fresh clone render-ready.

## 1. Prerequisites
- **Python 3.11** (recommended for `kokoro-onnx` wheels)
- **Node.js** (v20+)
- **FFmpeg & FFprobe** on `PATH` (or set `STUDIO_FFMPEG_EXE` / `STUDIO_FFPROBE_EXE` — configured in `00_PRODUCTION_SYSTEM/studio_config.json`)
- **yt-dlp** on `PATH` (for rebuilding real demo clips from `CLIPS.json`)

## 2. Install Python Dependencies & Chromium
```powershell
py -3.11 -m pip install -r requirements.txt
py -3.11 -m playwright install chromium
```

## 3. Download Kokoro-82M ONNX Voice Weights (`02_references/tts_models/kokoro/`)
Download both files from the official `kokoro-onnx` `model-files-v1.0` release into `02_references/tts_models/kokoro/` and verify SHA-256:

| File | Pinned URL | Verified SHA-256 |
|---|---|---|
| `kokoro-v1.0.fp16.onnx` | `https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.fp16.onnx` | `f3a290d384fbb27966d462905c71a46cef9e5fd00516b40df32a0b4afe77ac96` |
| `voices-v1.0.bin` | `https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin` | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` |

## 4. Restore Audio Library (`02_references/audio_library/`)
- Check `02_references/audio_library/LIBRARY_MANIFEST.json` for exact filenames, durations, licenses, and SHA-256 checksums of all 43 BGM beds and `sfx_index.json` (701 CC0 SFX WAVs).
- Required approved BGM beds: `duru-bed-rhythm-perspective.mp3`, `duru-bed-brainmap-leftpanel.mp3`, `duru-bed-frame-gap.mp3`.

## 5. Verify Setup & Rebuild Project Clips
```powershell
# Fail-closed check of all CLI tools, Python packages, and local assets:
python 00_PRODUCTION_SYSTEM/check_setup.py

# Rebuild any project's ignored 60fps clip frame sequences from its CLIPS.json recipe:
python 00_PRODUCTION_SYSTEM/rebuild_clips.py 04_projects/<YYYY-MM-DD>-<slug>/assets/clips/CLIPS.json

# Render a fast Gate 2 proxy (540x960 @ 30fps) and run automated numeric QA:
python 04_projects/<YYYY-MM-DD>-<slug>/render_video.py --draft
python 00_PRODUCTION_SYSTEM/qa_gate.py 04_projects/<YYYY-MM-DD>-<slug>/draft_proxy.mp4 --draft
```
