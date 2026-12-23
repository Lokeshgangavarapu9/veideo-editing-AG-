# 07 — YouTube Analytics (Phase 1: Own Channel Only)

Lightweight, policy-compliant analytics loop for **Elora (`@eliora-h2z`)**. Tracks your own published Shorts at **72h, 7d, and 28d** checkpoints, pulls automated **Audience Retention curves** (`elapsedVideoTimeRatio`) via YouTube Analytics API v2, links every `video_id` to its `qa_gate.json` fingerprint and hook variant, and outputs a crisp `reports/next_video.md` brief for **Stage 0**.

> **Phase 1 Scope:** Own channel only. No competitor database (respecting YouTube API's 30-day third-party storage & Calculated Metrics policies), no monetary/revenue scope (until YouTube Partner Program eligible), and no heavy dashboards.

---

## 1. OAuth Setup (Separate Token File — Never Overwrites Upload Login)

`own_report.py` reads your existing Google Cloud `client_secret.json` from the external `../00_PRODUCTION_SYSTEM/.youtube_secrets/` directory (outside this git repo) and writes a **separate** read-only token file (`token_analytics.json`) with ONLY:
- `https://www.googleapis.com/auth/youtube.readonly` (channel & video metadata)
- `https://www.googleapis.com/auth/yt-analytics.readonly` (own-channel reports & retention curves)

Run once to authorize:
```powershell
python 07_youtube_analytics/scripts/own_report.py --auth
```

> **OAuth Testing-Mode Warning:** In Google Cloud Console → *APIs & Services → OAuth consent screen*, if your app is left in **Testing** mode, refresh tokens expire every **7 days**. Publish the app to **Production** (personal read-only use does not require verification for your own account) or expect a weekly re-auth prompt. Also ensure **YouTube Analytics API** is enabled in Google Cloud Console.

---

## 2. Normal Workflow (Stage 0 + Stage 6)

1. **Stage 0 (Start of every work session — automatic pending check):**
   ```powershell
   python 07_youtube_analytics/scripts/own_report.py --check-pending
   python 07_youtube_analytics/scripts/decide.py
   ```
   Reads `reports/next_video.md` before planning the next Short.
2. **Stage 6 (Right after uploading a Short to YouTube):**
   ```powershell
   python 07_youtube_analytics/scripts/own_report.py --register --video-id <YT_ID> --slug <slug> --hook A --qa-json 04_projects/<folder>/qa_gate.json
   ```
   Do **not** fetch Analytics immediately after upload—YouTube Analytics API data lags **48–72 hours**. `--check-pending` automatically fetches at `72h`, `7d`, and `28d`.
3. **Optional Studio-Only Metrics (`data/studio_manual.csv`):**
   `Viewed vs. Swiped Away %` and `Thumbnail CTR` are YouTube Studio-only (not exposed in the Analytics API, and `engagedViews / views` is **not** a substitute because public `views` includes TV co-views since Nov 16, 2026). Enter them manually in `data/studio_manual.csv` if desired; otherwise `decide.py` marks them `Studio only — unavailable`.

---

## 3. Optional Hands-Free Trigger (Windows Task Scheduler)

Skills are not background timers. If you want daily automatic checks without opening Antigravity, register one daily task in PowerShell:
```powershell
schtasks /Create /TN "Elora_YouTube_Analytics_Check" /TR "cmd /c cd /d C:\Users\LOKESH\17-12-1016\equitypoint-reels && python 07_youtube_analytics\scripts\own_report.py --check-pending && python 07_youtube_analytics\scripts\decide.py" /SC DAILY /ST 10:00
```
