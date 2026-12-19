# Skill Routing and Efficient Tool Policy

## Use the existing lightweight stack

| Need | Use | Do not add |
|---|---|---|
| Project orchestration | `video-studio-director` | A second orchestration framework |
| Reference DNA & research | `reference-dna-extractor`, `research`, `watch`, `ffmpeg-skill` | Full-channel downloads or ML analysis models |
| Autonomous Gate 1 & 2 Review | `gate-reviewer-agent` | Manual user wait loops (unless user says `"manual gates"`) |
| Real media preparation | `media-use`, `ffmpeg-skill`, permitted source capture (`3–6` official demo clips, `15–25s` total) | Generated stand-ins or third-party commentary YouTuber clips |
| Editorial animation | `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, HTML/CSS/GSAP | Raw Three.js primitives for reported/creator reels |
| Motion planning | `shot-director` | Random camera motions |
| Sound | `music` plus existing local BGM/SFX (`-14` to `-19 dB` synced crisp SFX) | New audio models or large music packs |
| Post-export QA & Learning | `reel-critic-agent`, `webapp-testing`, `ffmpeg-skill`, `learn` | Self-grading / render-and-hope workflows |

## External project policy

The workspace does not clone or install repositories by default. Study external projects only when they solve a demonstrated problem:

- [FFmpeg](https://github.com/FFmpeg/FFmpeg) remains the export, inspection and metadata tool.
- [Motion Canvas](https://github.com/motion-canvas/motion-canvas) is a useful reference for voice-synchronised 2D motion graphics, but is not required here.
- [Remotion](https://github.com/remotion-dev/remotion) is a programmatic-video option, but must not be added unless the current HyperFrames pipeline cannot meet a specific requirement; it adds a React/Node dependency surface.

Before any new tool: document the problem, estimated installed size, licence, and removal plan. Reject it if it requires a local LLM/model, duplicates an installed capability, or risks the 10 GB limit.

## Storage budget

- Keep the workspace below 10 GB.
- Keep only five final short bundles and five final long-form bundles unless the user asks otherwise.
- Delete temporary clip slices, decoded frame sequences, test renders and browser caches after a verified final export.
- Never install local LLMs, Whisper, ONNX stem separation, Blender asset packs, or bulk reference libraries.
