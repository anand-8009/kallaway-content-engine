---
name: whiteboard-video-producer
description: >-
  Use this skill to produce 100% free, local, zero-API visual assets from any completed campaign kit: crisp 16:9 YouTube thumbnails, 9:16 Instagram Reel covers, and animated whiteboard explainer MP4 videos with local Kokoro-82M neural English voiceovers, broadcast audio mastering, procedural SFX, progressive marker-drawing diagrams, and synced kinetic captions.
---

# Whiteboard Video & Thumbnail Producer (Stage 8 — 100% Local & Free)

Converts Phase 2 script packs (`01-youtube-5min.md`, `02-youtube-shorts.md`, `03-instagram-reels.md`) into a structured `campaign_bundle.json` storyboard and renders studio-quality **PNG thumbnails/covers** and **1080p animated whiteboard explainer MP4 videos** completely locally with **zero external paid APIs**.

Read [storyboard-schema.md](./references/storyboard-schema.md) for the exact JSON schema of all 8 whiteboard scene layouts, SFX cues, themes (`classic_whiteboard` vs. `dark_blueprint`), and Kokoro-82M English voice options.

## Local Zero-API Stack

- **Voiceover:** Local **Kokoro-82M ONNX** neural English TTS (`am_michael`, `am_fenrir`, `am_adam`, `af_heart`, `bf_emma`) + FFmpeg broadcast voice mastering (EQ + compression + EBU R128 loudnorm). Offline fallback: `espeak-ng`.
- **Whiteboard Visuals:** Local Playwright + Chrome driving `studio/templates/whiteboard_renderer.html` with progressive hand-drawn ink reveal, animated marker nib, 8 storytelling layouts, and word-synced kinetic captions.
- **Thumbnails & Covers:** Local Playwright + Chrome driving `studio/templates/thumbnail_renderer.html` (1280x720 YouTube Thumbnails + 1080x1920 IG Reel Covers).
- **SFX & Muxing:** Local procedural copyright-free SFX (`studio/sfx.py`) + deterministic `image2pipe -> FFmpeg` H.264/AAC MP4 + auto-timed `.srt` subtitles.

## Step-by-Step Procedure

1. **Verify Local Studio Setup:**
   - Ensure `ffmpeg` and Python packages in `studio/requirements.txt` are installed.
   - On first run, `studio/setup_models.py` automatically caches Kokoro-82M ONNX weights locally in `studio/models/` (~310 MB once; fully offline afterward).

2. **Compile Campaign Scripts Into `campaign_bundle.json`:**
   - Read the campaign's `01-youtube-5min.md`, `02-youtube-shorts.md`, and `03-instagram-reels.md`.
   - Map every scene from Track A/Track B into the structured `campaign_bundle.json` inside `campaigns/<slug>/campaign_bundle.json`:
     - Pick the richest visual layout per scene (`split_race`, `math_crash`, `flow_diagram`, `prompt_stack`, `benchmark_bars`, `decision_tree`, `story_sketch`, `cta_card`) so no two consecutive scenes look identical!
     - Assign subtle local SFX transitions (`race`, `error`, `bass`, `whoosh`, `click`, `chime`, `pop`).
     - Select theme (`classic_whiteboard` for warm dry-erase whiteboard storytelling, or `dark_blueprint` for high-contrast dark engineering grid) and Kokoro voice (`am_michael` default).
   - Include thumbnail specs for YouTube Variant A (1280x720), YouTube Variant B (1280x720), and 3 Instagram Reel Covers (1080x1920).

3. **Run Local Asset Production:**
   - **Thumbnails & Covers (< 5 seconds):**
     ```bash
     python3 studio/produce_campaign.py campaigns/<slug>/campaign_bundle.json --only thumbnails
     ```
   - **Vertical Short / Reel MP4s (45–55s each):**
     ```bash
     python3 studio/produce_campaign.py campaigns/<slug>/campaign_bundle.json --only youtube_shorts,instagram_reels --fps 24
     ```
   - **Full 5-Minute YouTube Explainer MP4:**
     ```bash
     python3 studio/produce_campaign.py campaigns/<slug>/campaign_bundle.json --only youtube_5min --fps 24
     ```
   - *(Tip: Add `--fast` for rapid 720p draft previews before final 1080p export!)*

4. **Visual & Audio Quality Check:**
   - Inspect rendered thumbnails visually (confirm text readability at small scale, zero clipping).
   - Verify generated `.mp4` duration, codec (`h264`/`aac`), and `.srt` captions via `ffprobe`.

## Output Contract

All rendered production assets live in `campaigns/<slug>/assets/`:
- `thumb_yt_variant_a.png` & `thumb_yt_variant_b.png` (1280x720)
- `cover_reel_1.png`, `cover_reel_2.png`, `cover_reel_3.png` (1080x1920)
- `youtube_5min.mp4` + `youtube_5min.srt` (1920x1080)
- `yt_short_1..3.mp4` + `.srt` (1080x1920)
- `ig_reel_1..3.mp4` + `.srt` (1080x1920)
