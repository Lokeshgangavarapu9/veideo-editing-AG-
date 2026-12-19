"""Generate `02_references/audio_library/LIBRARY_MANIFEST.json` with durations and SHA-256 hashes."""

from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path

from qa_gate import load_config, resolve_binary

REPO_ROOT = Path(__file__).resolve().parent.parent
AUDIO_DIR = REPO_ROOT / "02_references" / "audio_library"
APPROVED_BGM = {
    "duru-bed-rhythm-perspective.mp3",
    "duru-bed-brainmap-leftpanel.mp3",
    "duru-bed-frame-gap.mp3",
}
BANNED_BGM = {
    "duru-ai-ep2-music.mp3",
    "duru-reacts.mp3",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def probe_duration(ffprobe: str, path: Path) -> float | None:
    res = subprocess.run(
        [ffprobe, "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(path)],
        capture_output=True,
        text=True,
    )
    try:
        return round(float(res.stdout.strip()), 2)
    except Exception:
        return None


def main() -> int:
    cfg = load_config()
    bins = cfg.get("binaries", {})
    ffprobe = resolve_binary("ffprobe", bins.get("ffprobe_env", "STUDIO_FFPROBE_EXE"), bins.get("ffprobe_fallback_globs", []))

    bgm_dir = AUDIO_DIR / "bgm"
    bgm_entries = []
    for p in sorted(bgm_dir.glob("*")):
        if not p.is_file():
            continue
        if p.name in APPROVED_BGM:
            status = "approved_default"
        elif p.name in BANNED_BGM:
            status = "banned"
        else:
            status = "available"
        bgm_entries.append({
            "file": f"bgm/{p.name}",
            "size_bytes": p.stat().st_size,
            "duration_s": probe_duration(ffprobe, p),
            "sha256": sha256_file(p),
            "status": status,
            "license": "CC0 / local library (see 02_references/AUDIO_CLIPS_REFERENCE.md)",
        })

    sfx_idx = AUDIO_DIR / "sfx_index.json"
    sfx_dir = AUDIO_DIR / "sfx"
    wav_count = len(list(sfx_dir.rglob("*.wav"))) if sfx_dir.exists() else 0

    manifest = {
        "version": "1.0.0",
        "note": "Tiny text manifest safe to commit to Git while heavy audio binaries remain in .gitignore.",
        "bgm_count": len(bgm_entries),
        "bgm_tracks": bgm_entries,
        "sfx_library": {
            "index_file": "sfx_index.json",
            "index_size_bytes": sfx_idx.stat().st_size if sfx_idx.exists() else 0,
            "index_sha256": sha256_file(sfx_idx) if sfx_idx.exists() else None,
            "wav_count": wav_count,
            "license": "CC0 / local library (see 02_references/AUDIO_CLIPS_REFERENCE.md)",
        },
    }

    out_path = AUDIO_DIR / "LIBRARY_MANIFEST.json"
    out_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"Wrote {out_path} ({len(bgm_entries)} BGM tracks, {wav_count} SFX WAVs)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
