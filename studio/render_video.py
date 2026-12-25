#!/usr/bin/env python3
"""
100% Local Free Animated Whiteboard Explainer Video Renderer.
- Voiceover: Local Kokoro-82M ONNX neural English TTS + FFmpeg broadcast voice mastering
- SFX: Local procedural copyright-free transition SFX (numpy + wave)
- Visuals: Deterministic frame-exact Playwright HTML5/SVG whiteboard drawing renderer
- Muxing: Direct image2pipe -> FFmpeg H.264/AAC MP4 + auto-generated SRT captions
"""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import time
from playwright.sync_api import sync_playwright

STUDIO_DIR = Path(__file__).resolve().parent
if str(STUDIO_DIR) not in sys.path:
    sys.path.insert(0, str(STUDIO_DIR))

from sfx import generate_sfx_pack
from voiceover import DEFAULT_SPEED, DEFAULT_VOICE, LocalVoiceEngine, master_and_mix_audio

TEMPLATE_PATH = STUDIO_DIR / "templates" / "whiteboard_renderer.html"


def _fmt_srt_time(sec: float) -> str:
    ms = int(round(max(0.0, sec) * 1000))
    h, rem = divmod(ms, 3600_000)
    m, rem = divmod(rem, 60_000)
    s, ms = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def write_srt(scenes: list[dict], out_srt: Path) -> Path:
    lines = []
    for idx, sc in enumerate(scenes, start=1):
        lines.append(str(idx))
        lines.append(f"{_fmt_srt_time(sc['start'])} --> {_fmt_srt_time(sc['end'])}")
        lines.append(sc["spoken"].strip())
        lines.append("")
    out_srt.write_text("\n".join(lines), encoding="utf-8")
    return out_srt


def _launch_browser(p):
    chrome = Path("/usr/bin/google-chrome")
    args = ["--no-sandbox", "--disable-gpu-sandbox", "--disable-dev-shm-usage"]
    if chrome.exists():
        return p.chromium.launch(executable_path=str(chrome), headless=True, args=args)
    return p.chromium.launch(headless=True, args=args)


