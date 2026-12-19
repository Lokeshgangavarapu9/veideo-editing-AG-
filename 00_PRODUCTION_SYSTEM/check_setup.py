"""Fail-closed setup and asset portability validator for the Antigravity AI Video Studio.

Usage:
    py -3.11 00_PRODUCTION_SYSTEM/check_setup.py
    python 00_PRODUCTION_SYSTEM/check_setup.py --json
"""

from __future__ import annotations

import argparse
import importlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path


def repo_root() -> Path:
    return Path(__file__).resolve().parent.parent


def dir_size_bytes(path: Path) -> int:
    total = 0
    if not path.exists():
        return 0
    for root, dirs, files in os.walk(path):
        dirs[:] = [d for d in dirs if d != ".git"]
        for fname in files:
            try:
                total += (Path(root) / fname).stat().st_size
            except OSError:
                pass
    return total


def check_cli(item: dict) -> dict:
    exe = item["check_cmd"][0]
    found = shutil.which(exe)
    if not found:
        status = "FAIL" if item["required"] else "WARN"
        return {
            "category": "cli",
            "name": item["name"],
            "status": status,
            "detail": f"Not found on PATH. {item['provision']}",
        }
    try:
        proc = subprocess.run(
            item["check_cmd"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        first_line = (proc.stdout or proc.stderr or "").strip().splitlines()
        version = first_line[0][:80] if first_line else "installed"
        return {
            "category": "cli",
            "name": item["name"],
            "status": "PASS",
            "detail": version,
        }
    except Exception as exc:
        status = "FAIL" if item["required"] else "WARN"
        return {
            "category": "cli",
            "name": item["name"],
            "status": status,
            "detail": f"Command error: {exc}",
        }


def check_python_pkg(item: dict) -> dict:
    try:
        importlib.import_module(item["import_name"])
        return {
            "category": "python",
            "name": item["pip_name"],
            "status": "PASS",
            "detail": f"import {item['import_name']} OK",
        }
    except ImportError:
        status = "FAIL" if item["required"] else "WARN"
        return {
            "category": "python",
            "name": item["pip_name"],
            "status": status,
            "detail": f"Missing. Run: {item['provision']}",
        }


def check_local_asset(root: Path, item: dict) -> dict:
    target = root / item["path"]
    kind = item["type"]
    fail_status = "FAIL" if item["required"] else "WARN"

    if kind == "file":
        if not target.is_file():
            return {
                "category": "asset",
                "name": item["id"],
                "status": fail_status,
                "detail": f"Missing {item['path']}. {item['provision']}",
            }
        size = target.stat().st_size
        expected = item.get("expected_bytes")
        note = f"{size:,} bytes"
        if expected and abs(size - expected) > expected * 0.05:
            note += f" (expected ~{expected:,} bytes)"
        return {
            "category": "asset",
            "name": item["id"],
            "status": "PASS",
            "detail": f"{item['path']} ({note})",
        }

    if kind == "dir_with_files":
        if not target.is_dir():
            return {
                "category": "asset",
                "name": item["id"],
                "status": fail_status,
                "detail": f"Missing directory {item['path']}. {item['provision']}",
            }
        missing = [f for f in item.get("required_files", []) if not (target / f).is_file()]
        if missing:
            return {
                "category": "asset",
                "name": item["id"],
                "status": fail_status,
                "detail": f"Missing required files in {item['path']}: {', '.join(missing)}",
            }
        return {
            "category": "asset",
            "name": item["id"],
            "status": "PASS",
            "detail": f"{item['path']} (all {len(item.get('required_files', []))} approved beds present)",
        }

    if kind == "dir_non_empty":
        if not target.is_dir():
            return {
                "category": "asset",
                "name": item["id"],
                "status": fail_status,
                "detail": f"Missing directory {item['path']}. {item['provision']}",
            }
        count = sum(1 for _ in target.rglob("*") if _.is_file())
        if count == 0:
            return {
                "category": "asset",
                "name": item["id"],
                "status": fail_status,
                "detail": f"Directory {item['path']} is empty. {item['provision']}",
            }
        return {
            "category": "asset",
            "name": item["id"],
            "status": "PASS",
            "detail": f"{item['path']} ({count} files)",
        }

    return {
        "category": "asset",
        "name": item["id"],
        "status": "WARN",
        "detail": f"Unknown asset check type: {kind}",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Antigravity Video Studio setup and local assets.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    root = repo_root()
    manifest_path = root / "00_PRODUCTION_SYSTEM" / "ASSET_MANIFEST.json"
    if not manifest_path.is_file():
        print(f"FAIL: Missing {manifest_path}", file=sys.stderr)
        return 1

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    results: list[dict] = []

    for cli in manifest.get("cli_tools", []):
        results.append(check_cli(cli))

    for pkg in manifest.get("python_packages", []):
        results.append(check_python_pkg(pkg))

    for asset in manifest.get("local_excluded_assets", []):
        results.append(check_local_asset(root, asset))

    # Workspace hygiene checks
    projects_dir = root / "04_projects"
    active_projects = (
        [p.name for p in projects_dir.iterdir() if p.is_dir() and not p.name.startswith("_")]
        if projects_dir.is_dir()
        else []
    )
    results.append({
        "category": "hygiene",
        "name": "04_projects_count",
        "status": "PASS" if len(active_projects) <= 5 else "WARN",
        "detail": f"{len(active_projects)} active project folders (target <= 5)",
    })

    size_gb = dir_size_bytes(root) / (1024 ** 3)
    cap_gb = float(manifest.get("storage_cap_gb", 10.0))
    results.append({
        "category": "hygiene",
        "name": "workspace_storage",
        "status": "PASS" if size_gb < cap_gb else "FAIL",
        "detail": f"{size_gb:.2f} GB / {cap_gb:.1f} GB cap",
    })

    fails = [r for r in results if r["status"] == "FAIL"]
    warns = [r for r in results if r["status"] == "WARN"]
    verdict = "FAIL" if fails else ("WARN" if warns else "PASS")

    if args.json:
        print(json.dumps({
            "manifest_version": manifest.get("manifest_version"),
            "verdict": verdict,
            "fail_count": len(fails),
            "warn_count": len(warns),
            "results": results,
        }, indent=2))
    else:
        print(f"Antigravity Video Studio Setup Check (manifest v{manifest.get('manifest_version')})")
        print("-" * 78)
        for r in results:
            print(f"[{r['status']:4s}] {r['category']:7s} | {r['name']:22s} | {r['detail']}")
        print("-" * 78)
        print(f"VERDICT: {verdict} ({len(fails)} fail, {len(warns)} warn)")

    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
