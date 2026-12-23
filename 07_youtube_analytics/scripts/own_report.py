#!/usr/bin/env python3
"""
Own-Channel YouTube Analytics Runner (Phases 1 & 3 — Elora / @eliora-h2z)

Features:
- Separate OAuth token file (token_analytics.json) outside the git repo so upload login is never overwritten.
- Strictly read-only scopes: youtube.readonly + yt-analytics.readonly (optional yt-analytics-monetary.readonly
  ONLY when monetary_enabled=true in config/settings.json after YPP approval).
- --sync-channel: imports already-published Shorts (<= 180s) from @eliora-h2z uploads playlist into data/videos.json
  without overwriting existing qa_gate, hook_variant, experiment tags, or completed_checkpoints.
- --register: registers a newly uploaded video_id with qa_gate.json fingerprint, hook_variant, and Phase 3 experiment tag.
- --check-pending: fetches any due 72h / 7d / 28d snapshots + automated 100-bucket Audience Retention curves
  (elapsedVideoTimeRatio -> audienceWatchRatio, relativeRetentionPerformance) + traffic sources (+ optional YPP revenue).
- Never prints secret values, never uses engagedViews/views as Viewed-vs-Swiped-Away, and never guesses Studio-only metrics.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sqlite3
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

ROOT_DIR = Path(__file__).resolve().parents[2]
ANALYTICS_DIR = Path(__file__).resolve().parents[1]
CONFIG_PATH = ANALYTICS_DIR / "config" / "settings.json"
VIDEOS_PATH = ANALYTICS_DIR / "data" / "videos.json"
DB_PATH = ANALYTICS_DIR / "data" / "analytics.db"

ISO_DURATION_RE = re.compile(
    r"^PT(?:(?P<h>\d+)H)?(?:(?P<m>\d+)M)?(?:(?P<s>\d+)S)?$"
)


def parse_iso_duration_seconds(duration_str: str) -> Optional[int]:
    if not duration_str:
        return None
    m = ISO_DURATION_RE.match(duration_str.strip())
    if not m:
        return None
    return int(m.group("h") or 0) * 3600 + int(m.group("m") or 0) * 60 + int(m.group("s") or 0)


def slugify(text: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "-", (text or "").lower()).strip("-")
    return s[:48] or "short"


def load_settings() -> Dict[str, Any]:
    with open(CONFIG_PATH, "r", encoding="utf-8") as fh:
        return json.load(fh)


def resolve_secret_paths(settings: Dict[str, Any]) -> tuple[Path, Path]:
    secrets_dir = (ROOT_DIR / settings["secrets_dir_relative"]).resolve()
    client_secret = secrets_dir / settings["client_secret_file"]
    token_file = secrets_dir / settings["token_file"]
    return client_secret, token_file


def get_active_scopes(settings: Dict[str, Any]) -> List[str]:
    scopes = list(settings["scopes"])
    if settings.get("monetary_enabled"):
        m_scope = settings.get(
            "monetary_scope",
            "https://www.googleapis.com/auth/yt-analytics-monetary.readonly",
        )
        if m_scope not in scopes:
            scopes.append(m_scope)
    return scopes


def init_db() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS snapshots (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            video_id TEXT NOT NULL,
            checkpoint TEXT NOT NULL,
            fetched_at TEXT NOT NULL,
            start_date TEXT NOT NULL,
            end_date TEXT NOT NULL,
            public_views INTEGER,
            public_likes INTEGER,
            public_comments INTEGER,
            analytics_views INTEGER,
            engaged_views INTEGER,
            estimated_minutes_watched REAL,
            average_view_duration REAL,
            average_view_percentage REAL,
            likes INTEGER,
            comments INTEGER,
            shares INTEGER,
            subscribers_gained INTEGER,
            subscribers_lost INTEGER,
            raw_json TEXT,
            UNIQUE(video_id, checkpoint)
        );

        CREATE TABLE IF NOT EXISTS retention_curves (
            video_id TEXT NOT NULL,
            checkpoint TEXT NOT NULL,
            elapsed_ratio REAL NOT NULL,
            audience_watch_ratio REAL,
            relative_retention REAL,
            PRIMARY KEY (video_id, checkpoint, elapsed_ratio)
        );

        CREATE TABLE IF NOT EXISTS traffic_sources (
            video_id TEXT NOT NULL,
            checkpoint TEXT NOT NULL,
            source_type TEXT NOT NULL,
            views INTEGER,
            estimated_minutes_watched REAL,
            PRIMARY KEY (video_id, checkpoint, source_type)
        );

        CREATE TABLE IF NOT EXISTS monetary_snapshots (
            video_id TEXT NOT NULL,
            checkpoint TEXT NOT NULL,
            fetched_at TEXT NOT NULL,
            estimated_revenue REAL,
            estimated_ad_revenue REAL,
            cpm REAL,
            playback_based_cpm REAL,
            PRIMARY KEY (video_id, checkpoint)
        );
        """
    )
    conn.commit()
    return conn


