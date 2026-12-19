"""Local Kokoro-82M (ONNX) TTS generator with automatic word-level & Pro Caption timing export.

Usage:
  Single line:
    py -3.11 tts_kokoro.py --text "Hello world." --out out.wav --voice af_heart --speed 1.05

  Batch segments JSON ([{"id": "s01", "text": "..."}, ...]):
    py -3.11 tts_kokoro.py --segments segments.json --out-dir assets/audio/vo --voice af_heart --speed 1.05
    (Automatically writes <out-dir>/word_timings.json for beat-locked Pro Captions!)

  List voices:
    py -3.11 tts_kokoro.py --list-voices
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

STUDIO_ROOT = Path(__file__).resolve().parents[4]
MODEL_DIR = STUDIO_ROOT / "02_references" / "tts_models" / "kokoro"
PYLIBS_DIR = MODEL_DIR / "pylibs"
if PYLIBS_DIR.exists() and str(PYLIBS_DIR) not in sys.path:
    sys.path.insert(0, str(PYLIBS_DIR))

import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

DEFAULT_MODEL = MODEL_DIR / "kokoro-v1.0.fp16.onnx"
DEFAULT_VOICES = MODEL_DIR / "voices-v1.0.bin"


def resolve_voice(kokoro: Kokoro, voice_spec: str):
    """Return either a single voice name or a blended voice embedding array."""
    if ":" not in voice_spec:
        return voice_spec
    parts = [p.strip() for p in voice_spec.split(",") if p.strip()]
    styles = []
    weights = []
    for part in parts:
        name, weight_str = part.split(":", 1)
        styles.append(kokoro.get_voice_style(name.strip()))
        weights.append(float(weight_str.strip()))
    total = sum(weights) or 1.0
    blended = sum(s * (w / total) for s, w in zip(styles, weights))
    return blended


def estimate_word_timings(samples: np.ndarray, sample_rate: int, text: str) -> list[dict]:
    """Compute speech-envelope + syllable-weighted word timestamps inside a synthesized WAV."""
    words = [w for w in text.strip().split() if w]
    if not words or len(samples) == 0:
        return []

    abs_s = np.abs(samples.astype(np.float32))
    thresh = max(0.008, float(np.max(abs_s)) * 0.03)
    active = np.where(abs_s > thresh)[0]
    if len(active) == 0:
        start_s, end_s = 0.0, len(samples) / float(sample_rate)
    else:
        start_s = max(0.0, active[0] / float(sample_rate))
        end_s = min(len(samples) / float(sample_rate), active[-1] / float(sample_rate))

    span = max(0.05, end_s - start_s)

    def word_weight(w: str) -> float:
        clean = re.sub(r"[^a-zA-Z0-9]", "", w)
        syllables = max(1, len(re.findall(r"[aeiouyAEIOUY]+", clean)) or max(1, len(clean) // 3))
        punct_pause = 0.35 if w.endswith((".", "!", "?", "—")) else (0.18 if w.endswith((",", ":", ";")) else 0.0)
        return float(syllables) + 0.15 * len(clean) + punct_pause

    weights = [word_weight(w) for w in words]
    total_w = sum(weights) or 1.0

    timings = []
    cur = start_s
    for w, wt in zip(words, weights):
        dur = span * (wt / total_w)
        timings.append({
            "word": w,
            "start": round(cur, 3),
            "end": round(cur + dur, 3),
        })
        cur += dur
    return timings


def chunk_pro_captions(word_timings: list[dict], max_words: int = 3) -> list[dict]:
    """Group word timings into punchy 2-3 word Pro Caption beats."""
    chunks = []
    buf = []
    for wt in word_timings:
        buf.append(wt)
        ends_clause = wt["word"].endswith((".", "!", "?", ",", "—", ":"))
        if len(buf) >= max_words or (ends_clause and len(buf) >= 2):
            chunks.append({
                "text": " ".join(x["word"] for x in buf),
                "start": buf[0]["start"],
                "end": buf[-1]["end"],
                "words": buf,
            })
            buf = []
    if buf:
        chunks.append({
            "text": " ".join(x["word"] for x in buf),
            "start": buf[0]["start"],
            "end": buf[-1]["end"],
            "words": buf,
        })
    return chunks


def synthesize_one(kokoro: Kokoro, text: str, out_path: Path, voice_spec: str, speed: float, lang: str) -> tuple[float, list[dict]]:
    voice = resolve_voice(kokoro, voice_spec)
    samples, sample_rate = kokoro.create(text, voice=voice, speed=speed, lang=lang)
    arr = np.asarray(samples, dtype=np.float32)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    sf.write(str(out_path), arr, sample_rate, subtype="PCM_16")
    dur = round(len(arr) / float(sample_rate), 4)
    w_timings = estimate_word_timings(arr, sample_rate, text)
    return dur, w_timings


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate natural local voiceovers with Kokoro-82M ONNX.")
    parser.add_argument("--text", type=str, help="Single text string to synthesize.")
    parser.add_argument("--out", type=Path, help="Output WAV path (used with --text).")
    parser.add_argument("--segments", type=Path, help="JSON file with list of {id, text} segments.")
    parser.add_argument("--out-dir", type=Path, help="Output directory for segment WAVs.")
    parser.add_argument("--voice", type=str, default="af_heart", help="Voice name or blend (Elora default: af_heart; e.g. af_heart:60,af_bella:40).")
    parser.add_argument("--speed", type=float, default=1.05, help="Speech speed multiplier (default: 1.05).")
    parser.add_argument("--lang", type=str, default="en-us", help="Language code (default: en-us).")
    parser.add_argument("--model", type=Path, default=DEFAULT_MODEL)
    parser.add_argument("--voices-bin", type=Path, default=DEFAULT_VOICES)
    parser.add_argument("--list-voices", action="store_true", help="List available voices and exit.")
    args = parser.parse_args()

    if not args.model.exists() or not args.voices_bin.exists():
        raise FileNotFoundError(
            f"Missing Kokoro ONNX files in {MODEL_DIR}. Expected {args.model.name} and {args.voices_bin.name}."
        )

    kokoro = Kokoro(str(args.model), str(args.voices_bin))

    if args.list_voices:
        voices = sorted(kokoro.get_voices())
        print(f"{len(voices)} voices available:")
        print(", ".join(voices))
        return 0

    if args.text:
        if not args.out:
            parser.error("--out is required when using --text")
        dur, w_timings = synthesize_one(kokoro, args.text, args.out, args.voice, args.speed, args.lang)
        print(json.dumps({
            "out": str(args.out),
            "voice": args.voice,
            "duration_sec": dur,
            "words": w_timings,
            "pro_captions": chunk_pro_captions(w_timings),
        }, indent=2))
        return 0

    if args.segments:
        if not args.out_dir:
            parser.error("--out-dir is required when using --segments")
        items = json.loads(args.segments.read_text(encoding="utf-8"))
        results = []
        for idx, item in enumerate(items, 1):
            seg_id = str(item.get("id") or f"seg_{idx:02d}")
            seg_text = str(item["text"]).strip()
            seg_voice = str(item.get("voice") or args.voice)
            seg_speed = float(item.get("speed") or args.speed)
            seg_lang = str(item.get("lang") or args.lang)
            out_wav = args.out_dir / f"{seg_id}.wav"
            dur, w_timings = synthesize_one(kokoro, seg_text, out_wav, seg_voice, seg_speed, seg_lang)
            results.append({
                "id": seg_id,
                "file": str(out_wav),
                "voice": seg_voice,
                "duration_sec": dur,
                "words": w_timings,
                "pro_captions": chunk_pro_captions(w_timings),
            })
        timings_path = args.out_dir / "word_timings.json"
        timings_path.write_text(json.dumps(results, indent=2), encoding="utf-8")
        print(json.dumps(results, indent=2))
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
