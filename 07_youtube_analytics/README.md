# 07 — YouTube Analytics (Phases 1, 2 & 3 — Full Closed Loop)

Lightweight, policy-compliant analytics and experimentation system for **Elora (`@eliora-h2z`)**. Connects **Stage 0** (pre-flight planning) and **Stage 6** (post-publish learning) to `research`, `video-studio-director`, and `learn`—using a single separate read-only OAuth token (`token_analytics.json`) with zero upload/publish risk.

> **Python on Windows:** Always run these scripts with **`py -3.11`** (where `google-auth-oauthlib` and `google-api-python-client` are installed).

---

## Architecture (All 3 Phases)

| Phase | Script | Purpose | Policy / Guardrail |
|---|---|---|---|
| **Phase 1 — Own Channel** | `scripts/own_report.py` | Syncs existing Shorts (`--sync-channel`), registers new uploads with `qa_gate.json` (`--register`), and pulls `72h / 7d / 28d` snapshots + automated 100-bucket **Audience Retention curves** + traffic sources into `data/analytics.db`. | Separate read-only token (`token_analytics.json`); never treats `engagedViews / views` as `Viewed vs. Swiped Away`; `<100 engagedViews` = `LOW_SAMPLE` (log only). |
| **Phase 2 — Live Benchmarks** | `scripts/benchmarks.py` | Live-fetches Shorts (`<=180s`) from your **`Shorts Benchmarks`** playlist (and optional Liked Videos `LL`) + curated niche competitor handles (`@vaibhavsisinty`, `@VarunMayya`, `@manavgolecha`, `@Fireship`, `@CleoAbram`) via uploads playlists (~3 quota units/channel, never `search.list`). Writes ephemeral `reports/benchmarks.md`. | Zero permanent third-party DB storage (30-day API rule); raw YouTube metrics only (no unauthorized Calculated Metrics); `benchmarks.md` is gitignored. |
| **Phase 3 — A/B Experiments & YPP** | `scripts/experiments.py` | Tracks single-variable controlled tests in `data/experiments.json` (e.g., `exp-001-hook-style`: Hook A vs B vs C), gates QA-to-retention hypotheses at `>=30` comparable Shorts, and unlocks YPP monetary metrics only when `monetary_enabled: true`. Writes `reports/experiments.md`. | Requires `>=3` signal-qualified Shorts (`>=100` engagedViews) per variant + `>=5.0%` median APV delta before calling a provisional winner. |
| **Unified Stage 0 Brief** | `scripts/decide.py` | Combines Phase 1 snapshots, Phase 2 benchmark takeaways, and Phase 3 active experiment into **one** Stage 0 brief at `reports/next_video.md`. | Read by `research` and `video-studio-director` before planning every new Short. |

---

## 1. One-Time Setup & Importing Existing Shorts

1. **Authorize read-only analytics token (already done if `token_analytics.json` exists):**
   ```powershell
   py -3.11 07_youtube_analytics/scripts/own_report.py --auth
   ```
   *(Publish your Google Cloud OAuth app out of Testing mode to avoid 7-day refresh-token expiry.)*

2. **Import your existing `@eliora-h2z` Shorts and pull their due `72h / 7d / 28d` checkpoints:**
   ```powershell
   py -3.11 07_youtube_analytics/scripts/own_report.py --sync-channel
   py -3.11 07_youtube_analytics/scripts/own_report.py --check-pending
   py -3.11 07_youtube_analytics/scripts/experiments.py --evaluate
   py -3.11 07_youtube_analytics/scripts/decide.py
   ```

---

## 2. Normal Closed-Loop Workflow (Stage 0 + Stage 6)

### Stage 0 — Pre-Flight (Before Planning a New Short)
```powershell
py -3.11 07_youtube_analytics/scripts/own_report.py --check-pending
py -3.11 07_youtube_analytics/scripts/benchmarks.py --all
py -3.11 07_youtube_analytics/scripts/experiments.py --evaluate
py -3.11 07_youtube_analytics/scripts/decide.py
```
Then read **`07_youtube_analytics/reports/next_video.md`** (and `reports/benchmarks.md` if refreshed) before running Stage 1 research.

### Stage 6 — Post-Upload Registration (After Publishing Manually in YouTube Studio)
```powershell
py -3.11 07_youtube_analytics/scripts/own_report.py --register `
  --video-id <YT_ID> `
  --slug <YYYY-MM-DD-slug> `
  --hook <A|B|C> `
  --experiment-id exp-001-hook-style `
  --variant <A|B|C> `
  --qa-json 04_projects/<folder>/qa_gate_final.json
```
*(Optional: enter YouTube Studio-only `Viewed vs. Swiped Away %` and `Thumbnail CTR` in `data/studio_manual.csv`.)*

### Phase 3 — Managing Single-Variable Experiments
- Create a new test:
  ```powershell
  py -3.11 07_youtube_analytics/scripts/experiments.py --new --id exp-002-pacing --variable editorial_mode --variants live-product-demo,kinetic-data-explainer --hypothesis "Live product demos hold >75% APV vs kinetic data explainers"
  ```
- Assign an existing Short to a variant:
  ```powershell
  py -3.11 07_youtube_analytics/scripts/experiments.py --assign --experiment-id exp-001-hook-style --video-id <YT_ID> --variant A
  ```
- **Enabling YPP Revenue Metrics (only after YouTube Partner Program approval):** Set `"monetary_enabled": true` in `config/settings.json` and re-run `py -3.11 07_youtube_analytics/scripts/own_report.py --auth`.

---

## 3. Optional Hands-Free Daily Check (Windows Task Scheduler)

```powershell
schtasks /Create /TN "Elora_YouTube_Analytics_Check" /TR "cmd /c cd /d C:\Users\LOKESH\17-12-1016\equitypoint-reels && py -3.11 07_youtube_analytics\scripts\own_report.py --check-pending && py -3.11 07_youtube_analytics\scripts\experiments.py --evaluate && py -3.11 07_youtube_analytics\scripts\decide.py" /SC DAILY /ST 10:00
```
