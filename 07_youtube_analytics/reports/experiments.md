# Phase 3 Experiments & QA Hypothesis Report — Elora (`@eliora-h2z`)

_Generated: 2026-12-23 08:51 UTC · Guardrails: `>= 3` Shorts/variant, `>= 100` engagedViews/Short, `>= 5.0%` APV delta_

- **Registered Shorts:** `8` · **Signal-Qualified (`>= 100` engagedViews):** `0`
- **YPP Monetization Scope:** `DISABLED (enable only after YouTube Partner Program approval)`

## 1. Controlled Single-Variable Experiments

### `exp-001-hook-style` (`active`) — Variable: `hook_variant`
- **Hypothesis:** Visual-first hook (A) vs bold-number hook (B) vs contradiction hook (C) — test which holds viewers past the first 3 seconds and lifts Average % Viewed.

| Variant | Total Tagged | Qualifying (`>=100` engViews) | Median Engaged Views | Median Avg % Viewed | Verdict |
|---|---:|---:|---:|---:|---|
| `A` | 0 | 0 | — | — | NEED 3 MORE |
| `B` | 0 | 0 | — | — | NEED 3 MORE |
| `C` | 0 | 0 | — | — | NEED 3 MORE |

- **Experiment Verdict:** `INSUFFICIENT_SAMPLE` — need at least `3` signal-qualified Shorts (`>= 100` engagedViews) in at least 2 variants before drawing conclusions. Do **not** edit `LEARNING_MEMORY.md` from this test yet.

## 2. QA-Gate to Retention Hypothesis Check

- **Status:** `LOCKED (0 / 30 comparable Shorts with qa_gate.json + >= 100 engagedViews)`.
- **Why:** With fewer than 30 comparable Shorts, edit-parameter correlations are statistical noise. Continue logging `qa_gate.json` on every `--register` call; this section unlocks automatically at 30.
