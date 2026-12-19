# Measured Video Pacing, Motion & Audio Baseline

> Generated automatically by `00_PRODUCTION_SYSTEM/measure_benchmarks.py` using `10 fps`, `90x160` grayscale frame-difference energy, FFmpeg scene-cut detection (`scene > 0.28`), and `ebur128` loudness.

| Video | Dur (s) | Cuts (/10s) | Near-Static (<0.3) | Low-Motion (<0.8) | Max Low-Motion Run | 0-1s Hook Diff | LUFS / dBTP / LRA |
|---|---:|---:|---:|---:|---:|---:|---|
| `2026-12-18-gpt-6-3-astra-wildest-experiments.mp4` | 51.15 | 0 (0.0) | 72.6% | 90.22% | 2.9s | 0.545 | -14.0 / -1.2 / 2.5 LU |
| `2026-12-18-gemini-helium-speed-cost-shock.mp4` | 44.3 | 0 (0.0) | 72.17% | 85.97% | 3.4s | 0.904 | -14.0 / -1.2 / 1.9 LU |
| `2026-12-18-gemini-helium-5-wildest-demos.mp4` | 47.85 | 0 (0.0) | 24.9% | 57.95% | 2.8s | 1.052 | -14.0 / -1.2 / 2.5 LU |
| `2026-12-19-gemini-helium-agent-security.mp4` | 45.0 | 0 (0.0) | 4.23% | 40.53% | 3.0s | 9.828 | -14.0 / -1.2 / 2.0 LU |
| `2026-12-19-openai-skydive-freefall.mp4` | 47.2 | 0 (0.0) | 37.58% | 51.59% | 4.7s | 0.93 | -14.0 / -1.2 / 2.2 LU |

## Group Medians
- **Videos measured:** 5
- **Near-static frames (`<0.3`):** 37.58% (target `<= 20%`)
- **Low-motion frames (`<0.8`):** 57.95% (target `<= 45%`)
- **Longest low-motion run:** 3.0s (target `<= 2.5s`)
- **0-1s hook motion diff:** 0.93 (target `>= 1.0`)
- **Loudness / LRA:** -14.0 LUFS / 2.2 LU (recommended LRA `>= 2.5 LU`)