def load_videos() -> Dict[str, Any]:
    if not VIDEOS_PATH.exists():
        return {"schema_version": "1.0", "videos": []}
    with open(VIDEOS_PATH, "r", encoding="utf-8") as fh:
        return json.load(fh)


def save_videos(data: Dict[str, Any]) -> None:
    VIDEOS_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(VIDEOS_PATH, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2)
        fh.write("\n")


def get_credentials(settings: Dict[str, Any], interactive: bool = False):
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow

    py_cmd = settings.get("python_cmd", "py -3.11")
    scopes = get_active_scopes(settings)
    client_secret, token_file = resolve_secret_paths(settings)
    creds = None

    if token_file.exists():
        creds = Credentials.from_authorized_user_file(str(token_file), scopes)

    if creds and creds.expired and creds.refresh_token:
        try:
            creds.refresh(Request())
            token_file.write_text(creds.to_json(), encoding="utf-8")
        except Exception as exc:
            print(
                f"ERROR: Token refresh failed ({exc}). "
                "If your Google Cloud OAuth app is in Testing mode, refresh tokens expire every 7 days. "
                f"Run `{py_cmd} 07_youtube_analytics/scripts/own_report.py --auth` to re-authorize.",
                file=sys.stderr,
            )
            creds = None

    if not creds or not creds.valid:
        if not interactive:
            raise RuntimeError(
                f"Missing or expired analytics token at {token_file.name}. "
                f"Run `{py_cmd} 07_youtube_analytics/scripts/own_report.py --auth` first."
            )
        if not client_secret.exists():
            raise FileNotFoundError(
                f"Client secret file not found at expected external path: {client_secret}"
            )
        flow = InstalledAppFlow.from_client_secrets_file(str(client_secret), scopes)
        creds = flow.run_local_server(port=0, prompt="consent", access_type="offline")
        token_file.parent.mkdir(parents=True, exist_ok=True)
        token_file.write_text(creds.to_json(), encoding="utf-8")
        print(f"OK: Saved separate read-only analytics token to {token_file.name} (upload token untouched).")
        print("REMINDER: Publish your Google Cloud OAuth app out of Testing mode to avoid 7-day token expiry.")

    return creds


