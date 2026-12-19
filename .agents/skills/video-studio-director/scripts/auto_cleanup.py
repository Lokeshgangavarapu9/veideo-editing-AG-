"""Rolling 5-item auto-cleanup for AI Video Studio exports and working projects.

Keeps the 5 most recent dated bundles in:
  - 05_exports/shorts/
  - 05_exports/videos/

When a category exceeds 5 folders, deletes the oldest exported bundle(s) and any
matching source_project folder inside 04_projects/ so disk usage stays bounded.
Also purges temporary clips in 02_references/clips/.
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
EXPORTS_DIR = ROOT / "05_exports"
PROJECTS_DIR = ROOT / "04_projects"
TEMP_CLIPS_DIR = ROOT / "02_references" / "clips"


def extract_source_project(bundle_dir: Path) -> Path | None:
    for info_name in ("SHORT_INFO.md", "VIDEO_INFO.md"):
        info_file = bundle_dir / info_name
        if info_file.exists():
            text = info_file.read_text(encoding="utf-8", errors="ignore")
            m = re.search(r'source_project:\s*"?([^"\r\n]+)"?', text)
            if m:
                rel = m.group(1).strip().strip("/")
                candidate = (ROOT / rel).resolve()
                try:
                    candidate.relative_to(PROJECTS_DIR.resolve())
                    if candidate.exists() and candidate.is_dir():
                        return candidate
                except ValueError:
                    pass
    return None


def cleanup_category(category: str, keep: int, dry_run: bool) -> list[str]:
    cat_dir = EXPORTS_DIR / category
    if not cat_dir.exists():
        return []
    # Sort dated folders (YYYY-MM-DD...) oldest -> newest
    bundles = sorted(
        [d for d in cat_dir.iterdir() if d.is_dir() and re.match(r"^\d{4}-\d{2}-\d{2}", d.name)],
        key=lambda d: d.name,
    )
    removed: list[str] = []
    excess = len(bundles) - keep
    if excess <= 0:
        return removed

    for old_bundle in bundles[:excess]:
        proj = extract_source_project(old_bundle)
        if dry_run:
            removed.append(f"[DRY-RUN] Would delete {old_bundle.relative_to(ROOT)}")
            if proj:
                removed.append(f"[DRY-RUN] Would delete {proj.relative_to(ROOT)}")
        else:
            shutil.rmtree(old_bundle, ignore_errors=True)
            removed.append(f"Deleted {old_bundle.relative_to(ROOT)}")
            if proj:
                shutil.rmtree(proj, ignore_errors=True)
                removed.append(f"Deleted {proj.relative_to(ROOT)}")
    return removed


def main() -> int:
    parser = argparse.ArgumentParser(description="Keep only the latest N shorts and N videos.")
    parser.add_argument("--keep", type=int, default=5, help="Max bundles to keep per category (default: 5)")
    parser.add_argument("--dry-run", action="store_true", help="Preview deletions without removing files")
    args = parser.parse_args()

    actions: list[str] = []
    actions.extend(cleanup_category("shorts", args.keep, args.dry_run))
    actions.extend(cleanup_category("videos", args.keep, args.dry_run))

    # Clean temporary reference clips
    if TEMP_CLIPS_DIR.exists():
        for f in TEMP_CLIPS_DIR.iterdir():
            if f.is_file():
                if args.dry_run:
                    actions.append(f"[DRY-RUN] Would delete {f.relative_to(ROOT)}")
                else:
                    f.unlink(missing_ok=True)
                    actions.append(f"Deleted {f.relative_to(ROOT)}")

    if not actions:
        print(f"Storage clean: <= {args.keep} shorts and <= {args.keep} videos currently stored.")
    else:
        for line in actions:
            print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
