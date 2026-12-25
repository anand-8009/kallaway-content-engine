#!/usr/bin/env python3
"""
100% Free Local English Neural Voiceover Engine.
- Primary: Kokoro-82M ONNX (studio-quality local English neural TTS, Apache 2.0)
- Fallback: espeak-ng (always available offline)
- Post-processing: FFmpeg broadcast mastering (highpass, warmth EQ, compressor, EBU R128 loudnorm)
"""
from pathlib import Path
import shutil
import subprocess
import wave
import numpy as np

from setup_models import ensure_models

# Popular natural English Kokoro-82M voices:
# American Male:   am_michael (crisp authoritative creator), am_fenrir (deep bold), am_adam (warm neutral)
# American Female: af_heart (expressive natural), af_bella (clear energetic)
# British Male:    bm_george, bm_daniel
# British Female:  bf_emma
DEFAULT_VOICE = "am_michael"
DEFAULT_SPEED = 1.06  # Slightly crisp pacing for high-retention YouTube/Shorts


class LocalVoiceEngine:
    def __init__(self, voice: str = DEFAULT_VOICE, speed: float = DEFAULT_SPEED, lang: str = "en-us"):
        self.voice = voice
        self.speed = speed
        self.lang = lang
        self._kokoro = None
        self.backend = "espeak-ng"
        self._init_backend()

    def _init_backend(self) -> None:
        try:
            from kokoro_onnx import Kokoro
            model_path, voices_path = ensure_models()
            self._kokoro = Kokoro(str(model_path), str(voices_path))
            self.backend = "kokoro-onnx"
            print(f"[tts] Using local neural Kokoro-82M ONNX (voice={self.voice}, speed={self.speed})")
        except Exception as exc:
            print(f"[tts] Kokoro-82M unavailable ({exc}); falling back to local espeak-ng")
            self.backend = "espeak-ng"

    def synthesize_line(self, text: str, out_wav: Path, pad_after_sec: float = 0.22) -> float:
        """Synthesize a single scene's narration to WAV and return exact duration in seconds."""
        out_wav.parent.mkdir(parents=True, exist_ok=True)
        clean_text = " ".join(text.strip().split())

        if self.backend == "kokoro-onnx" and self._kokoro is not None:
            import soundfile as sf
            samples, sr = self._kokoro.create(
                clean_text,
                voice=self.voice,
                speed=self.speed,
                lang=self.lang,
            )
            # Trim excess leading/trailing silence tightly, then add crisp natural beat pause
            samples = np.asarray(samples, dtype=np.float32)
            abs_s = np.abs(samples)
            thresh = 0.008
            nz = np.where(abs_s > thresh)[0]
            if len(nz) > 0:
                start = max(0, int(nz[0]) - int(0.03 * sr))
                end = min(len(samples), int(nz[-1]) + int(0.06 * sr))
                samples = samples[start:end]
            pad = np.zeros(int(pad_after_sec * sr), dtype=np.float32)
            samples = np.concatenate([samples, pad])
            sf.write(str(out_wav), samples, sr)
            return float(len(samples)) / float(sr)

        # Fallback: local espeak-ng
        raw_wav = out_wav.with_suffix(".raw.wav")
        subprocess.run(
            ["espeak-ng", "-v", "en-us", "-s", "165", "-w", str(raw_wav), clean_text],
            check=True,
        )
        subprocess.run(
            [
                "ffmpeg", "-y", "-loglevel", "error",
                "-i", str(raw_wav),
                "-af", f"apad=pad_dur={pad_after_sec}",
                "-ar", "24000", "-ac", "1",
                str(out_wav),
            ],
            check=True,
        )
        raw_wav.unlink(missing_ok=True)
        return get_wav_duration(out_wav)


def get_wav_duration(path: Path) -> float:
    with wave.open(str(path), "rb") as wf:
        return wf.getnframes() / float(wf.getframerate())


def master_and_mix_audio(
    scene_wavs: list[Path],
    sfx_events: list[tuple[float, Path]],
    out_audio_wav: Path,
) -> float:
    """
    Concatenate scene narration WAVs, apply studio broadcast voice mastering
    (warmth EQ + gentle compression + EBU R128 loudness normalization),
    and mix subtle local SFX cues at exact scene boundaries.
    """
    out_audio_wav.parent.mkdir(parents=True, exist_ok=True)
    concat_list = out_audio_wav.parent / "voice_concat.txt"
    with concat_list.open("w", encoding="utf-8") as f:
        for w in scene_wavs:
            f.write(f"file '{w.resolve()}'\n")

    raw_voice = out_audio_wav.parent / "voice_concat_raw.wav"
    master_voice = out_audio_wav.parent / "voice_mastered.wav"

    subprocess.run(
        [
            "ffmpeg", "-y", "-loglevel", "error",
            "-f", "concat", "-safe", "0", "-i", str(concat_list),
            "-ar", "44100", "-ac", "1",
            str(raw_voice),
        ],
        check=True,
    )

    # Studio podcast / YouTube broadcast mastering chain
    voice_fx = (
        "highpass=f=80,"
        "equalizer=f=180:width_type=q:width=1.2:g=2.0,"
        "equalizer=f=3200:width_type=q:width=1.5:g=1.8,"
        "acompressor=threshold=-18dB:ratio=2.5:attack=10:release=120:makeup=2,"
        "loudnorm=I=-15:TP=-1.5:LRA=9"
    )
    subprocess.run(
        [
            "ffmpeg", "-y", "-loglevel", "error",
            "-i", str(raw_voice),
            "-af", voice_fx,
            "-ar", "44100", "-ac", "2",
            str(master_voice),
        ],
        check=True,
    )

    if not sfx_events:
        shutil.copy2(master_voice, out_audio_wav)
        return get_wav_duration(out_audio_wav)

    # Mix subtle SFX events at exact timestamps onto mastered voice
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", str(master_voice)]
    filter_parts = ["[0:a]volume=1.0[v0]"]
    mix_inputs = ["[v0]"]

    for idx, (t_sec, sfx_path) in enumerate(sfx_events, start=1):
        cmd.extend(["-i", str(sfx_path)])
        delay_ms = max(0, int(round(t_sec * 1000)))
        filter_parts.append(
            f"[{idx}:a]aresample=44100,aformat=channel_layouts=stereo,"
            f"volume=0.28,adelay={delay_ms}|{delay_ms}[s{idx}]"
        )
        mix_inputs.append(f"[s{idx}]")

    filter_parts.append(
        f"{''.join(mix_inputs)}amix=inputs={len(mix_inputs)}:duration=first:dropout_transition=0:normalize=0,"
        f"alimiter=limit=0.95[aout]"
    )
    cmd.extend(["-filter_complex", ";".join(filter_parts), "-map", "[aout]", "-ar", "44100", "-ac", "2", str(out_audio_wav)])
    subprocess.run(cmd, check=True)

    return get_wav_duration(out_audio_wav)