def fetch_video_snapshot(
    creds,
    video_id: str,
    published_date: str,
    checkpoint: str,
    monetary_enabled: bool = False,
) -> Dict[str, Any]:
    from googleapiclient.discovery import build

    yt_data = build("youtube", "v3", credentials=creds)
    yt_analytics = build("youtubeAnalytics", "v2", credentials=creds)

    today = dt.date.today().isoformat()
    start_date = published_date[:10]

    # 1. Public counters from Data API v3 (1 quota unit)
    public_views = public_likes = public_comments = None
    data_resp = yt_data.videos().list(part="statistics,snippet", id=video_id).execute()
    items = data_resp.get("items", [])
    if items:
        stats = items[0].get("statistics", {})
        public_views = int(stats["viewCount"]) if "viewCount" in stats else None
        public_likes = int(stats["likeCount"]) if "likeCount" in stats else None
        public_comments = int(stats["commentCount"]) if "commentCount" in stats else None

    # 2. Core own-channel metrics from YouTube Analytics API v2
    metrics_list = [
        "views",
        "engagedViews",
        "estimatedMinutesWatched",
        "averageViewDuration",
        "averageViewPercentage",
        "likes",
        "comments",
        "shares",
        "subscribersGained",
        "subscribersLost",
    ]
    core_resp = (
        yt_analytics.reports()
        .query(
            ids="channel==MINE",
            startDate=start_date,
            endDate=today,
            metrics=",".join(metrics_list),
            filters=f"video=={video_id}",
        )
        .execute()
    )
    core_map: Dict[str, Any] = {}
    headers = [h["name"] for h in core_resp.get("columnHeaders", [])]
    rows = core_resp.get("rows", [])
    if rows:
        core_map = dict(zip(headers, rows[0]))

    # 3. Automated Audience Retention curve (100 buckets via elapsedVideoTimeRatio)
    retention_rows: List[tuple[float, Optional[float], Optional[float]]] = []
    try:
        ret_resp = (
            yt_analytics.reports()
            .query(
                ids="channel==MINE",
                startDate=start_date,
                endDate=today,
                dimensions="elapsedVideoTimeRatio",
                metrics="audienceWatchRatio,relativeRetentionPerformance",
                filters=f"video=={video_id}",
            )
            .execute()
        )
        for row in ret_resp.get("rows", []):
            retention_rows.append((float(row[0]), float(row[1]), float(row[2]) if len(row) > 2 else None))
    except Exception as exc:
        print(f"WARN: Retention curve unavailable for {video_id} ({exc})", file=sys.stderr)

    # 4. Traffic sources breakdown
    traffic_rows: List[tuple[str, int, float]] = []
    try:
        tr_resp = (
            yt_analytics.reports()
            .query(
                ids="channel==MINE",
                startDate=start_date,
                endDate=today,
                dimensions="insightTrafficSourceType",
                metrics="views,estimatedMinutesWatched",
                filters=f"video=={video_id}",
                sort="-views",
            )
            .execute()
        )
        for row in tr_resp.get("rows", []):
            traffic_rows.append((str(row[0]), int(row[1]), float(row[2])))
    except Exception as exc:
        print(f"WARN: Traffic sources unavailable for {video_id} ({exc})", file=sys.stderr)

    # 5. Optional Phase 3 YPP Monetary Metrics (strictly gated on monetary_enabled=true)
    monetary_map: Optional[Dict[str, Any]] = None
    if monetary_enabled:
        try:
            mon_resp = (
                yt_analytics.reports()
                .query(
                    ids="channel==MINE",
                    startDate=start_date,
                    endDate=today,
                    metrics="estimatedRevenue,estimatedAdRevenue,cpm,playbackBasedCpm",
                    filters=f"video=={video_id}",
                )
                .execute()
            )
            m_headers = [h["name"] for h in mon_resp.get("columnHeaders", [])]
            m_rows = mon_resp.get("rows", [])
            if m_rows:
                monetary_map = dict(zip(m_headers, m_rows[0]))
        except Exception as exc:
            print(f"WARN: Monetary metrics unavailable for {video_id} ({exc})", file=sys.stderr)

    return {
        "video_id": video_id,
        "checkpoint": checkpoint,
        "fetched_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "start_date": start_date,
        "end_date": today,
        "public_views": public_views,
        "public_likes": public_likes,
        "public_comments": public_comments,
        "core": core_map,
        "retention_rows": retention_rows,
        "traffic_rows": traffic_rows,
        "monetary": monetary_map,
    }


