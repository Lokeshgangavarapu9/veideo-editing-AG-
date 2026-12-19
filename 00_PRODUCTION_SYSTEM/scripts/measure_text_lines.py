"""Measure exact text-line Y coordinates in light-mode PNG screenshots (tweets, papers, articles).

Eliminates manual CSS guesswork for animated highlighter bars.

Usage:
  py -3.11 00_PRODUCTION_SYSTEM/scripts/measure_text_lines.py path/to/screenshot.png
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from PIL import Image


def detect_text_lines(image_path: Path, dark_thresh: int = 215, min_dark_px: int = 12, min_height: int = 8):
    img = Image.open(image_path).convert("L")
    w, h = img.size
    pixels = img.load()

    row_counts = []
    for y in range(h):
        cnt = 0
        for x in range(w):
            if pixels[x, y] < dark_thresh:
                cnt += 1
        row_counts.append(cnt)

    lines = []
    in_line = False
    start_y = 0
    for y, cnt in enumerate(row_counts):
        if cnt >= min_dark_px and not in_line:
            in_line = True
            start_y = y
        elif cnt < min_dark_px and in_line:
            in_line = False
            if y - start_y >= min_height:
                # Find horizontal bounds for this line
                min_x, max_x = w, 0
                for ly in range(start_y, y):
                    for x in range(w):
                        if pixels[x, ly] < dark_thresh:
                            if x < min_x:
                                min_x = x
                            if x > max_x:
                                max_x = x
                pad_y = max(2, int((y - start_y) * 0.14))
                top_px = max(0, start_y - pad_y)
                bot_px = min(h, y + pad_y)
                lines.append({
                    "line_index": len(lines) + 1,
                    "top_px": top_px,
                    "bottom_px": bot_px,
                    "height_px": bot_px - top_px,
                    "left_px": min_x,
                    "right_px": max_x,
                    "width_px": max(0, max_x - min_x),
                    "top_pct": round(top_px / h * 100, 3),
                    "height_pct": round((bot_px - top_px) / h * 100, 3),
                    "left_pct": round(min_x / w * 100, 3),
                    "width_pct": round(max(0, max_x - min_x) / w * 100, 3),
                })

    return {"file": str(image_path), "width": w, "height": h, "lines": lines}


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: py -3.11 measure_text_lines.py <image.png>", file=sys.stderr)
        return 1
    result = detect_text_lines(Path(sys.argv[1]))
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
