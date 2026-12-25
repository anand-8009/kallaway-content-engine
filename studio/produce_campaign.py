#!/usr/bin/env python3
"""
Single-command Campaign Asset Producer.
Reads a campaign_bundle.json and locally renders thumbnails, IG covers,
5-min YouTube whiteboard explainer MP4, YouTube Shorts MP4s, and IG Reels MP4s.
100% free, 100% local, zero external APIs.
"""
import argparse
import json
from pathlib import Path
import sys

STUDIO_DIR = Path(__file__).resolve().parent
if str(STUDIO_DIR) not in sys.path:
    sys.path.insert(0, str(STUDIO_DIR))

from render_thumbnail import render_thumbnail
from render_video import render_video
from voiceover import DEFAULT_SPEED, DEFAULT_VOICE


def produce_campaign(
    bundle_path: Path,
    targets: set[str],
    fps: int = 24,
    voice: str = DEFAULT_VOICE,
    speed: float = DEFAULT_SPEED,
    fast: bool = False,
) -> dict[str, list[str]]:
    bundle = json.loads(bundle_path.read_text(encoding="utf-8"))
    out_dir = bundle_path.parent / "assets"
    out_dir.mkdir(parents=True, exist_ok=True)
    produced: dict[str, list[str]] = {"thumbnails": [], "videos": []}

    # 1. Thumbnails & IG Covers
    if "all" in targets or "thumbnails" in targets:
        for item in bundle.get("thumbnails", []):
            out_png = out_dir / item["filename"]
            render_thumbnail(item["spec"], out_png)
            produced["thumbnails"].append(str(out_png))

    # 2. Videos (youtube_5min, youtube_shorts, instagram_reels)
    for vid in bundle.get("videos", []):
        cat = vid.get("category", "video")
        vid_id = vid.get("id", cat)
        if not ("all" in targets or cat in targets or vid_id in targets):
            continue
        sb = vid["storyboard"]
        scale = None
        if fast:
            w, h = int(sb.get("width", 1920)), int(sb.get("height", 1080))
            scale = (720, 1280) if h > w else (1280, 720)
        out_mp4 = out_dir / vid["filename"]
        print(f"\n=== Producing [{vid_id}] -> {out_mp4.name} ===")
        render_video(sb, out_mp4, fps=fps, voice=voice, speed=speed, scale_override=scale)
        produced["videos"].append(str(out_mp4))

    return produced


def main() -> None:
    parser = argparse.ArgumentParser(description="Produce all local thumbnails and whiteboard videos for a campaign.")
    parser.add_argument("bundle_json", type=Path, help="Path to campaign_bundle.json")
    parser.add_argument(
        "--only",
        default="all",
        help="Comma-separated targets: all, thumbnails, youtube_5min, youtube_shorts, instagram_reels, or specific video IDs",
    )
    parser.add_argument("--fps", type=int, default=24, help="Video FPS (default: 24)")
    parser.add_argument("--voice", default=DEFAULT_VOICE, help="Kokoro-82M English voice (default: am_michael)")
    parser.add_argument("--speed", type=float, default=DEFAULT_SPEED, help="Voice pacing multiplier (default: 1.06)")
    parser.add_argument("--fast", action="store_true", help="Render at 720p for rapid preview")
    args = parser.parse_args()

    targets = {t.strip() for t in args.only.split(",") if t.strip()}
    produced = produce_campaign(args.bundle_json, targets, fps=args.fps, voice=args.voice, speed=args.speed, fast=args.fast)
    print("\n=== Campaign Production Complete ===")
    print(json.dumps(produced, indent=2))


if __name__ == "__main__":
    main()