def save_snapshot(conn: sqlite3.Connection, snap: Dict[str, Any]) -> None:
    core = snap["core"]
    conn.execute(
        """
        INSERT OR REPLACE INTO snapshots (
            video_id, checkpoint, fetched_at, start_date, end_date,
            public_views, public_likes, public_comments,
            analytics_views, engaged_views, estimated_minutes_watched,
            average_view_duration, average_view_percentage,
            likes, comments, shares, subscribers_gained, subscribers_lost, raw_json
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            snap["video_id"],
            snap["checkpoint"],
            snap["fetched_at"],
            snap["start_date"],
            snap["end_date"],
            snap["public_views"],
            snap["public_likes"],
            snap["public_comments"],
            core.get("views"),
            core.get("engagedViews"),
            core.get("estimatedMinutesWatched"),
            core.get("averageViewDuration"),
            core.get("averageViewPercentage"),
            core.get("likes"),
            core.get("comments"),
            core.get("shares"),
            core.get("subscribersGained"),
            core.get("subscribersLost"),
            json.dumps(core),
        ),
    )

    conn.execute(
        "DELETE FROM retention_curves WHERE video_id = ? AND checkpoint = ?",
        (snap["video_id"], snap["checkpoint"]),
    )
    for elapsed, watch_ratio, rel_ret in snap["retention_rows"]:
        conn.execute(
            "INSERT INTO retention_curves (video_id, checkpoint, elapsed_ratio, audience_watch_ratio, relative_retention) VALUES (?, ?, ?, ?, ?)",
            (snap["video_id"], snap["checkpoint"], elapsed, watch_ratio, rel_ret),
        )

    conn.execute(
        "DELETE FROM traffic_sources WHERE video_id = ? AND checkpoint = ?",
        (snap["video_id"], snap["checkpoint"]),
    )
    for src, views, mins in snap["traffic_rows"]:
        conn.execute(
            "INSERT INTO traffic_sources (video_id, checkpoint, source_type, views, estimated_minutes_watched) VALUES (?, ?, ?, ?, ?)",
            (snap["video_id"], snap["checkpoint"], src, views, mins),
        )

    if snap.get("monetary"):
        m = snap["monetary"]
        conn.execute(
            """
            INSERT OR REPLACE INTO monetary_snapshots (
                video_id, checkpoint, fetched_at,
                estimated_revenue, estimated_ad_revenue, cpm, playback_based_cpm
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                snap["video_id"],
                snap["checkpoint"],
                snap["fetched_at"],
                m.get("estimatedRevenue"),
                m.get("estimatedAdRevenue"),
                m.get("cpm"),
                m.get("playbackBasedCpm"),
            ),
        )

    conn.commit()


def cmd_sync_channel(settings: Dict[str, Any]) -> None:
    """Import already-published Shorts (<= max_short_duration_seconds) from @eliora-h2z uploads playlist."""
    from googleapiclient.discovery import build

    max_dur = int(settings.get("phase2_benchmarks", {}).get("max_short_duration_seconds", 180))
    creds = get_credentials(settings, interactive=False)
    yt_data = build("youtube", "v3", credentials=creds)

    ch_resp = yt_data.channels().list(part="contentDetails", mine=True).execute()
    ch_items = ch_resp.get("items", [])
    if not ch_items:
        print("SYNC_CHANNEL: No channel found for authenticated account.")
        return

    uploads_id = ch_items[0]["contentDetails"]["relatedPlaylists"]["uploads"]
    pl_resp = (
        yt_data.playlistItems()
        .list(part="contentDetails", playlistId=uploads_id, maxResults=50)
        .execute()
    )
    vids = [
        it["contentDetails"]["videoId"]
        for it in pl_resp.get("items", [])
        if it.get("contentDetails", {}).get("videoId")
    ]
    if not vids:
        print("SYNC_CHANNEL: 0 uploads found on channel.")
        return

    det_resp = (
        yt_data.videos()
        .list(part="snippet,contentDetails,status", id=",".join(vids))
        .execute()
    )

    reg = load_videos()
    existing_ids = {v["video_id"] for v in reg["videos"]}
    added = 0
    for item in det_resp.get("items", []):
        vid = item["id"]
        if vid in existing_ids:
            continue
        dur_s = parse_iso_duration_seconds(item.get("contentDetails", {}).get("duration", ""))
        if dur_s is None or dur_s == 0 or dur_s > max_dur:
            continue
        snippet = item.get("snippet", {})
        pub_at = snippet.get("publishedAt") or dt.datetime.now(dt.timezone.utc).isoformat()
        title = snippet.get("title", vid)
        entry = {
            "video_id": vid,
            "slug": f"{pub_at[:10]}-{slugify(title)}",
            "title": title,
            "published_at": pub_at,
            "duration_seconds": dur_s,
            "privacy_status": item.get("status", {}).get("privacyStatus", "unknown"),
            "hook_variant": "untagged",
            "editorial_mode": "unspecified",
            "experiment_id": None,
            "experiment_variant": None,
            "qa_gate": None,
            "completed_checkpoints": [],
        }
        reg["videos"].append(entry)
        added += 1

    save_videos(reg)
    print(f"SYNC_CHANNEL: Added {added} existing Short(s) (total registered={len(reg['videos'])}).")


