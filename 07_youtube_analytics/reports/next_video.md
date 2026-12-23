# Next Video Analytics Brief — Elora (`@eliora-h2z`)

_Generated: 2026-12-23 08:51 UTC · Phases 1–3 Active · Signal Guard: `>= 100` engagedViews_

- **Registered Shorts:** `8` · **Snapshots Logged:** `0` · **Signal-Qualified (`>= 100` engagedViews):** `0`
- **QA Correlation Readiness (Phase 3):** `0 / 30` comparable Shorts (LOCKED — do not infer QA causality yet)
- **YPP Monetization Scope:** `DISABLED (until YPP approved)`

## 1. Phase 1 — Own-Channel Retention & Snapshots

- **Registered (`8`), 0 snapshots yet.** Run `py -3.11 07_youtube_analytics/scripts/own_report.py --check-pending` (Analytics API lags 48–72h after publish).

## 2. Phase 2 — Live Reference & Competitor Benchmarks

- **Duration check:** Your median Short is `48s` vs reference pool median `56s`.
- **Title compactness:** Your median title is `70` chars vs reference pool median `43` chars.
- **How to use this in Stage 1:** Pick 1–2 top-performing reference Shorts above, inspect their hook structure and visual pacing via `research` skill (zero copied footage), and test ONE concrete angle in your next Short.
- Full ephemeral snapshot: `07_youtube_analytics/reports/benchmarks.md`

## 3. Phase 3 — Active Single-Variable Experiment

- **Active Test:** `exp-001-hook-style` — Variable: `hook_variant` · Variants: `A, B, C`
- **Hypothesis:** Visual-first hook (A) vs bold-number hook (B) vs contradiction hook (C) — test which holds viewers past the first 3 seconds and lifts Average % Viewed.
- Full scorecard: `07_youtube_analytics/reports/experiments.md` (refresh via `py -3.11 07_youtube_analytics/scripts/experiments.py --evaluate`).

## 4. Next-Video Decision (Stage 0 -> Stage 1 Handoff)

- **Log Only (`LOW_SAMPLE`):** Current videos are below `100` `engagedViews` (or have healthy retention). Do **not** edit `LEARNING_MEMORY.md` yet—keep publishing consistently and tag each new Short into the active Phase 3 experiment.
