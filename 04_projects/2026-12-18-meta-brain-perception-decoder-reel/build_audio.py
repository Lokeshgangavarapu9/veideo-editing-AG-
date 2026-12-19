"""Build tightly trimmed Elora vo_full.wav (and 12s Gate 2 proof vo_proof_12s.wav) with 0.30s silence beat before twist."""

import json
import struct
import wave
from pathlib import Path

PROJ = Path(__file__).resolve().parent
VO_DIR = PROJ / "assets" / "audio" / "vo"
OUT_WAV = PROJ / "assets" / "audio" / "vo_full.wav"

SEG_IDS = [
    "01_hook",
    "02_reveal",
    "03_scale",
    "04_pipeline",
    "05_example",
    "06_bench",
    "07_catch",
    "08_ending",
]
DIP_SEC = 0.30


def read_wav_mono(path: Path):
    with wave.open(str(path), "rb") as w:
        assert w.getnchannels() == 1 and w.getsampwidth() == 2
        sr = w.getframerate()
        raw = w.readframes(w.getnframes())
        samples = list(struct.unpack(f"<{len(raw)//2}h", raw))
    return sr, samples


def trim_and_fade(samples, sr, pre=0.015, post=0.025, thresh=280):
    nz = [i for i, x in enumerate(samples) if abs(x) > thresh]
    if not nz:
        return samples
    s = max(0, nz[0] - int(pre * sr))
    e = min(len(samples), nz[-1] + int(post * sr))
    out = list(samples[s:e])
    fade_n = min(int(0.008 * sr), len(out) // 4)
    for i in range(fade_n):
        g = i / max(1, fade_n)
        out[i] = int(out[i] * g)
        out[-1 - i] = int(out[-1 - i] * g)
    return out


def find_pauses(samples, sr, min_dur=0.11, thresh=260):
    win = int(0.02 * sr)
    pauses = []
    in_p = False
    p_start = 0
    for i in range(0, len(samples), win):
        chunk = samples[i : i + win]
        pk = max((abs(x) for x in chunk), default=0)
        if pk < thresh:
            if not in_p:
                in_p = True
                p_start = i
        else:
            if in_p:
                dur = (i - p_start) / sr
                if dur >= min_dur:
                    pauses.append((round(p_start / sr, 3), round(i / sr, 3), round((p_start + i) / (2 * sr), 3)))
                in_p = False
    return pauses


def main():
    sr = 24000
    full = []
    cur_t = 0.0
    report = []

    for seg_id in SEG_IDS:
        if seg_id == "07_catch":
            dip_start = round(cur_t, 4)
            full.extend([0] * int(round(DIP_SEC * sr)))
            cur_t += DIP_SEC
            dip_end = round(cur_t, 4)
            report.append({"id": "SILENCE_DIP", "start": dip_start, "end": dip_end, "dur": DIP_SEC})

        s_sr, raw = read_wav_mono(VO_DIR / f"{seg_id}.wav")
        sr = s_sr
        trimmed = trim_and_fade(raw, sr)
        dur = len(trimmed) / sr
        pauses = find_pauses(trimmed, sr)
        abs_pauses = [round(cur_t + p[2], 3) for p in pauses]
        report.append({
            "id": seg_id,
            "start": round(cur_t, 4),
            "end": round(cur_t + dur, 4),
            "dur": round(dur, 4),
            "pause_mids_abs": abs_pauses,
        })
        full.extend(trimmed)
        cur_t += dur

        if seg_id not in ("06_bench", "08_ending"):
            gap = 0.05
            full.extend([0] * int(round(gap * sr)))
            cur_t += gap

    target_dur = round((cur_t + 0.45) * 20) / 20.0
    target_samples = int(round(target_dur * sr))
    if len(full) < target_samples:
        full.extend([0] * (target_samples - len(full)))
    else:
        full = full[:target_samples]

    with wave.open(str(OUT_WAV), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(struct.pack(f"<{len(full)}h", *full))

    (PROJ / "assets" / "audio" / "vo_timing.json").write_text(
        json.dumps({"total_dur": target_dur, "segments": report}, indent=2), encoding="utf-8"
    )
    print(json.dumps({"total_dur": target_dur, "segments": report}, indent=2))


if __name__ == "__main__":
    main()
