---
name: viral-content-pipeline
description: >-
  Master orchestrator skill for the Kallaway-inspired viral content automation system. Triggered whenever the user says "run the content system" (or asks to research trending niche topics and generate a full multi-platform content kit). Phase 1 autonomously researches live niche trends using context/brand-bullseye.md and pitches the Top 3 Topics; once the user picks one, Phase 2 generates video-generation-ready hooks, scripts, visual/B-roll/SFX cues, clean voiceover blocks, thumbnail prompts, and metadata for a 5-minute YouTube video, YouTube Shorts, and Instagram Reels.
---

# Viral Content Pipeline (Autonomous End-to-End Content System)

Trigger phrase: **"run the content system"** (also handles `auto` mode or single-topic runs).

Read [video-generation-output-spec.md](./references/video-generation-output-spec.md) before generating Phase 2 deliverables so every script pack is structured cleanly for direct handoff into external video-generation, AI avatar/TTS, or editing pipelines.

## Workflow Architecture

```text
User says: "run the content system"
                  |
[Context]  Load context/brand-bullseye.md (or run content-bullseye-strategist if missing)
                  |
[PHASE 1 — AUTONOMOUS RESEARCH & SELECTION]
  niche-trend-scout + viral-outlier-ideator
       --> Live web research across 4 trend lanes
       --> Anti-Hype filter + 40-40-20 balancing + 20-pt Virality Pre-Filter
       --> Output: TOP 3 TRENDING TOPICS (1 Core, 1 Inner, 1 Outer)
       --> PAUSE: Wait for user to reply 1, 2, or 3
                  |
[PHASE 2 — FULL VIDEO-GENERATION CONTENT KIT (AUTO-RUN ON CHOSEN TOPIC)]
  Stage 3: viral-packaging-architect  --> Title A/B + Thumbnail Spec + AI Image Prompt
  Stage 4: viral-hook-machine         --> 6 Archetypes + 4-Channel 0-7s Lead Hook
  Stage 5: dopamine-script-architect  --> 5-Min YouTube Script (750-850 words) w/ StoryLoops
  Stage 6: retention-script-auditor   --> 100-Pt Audit & Rewrite (MANDATORY GATE: >= 85/100)
  Stage 7: content-repurpose-funnel   --> 3 YouTube Shorts + 3 Instagram Reels + Funnel CTAs
                  |
[Deliverables saved in campaigns/<YYYY-MM-DD>-<slug>/]
  - 00-campaign-summary.md       (Audit score, packaging, shot/asset checklist)
  - 01-youtube-5min.md           (Full 5-min video-gen script + clean voiceover + SEO/chapters)
  - 02-youtube-shorts.md         (3 native 45-60s YT Shorts w/ cold hooks + clean voiceover)
  - 03-instagram-reels.md        (3 native 45-60s IG Reels w/ cover text, voiceover & DM CTAs)
```

---

## Phase 1 Procedure (Triggered by `"run the content system"`)

1. **Load Brand Strategy:**
   - Read `context/brand-bullseye.md` in the workspace.
   - If missing, run `content-bullseye-strategist` first (ask at most 3 questions) to create it.
   - Scan `campaigns/` (if any) to avoid repeating recent topics.

2. **Run Autonomous Live Trend Research (`niche-trend-scout` + `viral-outlier-ideator`):**
   - Execute live web searches across all 4 trend lanes (new tool/feature launches, recent breakout videos, acute community pain points, and monetizable workflows) anchored to the **current month and year**.
   - Filter out hype/fluff and apply the **Illusion of Novelty** (proprietary mechanism framing + concrete 5-minute Key Visual).
   - Rank candidates on the 20-point Virality Pre-Filter (Shock / Specificity / Sample Fit / Key Visual).

3. **Present the Top 3 Topics & Stop:**
   - Display **Option 1 (`Core 40%` — Money/Business)**, **Option 2 (`Inner 40%` — 5-Min Speed/Mastery)**, and **Option 3 (`Outer 20%` — High-Ceiling Trend/Contrarian)**.
   - Include for each: Working Title, Why It's Trending Right Now (with real live signal), 5-Min Live Build / Key Visual, 0–3s Hook Preview, and Virality Score (`XX/20`).
   - Save the radar to `campaigns/latest-topic-radar.md`.
   - **STOP HERE** and ask: *"Reply `1`, `2`, or `3` (or tell me any angle tweak) and I'll generate your full 5-minute YouTube + YouTube Shorts + Instagram Reels production kit."*

---

## Phase 2 Procedure (Triggered Once User Chooses Topic `1`, `2`, or `3`)

Execute Stages 3–7 seamlessly in one pass without stopping for micro-approvals (unless the user requested extra checkpoints), creating `campaigns/<YYYY-MM-DD>-<slug>/`:

