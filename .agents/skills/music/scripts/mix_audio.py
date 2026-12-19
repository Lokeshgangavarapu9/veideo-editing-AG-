"""Timeline BGM + SFX + Voiceover auto-ducking mixer for AI Video Studio.

Reads an AUDIO_PLAN.json (voiceover track, BGM track with sidechain ducking,
optional pre-twist silence dip, and timestamped SFX cues), mixes everything
through FFmpeg, and masters to 48 kHz stereo WAV at -14.0 LUFS / -1.0 dBTP.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

WINGET_FFMPEG_DIR = Path(
    r"C:\Users\LOKESH\AppData\Local\Microsoft\WinGet\Packages"
    r"\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe"
    r"\ffmpeg-9.1-full_build\bin"
)


def resolve_ffmpeg() -> str:
    candidate = WINGET_FFMPEG_DIR / "ffmpeg.exe"
    if candidate.exists():
        return str(candidate)
    found = shutil.which("ffmpeg")
    if found:
        return found
    raise FileNotFoundError("ffmpeg not found in PATH or WinGet packages.")


def resolve_path(base_dir: Path, raw: str) -> Path:
    p = Path(raw)
    return p if p.is_absolute() else (base_dir / p).resolve()


def main() -> int:
    parser = argparse.ArgumentParser(description="Mix VO + auto-ducked BGM + SFX from AUDIO_PLAN.json")
    parser.add_argument("--plan", required=True, type=Path, help="Path to AUDIO_PLAN.json")
    parser.add_argument("--out", required=True, type=Path, help="Output mastered stereo WAV path")
    args = parser.parse_args()

    plan_path = args.plan.resolve()
    base_dir = plan_path.parent
    plan = json.loads(plan_path.read_text(encoding="utf-8"))

    ffmpeg = resolve_ffmpeg()
    duration = float(plan["duration"])
    vo_path = resolve_path(base_dir, plan["voiceover"])
    if not vo_path.exists():
        raise FileNotFoundError(f"Missing voiceover file: {vo_path}")

    bgm_cfg = plan.get("bgm")
    sfx_list = plan.get("sfx", [])
    dip = plan.get("silence_dip")

    inputs: list[str] = ["-i", str(vo_path)]
    filters: list[str] = []

    # Input 0: Voiceover -> clean 48kHz stereo, high-pass 80Hz, split for mix + sidechain
    filters.append(
        f"[0:a]aresample=48000,aformat=channel_layouts=stereo,highpass=f=80,"
        f"apad=whole_dur={duration:.3f},atrim=0:{duration:.3f},asetpts=PTS-STARTPTS,"
        f"asplit=2[vo_main][vo_sc]"
    )

    mix_labels = ["[vo_main]"]
    next_idx = 1

    # Optional BGM track with loop, sidechain ducking under VO, fades, and silence dip
    if bgm_cfg and bgm_cfg.get("file"):
        bgm_path = resolve_path(base_dir, bgm_cfg["file"])
        if not bgm_path.exists():
            raise FileNotFoundError(f"Missing BGM file: {bgm_path}")
        inputs += ["-stream_loop", "-1", "-i", str(bgm_path)]
        base_db = float(bgm_cfg.get("base_db", -12.0))
        ratio = float(bgm_cfg.get("duck_ratio", 4.5))
        thresh = float(bgm_cfg.get("duck_threshold", 0.025))
        start_sec = max(0.0, float(bgm_cfg.get("start", 0.0)))
        delay_ms = int(round(start_sec * 1000))
        fade_in = float(bgm_cfg.get("fade_in", 0.25))
        fade_out = float(bgm_cfg.get("fade_out", 0.60))
        fade_out_start = max(start_sec, duration - fade_out)

        delay_filter = f"adelay={delay_ms}|{delay_ms}," if delay_ms > 0 else ""
        bgm_chain = (
            f"[{next_idx}:a]aresample=48000,aformat=channel_layouts=stereo,"
            f"{delay_filter}atrim=0:{duration:.3f},asetpts=PTS-STARTPTS,"
            f"volume={base_db}dB,"
            f"afade=t=in:st={start_sec:.3f}:d={fade_in:.3f},"
            f"afade=t=out:st={fade_out_start:.3f}:d={fade_out:.3f}"
        )
        if dip and dip.get("end", 0) > dip.get("start", 0):
            s = float(dip["start"])
            e = float(dip["end"])
            bgm_chain += f",volume=enable='between(t,{s:.3f},{e:.3f})':volume=0"
        bgm_chain += "[bgm_pre]"
        filters.append(bgm_chain)

        filters.append(
            f"[bgm_pre][vo_sc]sidechaincompress="
            f"threshold={thresh}:ratio={ratio}:attack=25:release=280:makeup=1[bgm_ducked]"
        )
        mix_labels.append("[bgm_ducked]")
        next_idx += 1

    # Timestamped SFX cues
    for i, cue in enumerate(sfx_list):
        sfx_path = resolve_path(base_dir, cue["file"])
        if not sfx_path.exists():
            print(f"Warning: skipping missing SFX {sfx_path}", file=sys.stderr)
            continue
        inputs += ["-i", str(sfx_path)]
        delay_ms = max(0, int(round(float(cue.get("time", 0.0)) * 1000)))
        gain_db = float(cue.get("gain_db", -9.0))
        label = f"[sfx_{i}]"
        filters.append(
            f"[{next_idx}:a]aresample=48000,aformat=channel_layouts=stereo,"
            f"volume={gain_db}dB,adelay={delay_ms}|{delay_ms},"
            f"apad=whole_dur={duration:.3f},atrim=0:{duration:.3f},asetpts=PTS-STARTPTS{label}"
        )
        mix_labels.append(label)
        next_idx += 1

    # Combine all buses, enforce clean silence dip across all layers, then two-pass -14 LUFS / <= -1.0 dBTP
    amix_in = "".join(mix_labels)
    pre_chain = f"{amix_in}amix=inputs={len(mix_labels)}:duration=first:dropout_transition=0:normalize=0"
    if dip and dip.get("end", 0) > dip.get("start", 0):
        s = float(dip["start"])
        e = float(dip["end"])
        fade = 0.015
        s0 = max(0.0, s - fade)
        e1 = e + fade
        pre_chain += (
            f",volume='if(between(t,{s:.3f},{e:.3f}),0,"
            f"if(between(t,{s0:.3f},{s:.3f}),({s:.3f}-t)/{fade:.3f},"
            f"if(between(t,{e:.3f},{e1:.3f}),(t-{e:.3f})/{fade:.3f},1)))':eval=frame"
        )
    pre_chain += "[pre_master]"
    filters.append(pre_chain)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp_dir:
        raw_mix = Path(tmp_dir) / "pre_master.wav"
        cmd1 = [
            ffmpeg,
            "-y",
            "-hide_banner",
            "-loglevel", "warning",
            *inputs,
            "-filter_complex", ";".join(filters),
            "-map", "[pre_master]",
            "-c:a", "pcm_f32le",
            "-ar", "48000",
            "-ac", "2",
            "-t", f"{duration:.3f}",
            str(raw_mix),
        ]
        subprocess.run(cmd1, check=True)

        # Pass 1: measure integrated loudness for linear two-pass loudnorm
        p1 = subprocess.run(
            [
                ffmpeg, "-y", "-hide_banner", "-i", str(raw_mix),
                "-af", "loudnorm=I=-14:TP=-1.0:LRA=7:print_format=json",
                "-f", "null", "-",
            ],
            capture_output=True, text=True, check=True,
        )
        m = re.search(r"\{\s*\"input_i\".*?\}", p1.stderr, re.DOTALL)
        if not m:
            raise RuntimeError(f"Failed to parse loudnorm pass1 stats:\n{p1.stderr}")
        st = json.loads(m.group(0))

        # Pass 2: linear loudnorm + true-peak safety ceiling (level=false disables auto-makeup boost)
        ln_af = (
            f"loudnorm=I=-14:TP=-1.0:LRA=7:"
            f"measured_I={st['input_i']}:measured_TP={st['input_tp']}:"
            f"measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}:"
            f"offset={st['target_offset']}:linear=true,"
            f"alimiter=limit=0.87:attack=3:release=50:level=false"
        )
        cmd2 = [
            ffmpeg,
            "-y",
            "-hide_banner",
            "-loglevel", "warning",
            "-i", str(raw_mix),
            "-af", ln_af,
            "-c:a", "pcm_s16le",
            "-ar", "48000",
            "-ac", "2",
            "-t", f"{duration:.3f}",
            str(args.out),
        ]
        subprocess.run(cmd2, check=True)
    print(f"Mastered audio written to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
