"""
Synthesize 3 original, 100% royalty-free modern dark electronic / low-end bass pulse
BGM beds for EquityPoint v2.1 Grammar Rotation (G1, G2, G3).
"""
import subprocess
import tempfile
from pathlib import Path
import numpy as np


def write_wav_pcm16(path: Path, stereo: np.ndarray, sr: int = 48000):
    clipped = np.clip(stereo, -0.98, 0.98)
    pcm = (clipped * 32767.0).astype(np.int16)
    import wave
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())


def synth_bed(bpm: float, root_hz: float, chord_ratios, arp_ratios, duration_s: float = 62.0, sr: int = 48000, seed: int = 42):
    rng = np.random.default_rng(seed)
    n = int(duration_s * sr)
    t = np.arange(n, dtype=np.float64) / sr
    beat_s = 60.0 / bpm
    bar_s = beat_s * 4.0

    # 1. Warm sub-bass pulse (kick + sub sidechain feel)
    beat_phase = (t % beat_s) / beat_s
    bar_idx = (t // bar_s).astype(np.int64)
    prog = np.array([1.0, 1.0, 0.8909, 0.9439])  # i - i - bVII - bVI-ish dark progression
    f_bass = root_hz * prog[bar_idx % len(prog)]
    phase_bass = 2.0 * np.pi * np.cumsum(f_bass) / sr
    sub_env = np.exp(-beat_phase * 3.8) * (1.0 - np.exp(-beat_phase * 45.0))
    sub = (0.48 * np.sin(phase_bass) + 0.14 * np.sin(2.0 * phase_bass)) * (0.35 + 0.65 * sub_env)

    # 2. Punchy soft kick on beats 1 and 3 (or 4-on-floor pulse)
    kick_phase = (t % (beat_s * 2.0)) / (beat_s * 2.0)
    kick_env = np.exp(-kick_phase * 28.0)
    kick_freq = 42.0 + 95.0 * np.exp(-kick_phase * 42.0)
    kick = 0.42 * np.sin(2.0 * np.pi * np.cumsum(kick_freq) / sr) * kick_env

    # 3. Crisp muted hi-hat tick on 8th notes (keeps low-mid clear for voice)
    eighth_s = beat_s / 2.0
    hat_phase = (t % eighth_s) / eighth_s
    hat_env = np.exp(-hat_phase * 55.0)
    noise = rng.normal(0.0, 1.0, n)
    # Simple high-pass via 2nd difference for crisp airy tick
    hp_noise = np.diff(np.diff(noise, prepend=0.0), prepend=0.0)
    hat = 0.045 * hp_noise * hat_env

    # 4. Subtle dark atmospheric pad (low-passed warmth, sits away from 2.5-4kHz vocal pocket)
    pad_l = np.zeros(n, dtype=np.float64)
    pad_r = np.zeros(n, dtype=np.float64)
    for idx, r in enumerate(chord_ratios):
        f_pad = f_bass * 2.0 * r
        ph_l = 2.0 * np.pi * np.cumsum(f_pad * (1.0 + 0.0015 * (idx - 1))) / sr
        ph_r = 2.0 * np.pi * np.cumsum(f_pad * (1.0 - 0.0015 * (idx - 1))) / sr
        pad_l += np.sin(ph_l)
        pad_r += np.sin(ph_r)
    pad_swell = 0.65 + 0.35 * np.sin(2.0 * np.pi * t / (bar_s * 2.0))
    pad_l = (pad_l / len(chord_ratios)) * 0.14 * pad_swell
    pad_r = (pad_r / len(chord_ratios)) * 0.14 * pad_swell

    # 5. Subtle rhythmic pluck/arp pulse (16th grid, very soft)
    step_s = beat_s / 4.0
    step_idx = (t // step_s).astype(np.int64)
    step_phase = (t % step_s) / step_s
    f_arp = f_bass * 4.0 * np.array(arp_ratios)[step_idx % len(arp_ratios)]
    arp_env = np.exp(-step_phase * 14.0) * ((step_idx % 2 == 0).astype(np.float64) * 0.7 + 0.3)
    arp = 0.06 * np.sin(2.0 * np.pi * np.cumsum(f_arp) / sr) * arp_env

    left = sub + kick + hat * 0.9 + pad_l + arp * 0.85
    right = sub + kick + hat * 1.05 + pad_r + arp * 1.15

    # Smooth 0.15s fade-in and 1.2s fade-out
    fi = int(0.15 * sr)
    fo = int(1.2 * sr)
    left[:fi] *= np.linspace(0.0, 1.0, fi)
    right[:fi] *= np.linspace(0.0, 1.0, fi)
    left[-fo:] *= np.linspace(1.0, 0.0, fo)
    right[-fo:] *= np.linspace(1.0, 0.0, fo)

    stereo = np.stack([left, right], axis=1)
    peak = np.max(np.abs(stereo)) + 1e-9
    return stereo * (0.86 / peak)


def main():
    out_dir = Path(r"C:\Users\LOKESH\17-12-1016\equitypoint-reels\02_references\audio_library\bgm")
    out_dir.mkdir(parents=True, exist_ok=True)
    specs = [
        ("elora-pulse-g1-studio.mp3", 114.0, 55.0, [1.0, 1.189, 1.498], [1.0, 1.498, 1.189, 2.0], 101),
        ("elora-pulse-g2-tech.mp3", 118.0, 46.25, [1.0, 1.189, 1.498, 1.782], [1.0, 1.189, 1.498, 1.782], 202),
        ("elora-pulse-g3-terminal.mp3", 110.0, 49.0, [1.0, 1.498, 1.888], [1.0, 1.498, 1.0, 1.189], 303),
    ]
    with tempfile.TemporaryDirectory() as tmp:
        for name, bpm, root, chord, arp, seed in specs:
            wav_p = Path(tmp) / (name + ".wav")
            mp3_p = out_dir / name
            audio = synth_bed(bpm, root, chord, arp, 62.0, 48000, seed)
            write_wav_pcm16(wav_p, audio, 48000)
            # Gentle low-pass + voice-pocket notch (2.8kHz -3dB) + encode 192k MP3
            subprocess.run([
                "ffmpeg", "-y", "-v", "error", "-i", str(wav_p),
                "-af", "lowpass=f=6500,equalizer=f=2800:t=q:w=1.2:g=-3.0,loudnorm=I=-16:TP=-1.5:LRA=7",
                "-c:a", "libmp3lame", "-b:a", "192k", str(mp3_p)
            ], check=True)
            print(f"GENERATED {mp3_p.name} ({mp3_p.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
