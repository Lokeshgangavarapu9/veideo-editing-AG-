# Open-Source / Lightweight Workflow Research Decisions

Research date: 2026-12-18

## Kept: existing FFmpeg-based pipeline

[FFmpeg](https://github.com/FFmpeg/FFmpeg) is already installed and is sufficient for media inspection, frame extraction, audio checks, encoding and metadata validation. Keep using the existing `ffmpeg-skill` instead of adding another media engine.

## Kept: existing HTML/CSS/GSAP + HyperFrames workflow

The current workspace can make original editorial overlays and deterministic browser renders without a new project framework. The failure was the brief/art direction, not a missing renderer.

## Evaluated, not installed: Motion Canvas

[Motion Canvas](https://github.com/motion-canvas/motion-canvas) is an open-source TypeScript animation system with real-time preview and voice-over synchronisation. It is useful as a reference for clean explanatory motion graphics, but installing it would duplicate HyperFrames for the present workload. Do not add it unless a documented project requirement cannot be met with the existing stack.

## Evaluated, not installed: Remotion

[Remotion](https://github.com/remotion-dev/remotion) provides a React-based programmatic-video workflow and useful agent skills. It is not needed in this workspace now; it would introduce React/Node dependencies without fixing the source-media, visual-direction, or audio-dynamics problems. Do not add it by default. Check its licence and current terms before any future commercial adoption.

## Result

No repositories were cloned, no packages were installed, and no models were downloaded. The production system stays inside the existing storage budget and toolchain.
