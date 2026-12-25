#!/usr/bin/env python3
"""
Procedural, 100% copyright-free local SFX synthesizer (numpy + wave).
Generates crisp transition and emphasis audio cues without any external audio assets.
"""
from pathlib import Path
import wave
import numpy as np

SAMPLE_RATE = 44100


def _write_wav(path: Path, samples: np.ndarray) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    peak = np.max(np.abs(samples)) if len(samples) else 1.0
    if peak > 0:
        samples = samples / max(peak, 1.0)
    pcm = np.clip(samples * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(pcm.tobytes())
    return path


def _env_exp(n: int, attack: float = 0.01, decay: float = 6.0) -> np.ndarray:
    t = np.linspace(0, 1, n, endpoint=False)
    att = np.minimum(1.0, t / max(attack, 1e-4))
    dec = np.exp(-decay * t)
    return att * dec


def synth_sfx(kind: str, out_path: Path) -> Path:
    """Synthesize a clean, subtle SFX cue by name."""
    kind = (kind or "pop").lower().strip()
    rng = np.random.default_rng(42)

    if kind in ("chime", "ding", "success"):
        dur = 0.45
        t = np.linspace(0, dur, int(SAMPLE_RATE * dur), endpoint=False)
        sig = (
            0.6 * np.sin(2 * np.pi * 880 * t) * np.exp(-8 * t)
            + 0.4 * np.sin(2 * np.pi * 1318.5 * t) * np.exp(-7 * np.maximum(0, t - 0.04)) * (t >= 0.04)
        )
        return _write_wav(out_path, sig * 0.42)

    if kind in ("error", "buzz", "fail"):
        dur = 0.38
        t = np.linspace(0, dur, int(SAMPLE_RATE * dur), endpoint=False)
        sig = (
            0.55 * np.sign(np.sin(2 * np.pi * 155 * t))
            + 0.45 * np.sin(2 * np.pi * 116 * t)
        ) * _env_exp(len(t), attack=0.02, decay=6.5)
        return _write_wav(out_path, sig * 0.30)

    if kind in ("bass", "drop", "thud", "stamp"):
        dur = 0.36
        t = np.linspace(0, dur, int(SAMPLE_RATE * dur), endpoint=False)
        freq = 135 * np.exp(-9 * t) + 42
        phase = 2 * np.pi * np.cumsum(freq) / SAMPLE_RATE
        sig = np.sin(phase) * _env_exp(len(t), attack=0.01, decay=7.5)
        return _write_wav(out_path, sig * 0.55)

    if kind in ("whoosh", "swoosh", "riser"):
        dur = 0.32
        n = int(SAMPLE_RATE * dur)
        noise = rng.standard_normal(n)
        # Moving-average low-pass sweep for smooth air whoosh
        kernel = np.hanning(31)
        kernel /= kernel.sum()
        smooth = np.convolve(noise, kernel, mode="same")
        t = np.linspace(0, 1, n, endpoint=False)
        env = np.sin(np.pi * t) ** 1.6
        return _write_wav(out_path, smooth * env * 0.32)

    if kind in ("click", "lock", "snap"):
        dur = 0.12
        t = np.linspace(0, dur, int(SAMPLE_RATE * dur), endpoint=False)
        freq = 1600 * np.exp(-38 * t) + 280
        phase = 2 * np.pi * np.cumsum(freq) / SAMPLE_RATE
        sig = np.sin(phase) * _env_exp(len(t), attack=0.005, decay=24.0)
        return _write_wav(out_path, sig * 0.45)

    if kind in ("race", "beep"):
        dur = 0.28
        t = np.linspace(0, dur, int(SAMPLE_RATE * dur), endpoint=False)
        sig = np.sin(2 * np.pi * 1046.5 * t) * _env_exp(len(t), attack=0.01, decay=10.0)
        return _write_wav(out_path, sig * 0.38)

    # Default: crisp UI pop
    dur = 0.14
    t = np.linspace(0, dur, int(SAMPLE_RATE * dur), endpoint=False)
    freq = 420 + 520 * np.exp(-26 * t)
    phase = 2 * np.pi * np.cumsum(freq) / SAMPLE_RATE
    sig = np.sin(phase) * _env_exp(len(t), attack=0.01, decay=18.0)
    return _write_wav(out_path, sig * 0.40)


def generate_sfx_pack(out_dir: Path) -> dict[str, Path]:
    names = ["pop", "chime", "error", "bass", "whoosh", "click", "race"]
    return {name: synth_sfx(name, out_dir / f"{name}.wav") for name in names}