def cmd_register(args: argparse.Namespace) -> None:
    reg = load_videos()
    qa_summary: Optional[Dict[str, Any]] = None
    if args.qa_json:
        qa_path = Path(args.qa_json)
        if not qa_path.is_absolute():
            qa_path = ROOT_DIR / qa_path
        if qa_path.exists():
            qa_summary = json.loads(qa_path.read_text(encoding="utf-8"))
        else:
            print(f"WARN: qa_gate.json not found at {qa_path}; registering without QA fingerprint.", file=sys.stderr)

    existing = next((v for v in reg["videos"] if v["video_id"] == args.video_id), None)
    published_at = (
        args.published_at
        or (existing.get("published_at") if existing else None)
        or dt.datetime.now(dt.timezone.utc).isoformat()
    )
    entry = {
        "video_id": args.video_id,
        "slug": args.slug,
        "title": args.title or (existing.get("title") if existing else args.slug),
        "published_at": published_at,
        "hook_variant": args.hook,
        "editorial_mode": args.mode or (existing.get("editorial_mode") if existing else "unspecified"),
        "experiment_id": args.experiment_id or (existing.get("experiment_id") if existing else None),
        "experiment_variant": args.variant or (existing.get("experiment_variant") if existing else None),
        "qa_gate": qa_summary if qa_summary is not None else (existing.get("qa_gate") if existing else None),
        "completed_checkpoints": existing.get("completed_checkpoints", []) if existing else [],
    }
    reg["videos"] = [v for v in reg["videos"] if v["video_id"] != args.video_id]
    reg["videos"].append(entry)
    save_videos(reg)
    print(
        f"REGISTERED: {args.video_id} ({args.slug}, hook={args.hook}, "
        f"exp={entry['experiment_id'] or 'none'}:{entry['experiment_variant'] or 'none'}, "
        f"published_at={published_at})"
    )


def cmd_status(settings: Dict[str, Any]) -> None:
    client_secret, token_file = resolve_secret_paths(settings)
    reg = load_videos()
    now = dt.datetime.now(dt.timezone.utc)
    checkpoints = settings["checkpoints_hours"]

    def safe_path_state(p: Path, missing_label: str) -> str:
        try:
            return "FOUND" if p.exists() else missing_label
        except PermissionError:
            return "EXTERNAL_PROTECTED (run in local terminal)"

    print(f"Channel Handle   : {settings['channel_handle']} (Phase {settings.get('phase', 3)})")
    print(f"Client Secret    : {safe_path_state(client_secret, 'MISSING')} ({client_secret.name})")
    print(f"Analytics Token  : {safe_path_state(token_file, 'NOT_AUTHORIZED_YET')} ({token_file.name})")
    print(f"Monetary Scope   : {'ENABLED' if settings.get('monetary_enabled') else 'DISABLED (until YPP approved)'}")
    print(f"Registered Videos: {len(reg['videos'])}")

    pending_count = 0
    for v in reg["videos"]:
        pub = dt.datetime.fromisoformat(v["published_at"].replace("Z", "+00:00"))
        age_h = (now - pub).total_seconds() / 3600.0
        done = set(v.get("completed_checkpoints", []))
        due = [cp for cp, hrs in checkpoints.items() if age_h >= hrs and cp not in done]
        pending_count += len(due)
        print(
            f"  - {v['video_id']} | {v['slug']} | hook={v.get('hook_variant', '?')} "
            f"| age={age_h:.1f}h | done={sorted(done)} | due={due}"
        )
    print(f"Pending Reports  : {pending_count}")


