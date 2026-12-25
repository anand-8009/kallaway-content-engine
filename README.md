# Kallaway-Inspired Viral Content & Local Whiteboard Production System

A complete, modular **10-skill autonomous content & video production engine** modeled on **@kallawaymarketing** — combining **Part 1 (Trend Research, Hooks & Retention Scripts)** with **Part 2 (100% Free, Zero-API Local Whiteboard Explainer Video & Thumbnail Studio)**.

> Read the full channel virality teardown & framework mapping in [`docs/kallaway-channel-analysis.md`](./docs/kallaway-channel-analysis.md).

---

## Two-Part End-to-End Workflow

### Part 1 — Autonomous Content Strategy & Scripting (`"run the content system"`)
1. **You say:** `"run the content system"`
2. **Phase 1 (Auto-Research):** `niche-trend-scout` scans live trends across 4 signal lanes and returns your **Top 3 Topics** (`1 Core`, `1 Inner`, `1 Outer`).
3. **You reply:** `1`, `2`, or `3`
4. **Phase 2 (Multi-Platform Scripts):** `viral-content-pipeline` locks packaging, builds 6 hook archetypes, drafts & audits (`>= 85/100` gate), and saves ready-to-produce packs into `campaigns/<YYYY-MM-DD>-<slug>/`:
   - `00-campaign-summary.md` · `01-youtube-5min.md` · `02-youtube-shorts.md` · `03-instagram-reels.md`

### Part 2 — 100% Free Local Whiteboard Video & Thumbnail Studio (`studio/`)
Zero external paid APIs. Zero subscriptions. Fully offline after one-time model setup:
- **Voiceover (`studio/voiceover.py`):** Local **Kokoro-82M ONNX** neural English TTS (`am_michael`, `am_fenrir`, `af_heart`, `bf_emma`) + FFmpeg studio broadcast voice mastering (warmth EQ + compressor + EBU R128 loudnorm). Automatic `espeak-ng` fallback.
- **Whiteboard Visual Engine (`studio/templates/whiteboard_renderer.html`):** Headless Chrome/Playwright rendering progressive hand-drawn SVG whiteboard diagrams, animated marker nib, 8 visual storytelling layouts, word-synced kinetic captions, and dual themes (`classic_whiteboard` & `dark_blueprint`) in both **16:9 (1920x1080)** and **9:16 (1080x1920)**.
- **Procedural SFX (`studio/sfx.py`):** Copyright-free local transition SFX (`race`, `chime`, `error`, `bass`, `whoosh`, `click`, `pop`) synthesized via NumPy/WAV.
- **High-CTR Thumbnails & Reel Covers (`studio/render_thumbnail.py`):** Crisp 1280x720 YouTube thumbnails + 1080x1920 IG Reel covers with zero garbled AI text.

#### Local Studio Quick Start
```bash
# 1. Install system & Python dependencies once
sudo apt-get install -y ffmpeg espeak-ng
pip install -r studio/requirements.txt

# 2. Download local Kokoro-82M ONNX weights once (~310 MB, Apache 2.0)
python3 studio/setup_models.py

# 3. Produce thumbnails, Shorts, Reels, or the full 5-min YouTube MP4
python3 studio/produce_campaign.py campaigns/<slug>/campaign_bundle.json --only thumbnails
python3 studio/produce_campaign.py campaigns/<slug>/campaign_bundle.json --only youtube_shorts --fps 24
python3 studio/produce_campaign.py campaigns/<slug>/campaign_bundle.json --only youtube_5min --fps 24
```

---

## Skill Roster (10 Skills)

| Stage | Skill Name | Role in Workflow | Primary Output |
| :---: | :--- | :--- | :--- |
| **0 (Orchestrator)** | [`viral-content-pipeline`](./.agents/skills/viral-content-pipeline/SKILL.md) | Runs `"run the content system"` end-to-end (Research -> Scripts -> Local Video Production) | `campaigns/<date>-<slug>/*` |
| **1** | [`content-bullseye-strategist`](./.agents/skills/content-bullseye-strategist/SKILL.md) | Defines Awareness vs. Conversion game, Bullseye ICP, 40-40-20 matrix, Trust Ladder & Offer Ladder | `context/brand-bullseye.md` |
| **1.5** | [`niche-trend-scout`](./.agents/skills/niche-trend-scout/SKILL.md) | Autonomously researches live niche trends across 4 signal lanes and pitches Top 3 Topics | `campaigns/latest-topic-radar.md` |
| **2** | [`viral-outlier-ideator`](./.agents/skills/viral-outlier-ideator/SKILL.md) | Extracts outlier mechanics, applies Illusion of Novelty reframing, scores 20-pt Virality Pre-Filter | `concept-briefs.md` |
| **3** | [`viral-packaging-architect`](./.agents/skills/viral-packaging-architect/SKILL.md) | Locks high-CTR titles + visual thumbnail blueprints BEFORE scripting | `packaging-spec.md` |
| **4** | [`viral-hook-machine`](./.agents/skills/viral-hook-machine/SKILL.md) | Builds 6 Hook Archetypes + Desire Hook using 3-Step Formula & 4-Channel Sync | `hook-pack.md` |
| **5** | [`dopamine-script-architect`](./.agents/skills/dopamine-script-architect/SKILL.md) | Writes spoken scripts with Dopamine Ladder, StoryLoops, The Dance (`but/therefore`), Provost Rhythm | `script-draft.md` |
| **6** | [`retention-script-auditor`](./.agents/skills/retention-script-auditor/SKILL.md) | Scores scripts on a 100-point rubric (`>= 85` gate) and delivers tightened rewrites | `script-audit-and-rewrite.md` |
| **7** | [`content-repurpose-funnel`](./.agents/skills/content-repurpose-funnel/SKILL.md) | Produces YouTube Offer-Ladder description, timestamps, pinned comments, Shorts/Reels & captions | `distribution-kit.md` |
| **8 (Part 2 Studio)** | [`whiteboard-video-producer`](./.agents/skills/whiteboard-video-producer/SKILL.md) | Compiles scripts into `campaign_bundle.json` and renders local PNG thumbnails + whiteboard MP4s | `campaigns/<slug>/assets/*` |

## Directory Layout

```text
kallaway-content-engine/
├── README.md
├── docs/
│   └── kallaway-channel-analysis.md
├── context/
│   └── brand-bullseye.template.md
├── studio/
│   ├── requirements.txt
│   ├── setup_models.py
│   ├── voiceover.py
│   ├── sfx.py
│   ├── render_thumbnail.py
│   ├── render_video.py
│   ├── produce_campaign.py
│   └── templates/
│       ├── whiteboard_renderer.html
│       └── thumbnail_renderer.html
└── .agents/
    └── skills/
        ├── viral-content-pipeline/
        ├── content-bullseye-strategist/
        ├── niche-trend-scout/
        ├── viral-outlier-ideator/
        ├── viral-packaging-architect/
        ├── viral-hook-machine/
        ├── dopamine-script-architect/
        ├── retention-script-auditor/
        ├── content-repurpose-funnel/
        └── whiteboard-video-producer/
```