1. **Stage 3 — Packaging Lock (`viral-packaging-architect`):**
   - Generate 10 titles -> lock **Winning Title (Variant A)** + **A/B Challenger (Variant B)**.
   - Design **Thumbnail Visual Blueprint** (aligned with `brand-bullseye.md` dark-grid / before-after visual signature) + a ready-to-paste **AI Thumbnail Image Prompt** for image generators.

2. **Stage 4 — Multi-Sensory Hook Pack (`viral-hook-machine`):**
   - Generate 6 Viral Archetype hooks (+ Desire-Based Hook for Core topics).
   - Select the **Lead Pick** and lock full **4-Channel Sync** (`Spoken`, `Visual`, `On-Screen Text`, `Audio/SFX`) + pass all 4 Hook Mistakes checks.

3. **Stage 5 — 5-Minute YouTube Script (`dopamine-script-architect`):**
   - Target **~750–850 spoken words** (tight 5:00 runtime at ~155–165 WPM — zero bloat).
   - Structure with **Dopamine Ladder + 3–4 tight StoryLoops + The Dance (`but/therefore`) + Gary Provost rhythm + Live Key Visual Demo**.
   - Embed timestamped scene blocks: `[TIME]`, `[SCENE / VISUAL]`, `[SCREEN DEMO / B-ROLL]`, `[ON-SCREEN TEXT]`, `[SFX]`, `[SPOKEN]`, `[RE-HOOK]`.

4. **Stage 6 — Viral Quality Gate (`retention-script-auditor`):**
   - Audit the 5-minute draft on the 100-point rubric.
   - **Mandatory Gate:** Surgically rewrite until the final script scores **>= 85/100** (zero throat-clearing, zero goodbye cliff, crisp 3-second open question).

5. **Stage 7 — Multi-Platform Video-Generation Kit (`content-repurpose-funnel`):**
   - **File 1 — `01-youtube-5min.md`:**
     - Locked Title A/B, Thumbnail Spec + AI Image Prompt, Before/After Audit Score (`XX/100 -> YY/100`), Scene-by-Scene Production Table (for video generators/editors), **Clean Voiceover-Only Script** (zero stage directions — ready to paste into TTS/ElevenLabs/teleprompter), Clickable Chapters, SEO Description with Offer Ladder, and 2 Pinned Comment Variants.
   - **File 2 — `02-youtube-shorts.md`:**
     - **3 Native 45–60s YouTube Shorts** (~115–145 spoken words each) extracted as standalone StoryLoops with **brand-new 0–3s cold hooks** (4-channel sync), scene-by-scene visual/text/SFX cues, **Clean Voiceover-Only block** per Short, Short title, description, and pinned comment funnel bridge to the 5-min video.
   - **File 3 — `03-instagram-reels.md`:**
     - **3 Native 45–60s Instagram Reels** tuned for IG save/share/DM velocity: Cover Frame Text (<= 4 words), 0–2s visual scroll-stop, scene-by-scene cues + **Clean Voiceover-Only block**, IG caption structured with 2-line hook + scannable takeaway + **DM Keyword Automation CTA** (e.g., `"Comment 'STACK' and I'll send you the exact 5-min workflow"`), plus 5–8 targeted niche hashtags.
   - **File 4 — `00-campaign-summary.md`:**
     - Quick executive dashboard linking all 3 production files, Asset/Screen-Recording Checklist, and 48-hour post-publish metric log template.

## Final Handoff Summary

Present a clean summary of:
- Locked Title + Thumbnail concept & audit score (`XX/100 -> YY/100`)
- Direct links to `00-campaign-summary.md`, `01-youtube-5min.md`, `02-youtube-shorts.md`, and `03-instagram-reels.md`
- The 3 exact Shorts/Reels hooks + DM keyword trigger so the user can jump straight into video generation.

---

## Phase 3 — Local Free Video & Thumbnail Production (Optional / On Request)

Whenever the user asks to **produce thumbnails, Reel covers, or whiteboard explainer videos** for a campaign (e.g., *"produce the videos"*, *"generate thumbnails and short videos"*):
1. Invoke `whiteboard-video-producer` to compile the Phase 2 markdown scripts into `campaigns/<YYYY-MM-DD>-<slug>/campaign_bundle.json`.
2. Run `python3 studio/produce_campaign.py campaigns/<YYYY-MM-DD>-<slug>/campaign_bundle.json` (100% free & local: Kokoro-82M neural English voiceover + FFmpeg voice mastering + procedural SFX + Playwright HTML5/SVG animated whiteboard explainer + crisp PNG thumbnails/covers).
3. Deliver all rendered PNGs, MP4s, and `.srt` caption files from `campaigns/<YYYY-MM-DD>-<slug>/assets/`.
