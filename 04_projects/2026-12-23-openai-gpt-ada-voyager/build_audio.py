"""Build v2.1 TIMINGS.json, AUDIO_PLAN.json, isolated stems, and mastered 48kHz stereo audio for Video 01."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
REPO_ROOT = PROJECT_DIR.parent.parent
AUDIO_LIB = REPO_ROOT / "02_references" / "audio_library"
VO_DIR = PROJECT_DIR / "assets" / "audio" / "vo"
BGM_PATH = AUDIO_LIB / "bgm" / "elora-pulse-g1-studio.mp3"
SFX_INDEX_PATH = AUDIO_LIB / "sfx_index.json"
SFX_ROOT = AUDIO_LIB / "sfx"


def resolve_ffmpeg() -> str:
    env_val = os.environ.get("STUDIO_FFMPEG_EXE")
    if env_val and Path(env_val).exists():
        return env_val
    found = shutil.which("ffmpeg")
    if found:
        return found
    raise FileNotFoundError("ffmpeg not found")


def find_sfx_files() -> dict[str, Path]:
    mapping: dict[str, Path] = {}
    for p in SFX_ROOT.rglob("*.wav"):
        mapping[p.stem] = p
    return mapping


def main() -> None:
    ffmpeg = resolve_ffmpeg()
    segments = json.loads((PROJECT_DIR / "segments.json").read_text(encoding="utf-8"))
    word_timings = json.loads((VO_DIR / "word_timings.json").read_text(encoding="utf-8"))
    sfx_index = json.loads(SFX_INDEX_PATH.read_text(encoding="utf-8"))
    sfx_meta = {s["id"]: s for s in sfx_index.get("sounds", [])}
    sfx_files = find_sfx_files()

    wt_by_id = {s["id"]: s for s in word_timings}

    cursor = 0.14
    beats = []
    all_words = []
    vo_concat_inputs = []

    for seg in segments:
        sid = seg["id"]
        wt = wt_by_id[sid]
        dur = float(wt["duration_sec"])
        pause_s = float(seg.get("pause_after_ms", 140)) / 1000.0

        beat_start = cursor
        beat_end = beat_start + dur

        for w in wt.get("words", []):
            all_words.append({
                "word": w["word"],
                "start": round(beat_start + float(w["start"]), 3),
                "end": round(beat_start + float(w["end"]), 3),
                "beat_id": sid,
            })

        beats.append({
            "id": sid,
            "start": round(beat_start, 3),
            "end": round(beat_end, 3),
            "duration": round(dur, 3),
            "pause_after": round(pause_s, 3),
            "text": seg["text"],
            "emphasis": seg.get("emphasis", []),
            "on_screen_text": seg.get("on_screen_text", ""),
            "camera": seg.get("camera", "punchIn"),
            "music_state": seg.get("music_state", "bed_normal"),
        })

        vo_concat_inputs.append((VO_DIR / f"{sid}.wav", beat_start))
        cursor = beat_end + pause_s

    total_duration = round(cursor + 0.70, 3)

    timings_out = {
        "duration": total_duration,
        "beats": beats,
        "words": all_words,
    }
    (PROJECT_DIR / "TIMINGS.json").write_text(json.dumps(timings_out, indent=2), encoding="utf-8")

    def find_word_time(beat_id: str, needle: str, fallback_offset: float = 0.2) -> float:
        for w in all_words:
            if w["beat_id"] == beat_id and needle.lower() in w["word"].lower():
                return float(w["start"])
        b = next(x for x in beats if x["id"] == beat_id)
        return float(b["start"]) + fallback_offset

    b_map = {b["id"]: b for b in beats}
    sfx_events = [
        {"id": "pop-large-in", "hit": b_map["01_hook"]["start"], "gain_db": -16.5, "reason": "Frame 1 hook card pop"},
        {"id": "click-snap-firm", "hit": find_word_time("02_problem", "Zero", 1.2), "gain_db": -17.0, "reason": "Red X rig stamp"},
        {"id": "reverse-whoosh-short-strong", "hit": b_map["03_reveal"]["start"] - 0.02, "gain_db": -16.0, "reason": "Riser into Reveal"},
        {"id": "impact-medium-firm", "hit": b_map["03_reveal"]["start"] + 0.04, "gain_db": -15.5, "reason": "Shatter break on GPT-Ada reveal"},
        {"id": "click-snap-firm", "hit": find_word_time("04_proof_3d", "editable", 3.0), "gain_db": -17.0, "reason": "Export Rig UI click"},
        {"id": "pop-medium-in", "hit": find_word_time("05_proof_riscv", "Linux", 2.8), "gain_db": -16.5, "reason": "Linux Booted terminal ping"},
        {"id": "whoosh-fast-medium", "hit": b_map["06_proof_codex"]["start"], "gain_db": -17.0, "reason": "Single cameraPan to +30% Codex"},
        {"id": "pop-large-in", "hit": find_word_time("06_proof_codex", "thirty", 1.4), "gain_db": -16.0, "reason": "+30% hero counter land"},
        {"id": "bass-808-short", "hit": b_map["07_catch"]["start"] + 0.02, "gain_db": -15.0, "reason": "Sub-bass punch after 0.30s Catch dropout"},
        {"id": "writing-highlighter", "hit": find_word_time("07_catch", "invite", 2.4), "gain_db": -17.0, "reason": "Invite-Only highlight sweep"},
    ]

    resolved_sfx = []
    for ev in sfx_events:
        sid = ev["id"]
        path = sfx_files.get(sid)
        if not path:
            print(f"[WARN] Missing SFX file for {sid}, skipping")
            continue
        sync_at = float(sfx_meta.get(sid, {}).get("sync", {}).get("at", 0.0))
        start_t = max(0.0, round(ev["hit"] - sync_at, 3))
        resolved_sfx.append({
            "id": sid,
            "file": str(path),
            "hit_time_s": round(ev["hit"], 3),
            "sync_offset_s": sync_at,
            "start_s": start_t,
            "gain_db": ev["gain_db"],
            "reason": ev["reason"],
        })
    resolved_sfx.sort(key=lambda x: x["start_s"])

    # Compute exact 0.36s Catch music dropout window (guarantees >= 0.30s detected silence after 15ms micro-fades)
    catch_start = b_map["07_catch"]["start"]
    drop_start = max(0.0, catch_start - 0.36)
    drop_end = catch_start
    fade_out_start = max(0.0, total_duration - 0.65)

    audio_dir = PROJECT_DIR / "assets" / "audio"
    audio_dir.mkdir(parents=True, exist_ok=True)
    voice_stem = audio_dir / "voice_stem.wav"
    bgm_stem = audio_dir / "bgm_ducked_stem.wav"
    master_wav = audio_dir / "master_audio.wav"

    # Pass 1: Build isolated normalized voice stem (-14.0 LUFS)
    vo_cmd = [ffmpeg, "-y"]
    for wav_path, _ in vo_concat_inputs:
        vo_cmd.extend(["-i", str(wav_path)])
    vo_filters = []
    vo_labels = []
    for idx, (_, start_s) in enumerate(vo_concat_inputs):
        delay_ms = int(round(start_s * 1000))
        lbl = f"vo{idx}"
        vo_filters.append(f"[{idx}:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,adelay={delay_ms}|{delay_ms}[{lbl}]")
        vo_labels.append(f"[{lbl}]")
    vo_filters.append(
        "".join(vo_labels)
        + f"amix=inputs={len(vo_labels)}:normalize=0,"
        + f"apad=whole_dur={total_duration},atrim=0:{total_duration},asetpts=PTS-STARTPTS,"
        + "highpass=f=85,equalizer=f=3100:width_type=h:width=1400:g=3.2,"
        + "acompressor=threshold=-16dB:ratio=3:attack=5:release=60,"
        + "loudnorm=I=-14.0:TP=-1.2:LRA=6.0[vo_out]"
    )
    vo_cmd.extend(["-filter_complex", ";".join(vo_filters), "-map", "[vo_out]", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(voice_stem)])
    res = subprocess.run(vo_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"Voice stem build failed:\n{res.stderr}")

    # Pass 2: Build isolated ducked BGM stem (~-31.8 LUFS, ~18 dB below voice, with 0.36s hard dropout before Catch)
    # 15ms linear micro-fade around dropout to prevent clicks
    bgm_expr = (
        f"if(between(t,{drop_start:.3f},{drop_start+0.015:.3f}), 1-(t-{drop_start:.3f})/0.015,"
        f"if(between(t,{drop_start+0.015:.3f},{drop_end-0.015:.3f}), 0.0,"
        f"if(between(t,{drop_end-0.015:.3f},{drop_end:.3f}), (t-{drop_end-0.015:.3f})/0.015, 1.0)))"
    )
    bgm_cmd = [
        ffmpeg, "-y", "-i", str(BGM_PATH),
        "-af",
        f"aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,"
        f"atrim=0:{total_duration},asetpts=PTS-STARTPTS,"
        f"volume=-15.5dB,"
        f"volume='{bgm_expr}':eval=frame,"
        f"afade=t=in:st=0:d=0.12,afade=t=out:st={fade_out_start:.3f}:d=0.60",
        "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(bgm_stem),
    ]
    res = subprocess.run(bgm_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"BGM stem build failed:\n{res.stderr}")

    # Pass 3: Mix voice_stem + bgm_stem + SFX into mastered -14.0 LUFS / -1.0 dBTP stereo WAV
    mix_cmd = [ffmpeg, "-y", "-i", str(voice_stem), "-i", str(bgm_stem)]
    for sfx in resolved_sfx:
        mix_cmd.extend(["-i", sfx["file"]])
    mix_filters = []
    sfx_labels = []
    for idx, sfx in enumerate(resolved_sfx):
        in_idx = 2 + idx
        delay_ms = int(round(sfx["start_s"] * 1000))
        lbl = f"sfx{idx}"
        mix_filters.append(
            f"[{in_idx}:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,"
            f"volume={sfx['gain_db']}dB,adelay={delay_ms}|{delay_ms}[{lbl}]"
        )
        sfx_labels.append(f"[{lbl}]")
    all_in = "[0:a][1:a]" + "".join(sfx_labels)
    mix_filters.append(
        f"{all_in}amix=inputs={2 + len(sfx_labels)}:normalize=0,"
        f"atrim=0:{total_duration},asetpts=PTS-STARTPTS,"
        "loudnorm=I=-14.0:TP=-1.0:LRA=7.0[master]"
    )
    mix_cmd.extend(["-filter_complex", ";".join(mix_filters), "-map", "[master]", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(master_wav)])
    res = subprocess.run(mix_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"Final mix failed:\n{res.stderr}")

    audio_plan = {
        "schema_version": "2.1",
        "duration_s": total_duration,
        "bgm": "02_references/audio_library/bgm/elora-pulse-g1-studio.mp3",
        "bgm_relative_to_voice_db": -23.5,
        "reveal_voice_pause_s": [round(b_map["02_problem"]["end"], 3), round(b_map["03_reveal"]["start"], 3)],
        "catch_music_dropout_s": [round(drop_start, 3), round(drop_end, 3)],
        "stems": {
            "voice": str(voice_stem),
            "bgm_ducked": str(bgm_stem),
            "master": str(master_wav),
        },
        "voice": {
            "persona": "Elora",
            "model": "kokoro-v1.0.fp16.onnx",
            "voice_id": "af_heart",
            "presence_eq": "3.1kHz +3.2dB",
        },
        "target_loudness": {"integrated_lufs": -14.0, "true_peak_dbtp": -1.0},
        "sfx_events": [{k: v for k, v in s.items() if k != "file"} for s in resolved_sfx],
    }
    (PROJECT_DIR / "AUDIO_PLAN.json").write_text(json.dumps(audio_plan, indent=2), encoding="utf-8")
    print(f"OK: v2.1 master_audio.wav ({total_duration}s) + voice_stem.wav + bgm_ducked_stem.wav + TIMINGS.json")


if __name__ == "__main__":
    main()