def render_video(
    storyboard: dict,
    out_mp4: Path,
    fps: int = 24,
    voice: str = DEFAULT_VOICE,
    speed: float = DEFAULT_SPEED,
    scale_override: tuple[int, int] | None = None,
    keep_temp: bool = False,
) -> Path:
    t0 = time.time()
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    work_dir = out_mp4.parent / f".build_{out_mp4.stem}"
    if work_dir.exists():
        shutil.rmtree(work_dir)
    work_dir.mkdir(parents=True, exist_ok=True)

    width = int(scale_override[0] if scale_override else storyboard.get("width", 1920))
    height = int(scale_override[1] if scale_override else storyboard.get("height", 1080))
    theme = storyboard.get("theme", "classic_whiteboard")
    brand_tag = storyboard.get("brandTag", "5-MIN AI BUILD")
    show_captions = storyboard.get("showCaptions", True)
    show_pen = storyboard.get("showPen", True)

    # 1. Synthesize local English neural voiceover per scene (locks exact audio-visual sync!)
    tts = LocalVoiceEngine(voice=storyboard.get("voice", voice), speed=float(storyboard.get("speed", speed)))
    sfx_map = generate_sfx_pack(work_dir / "sfx")

    timed_scenes: list[dict] = []
    scene_wavs: list[Path] = []
    sfx_events: list[tuple[float, Path]] = []
    cursor = 0.0

    for i, raw_scene in enumerate(storyboard["scenes"]):
        sc = dict(raw_scene)
        wav_path = work_dir / "voice" / f"scene_{i:02d}.wav"
        pad = float(sc.get("padAfter", 0.22 if i < len(storyboard["scenes"]) - 1 else 0.45))
        dur = tts.synthesize_line(sc["spoken"], wav_path, pad_after_sec=pad)
        sc["start"] = cursor
        sc["end"] = cursor + dur
        timed_scenes.append(sc)
        scene_wavs.append(wav_path)

        sfx_kind = sc.get("sfx")
        if sfx_kind:
            sfx_path = sfx_map.get(sfx_kind.lower(), sfx_map["pop"])
            sfx_events.append((cursor, sfx_path))

        cursor += dur
        print(f"  [scene {i+1:02d}/{len(storyboard['scenes']):02d}] {sc.get('layout','story_sketch'):15s} -> {dur:.2f}s ({sc['start']:.2f}s..{sc['end']:.2f}s)")

    total_duration = cursor
    master_wav = work_dir / "master_audio.wav"
    master_and_mix_audio(scene_wavs, sfx_events, master_wav)

    # Save auto-timed SRT subtitles right beside the MP4
    srt_path = out_mp4.with_suffix(".srt")
    write_srt(timed_scenes, srt_path)

    project_payload = {
        "width": width,
        "height": height,
        "theme": theme,
        "brandTag": brand_tag,
        "showCaptions": show_captions,
        "showPen": show_pen,
        "totalDuration": total_duration,
        "scenes": timed_scenes,
    }

    total_frames = max(1, int(round(total_duration * fps)))
    print(f"[render] Rendering {total_frames} frames @ {fps}fps ({width}x{height}, {total_duration:.2f}s, theme={theme})...")

    # 2. Stream exact deterministic frames from headless Chrome directly into FFmpeg stdin
    ffmpeg_cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "image2pipe", "-vcodec", "mjpeg", "-framerate", str(fps), "-i", "-",
        "-i", str(master_wav),
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
        "-movflags", "+faststart",
        "-shortest",
        str(out_mp4),
    ]
    ff = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE)

    try:
        with sync_playwright() as p:
            browser = _launch_browser(p)
            page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=1)
            page.goto(TEMPLATE_PATH.as_uri(), wait_until="load")
            page.evaluate("(proj) => window.initProject(proj)", project_payload)

            for f_idx in range(total_frames):
                t_sec = f_idx / float(fps)
                page.evaluate("(t) => window.renderAt(t)", t_sec)
                jpg_bytes = page.screenshot(type="jpeg", quality=92)
                ff.stdin.write(jpg_bytes)
                if (f_idx + 1) % (fps * 5) == 0 or f_idx == total_frames - 1:
                    pct = (f_idx + 1) * 100.0 / total_frames
                    print(f"  [frames] {f_idx + 1}/{total_frames} ({pct:5.1f}%)")

            browser.close()
    finally:
        if ff.stdin:
            ff.stdin.close()
        ret = ff.wait()
        if ret != 0:
            raise RuntimeError(f"FFmpeg encoding failed with exit code {ret}")

    if not keep_temp:
        shutil.rmtree(work_dir, ignore_errors=True)

    elapsed = time.time() - t0
    size_mb = out_mp4.stat().st_size / 1e6
    print(f"[done] Video rendered -> {out_mp4} ({size_mb:.2f} MB, {total_duration:.1f}s video in {elapsed:.1f}s)")
    print(f"[done] Subtitles saved -> {srt_path}")
    return out_mp4


def main() -> None:
    parser = argparse.ArgumentParser(description="Render a local animated whiteboard explainer MP4 from storyboard JSON.")
    parser.add_argument("storyboard_json", type=Path, help="Path to storyboard JSON")
    parser.add_argument("-o", "--output", type=Path, required=True, help="Output MP4 path")
    parser.add_argument("--fps", type=int, default=24, help="Frames per second (default: 24)")
    parser.add_argument("--voice", default=DEFAULT_VOICE, help="Kokoro-82M voice ID (default: am_michael)")
    parser.add_argument("--speed", type=float, default=DEFAULT_SPEED, help="Voice speed multiplier (default: 1.06)")
    parser.add_argument("--fast", action="store_true", help="Fast 720p preview mode")
    parser.add_argument("--keep-temp", action="store_true", help="Keep intermediate WAV files")
    args = parser.parse_args()

    sb = json.loads(args.storyboard_json.read_text(encoding="utf-8"))
    scale = None
    if args.fast:
        w, h = int(sb.get("width", 1920)), int(sb.get("height", 1080))
        scale = (720, 1280) if h > w else (1280, 720)

    render_video(
        sb,
        args.output,
        fps=args.fps,
        voice=args.voice,
        speed=args.speed,
        scale_override=scale,
        keep_temp=args.keep_temp,
    )


if __name__ == "__main__":
    main()