def cmd_check_pending(settings: Dict[str, Any]) -> None:
    conn = init_db()
    reg = load_videos()
    now = dt.datetime.now(dt.timezone.utc)
    checkpoints = settings["checkpoints_hours"]
    monetary_enabled = bool(settings.get("monetary_enabled", False))

    due_jobs: List[tuple[Dict[str, Any], str]] = []
    for v in reg["videos"]:
        pub = dt.datetime.fromisoformat(v["published_at"].replace("Z", "+00:00"))
        age_h = (now - pub).total_seconds() / 3600.0
        done = set(v.get("completed_checkpoints", []))
        for cp, hrs in checkpoints.items():
            if age_h >= hrs and cp not in done:
                due_jobs.append((v, cp))

    if not due_jobs:
        print("CHECK_PENDING: 0 checkpoints due right now.")
        return

    creds = get_credentials(settings, interactive=False)
    for v, cp in due_jobs:
        print(f"Fetching {v['video_id']} ({v['slug']}) checkpoint={cp} ...")
        snap = fetch_video_snapshot(
            creds, v["video_id"], v["published_at"], cp, monetary_enabled=monetary_enabled
        )
        save_snapshot(conn, snap)
        v.setdefault("completed_checkpoints", []).append(cp)
        print(
            f"  SAVED {cp}: engagedViews={snap['core'].get('engagedViews')} "
            f"avgViewPct={snap['core'].get('averageViewPercentage')} "
            f"retentionBuckets={len(snap['retention_rows'])}"
        )

    save_videos(reg)


def main() -> None:
    parser = argparse.ArgumentParser(description="Phases 1 & 3 Own-Channel YouTube Analytics Runner")
    parser.add_argument("--init-db", action="store_true", help="Initialize SQLite analytics.db")
    parser.add_argument("--auth", action="store_true", help="Run OAuth flow and save separate token_analytics.json")
    parser.add_argument("--status", action="store_true", help="Show OAuth readiness, videos, and pending checkpoints")
    parser.add_argument("--sync-channel", action="store_true", help="Import existing Shorts from @eliora-h2z uploads playlist")
    parser.add_argument("--check-pending", action="store_true", help="Fetch any due 72h/7d/28d checkpoints")
    parser.add_argument("--register", action="store_true", help="Register an uploaded video_id with QA & experiment metadata")
    parser.add_argument("--video-id", help="YouTube video ID")
    parser.add_argument("--slug", help="Local project slug")
    parser.add_argument("--title", help="Video title")
    parser.add_argument("--hook", default="A", help="Chosen Hook Lab variant (A/B/C)")
    parser.add_argument("--mode", help="Primary editorial mode")
    parser.add_argument("--experiment-id", help="Optional Phase 3 experiment ID (e.g. exp-001-hook-style)")
    parser.add_argument("--variant", help="Optional Phase 3 experiment variant label")
    parser.add_argument("--qa-json", help="Path to qa_gate.json")
    parser.add_argument("--published-at", help="ISO-8601 UTC publish timestamp")
    parser.add_argument("--checkpoint", help="Manual checkpoint label for single-video fetch")
    args = parser.parse_args()

    settings = load_settings()

    if args.init_db:
        init_db().close()
        print(f"DB_READY: {DB_PATH}")
    elif args.auth:
        get_credentials(settings, interactive=True)
    elif args.status:
        cmd_status(settings)
    elif args.sync_channel:
        cmd_sync_channel(settings)
    elif args.register:
        if not args.video_id or not args.slug:
            parser.error("--register requires --video-id and --slug")
        cmd_register(args)
    elif args.check_pending:
        cmd_check_pending(settings)
    elif args.video_id and args.checkpoint:
        conn = init_db()
        reg = load_videos()
        match = next((v for v in reg["videos"] if v["video_id"] == args.video_id), None)
        pub_date = match["published_at"] if match else dt.date.today().isoformat()
        creds = get_credentials(settings, interactive=False)
        snap = fetch_video_snapshot(
            creds,
            args.video_id,
            pub_date,
            args.checkpoint,
            monetary_enabled=bool(settings.get("monetary_enabled", False)),
        )
        save_snapshot(conn, snap)
        print(f"SAVED manual snapshot for {args.video_id} ({args.checkpoint}).")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
