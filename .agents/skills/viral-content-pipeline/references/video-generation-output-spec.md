# Video-Generation-Ready Output Specification

Every Phase 2 production file (`01-youtube-5min.md`, `02-youtube-shorts.md`, `03-instagram-reels.md`) MUST be formatted so the user can copy-paste directly into external video generation tools (HeyGen, Runway, Veo, Sora, CapCut, ElevenLabs, Premiere, or custom AI video pipelines) without manual cleanup.

---

## 1. Mandatory Dual-Track Script Format

For **every** video (the 5-minute YouTube video AND each individual Short/Reel), always provide BOTH tracks:

### Track A — Scene-by-Scene Video Generation Table
Each scene covers **5–15 seconds** (short-form: **3–6 seconds**):

| Scene | Time | Spoken Line | Visual / Video-Gen Prompt or Screen Action | On-Screen Text | SFX / Pacing Cue |
| :---: | :---: | :--- | :--- | :--- | :--- |
| 01 | 0:00–0:05 | *"Exact punchy spoken line..."* | Exact visual shot, screen recording zoom, or AI B-roll prompt | `3–5 WORD OVERLAY` | `Whoosh + bass drop` |

### Track B — Clean Voiceover-Only Script (TTS / Teleprompter Ready)
Provide a plain-text fenced block containing **ONLY spoken words** (no `[VISUAL]`, no timestamps, no bold markdown, no brackets) with natural punctuation and line breaks for pacing so it can be pasted straight into a voice generator or teleprompter.

---

## 2. Format Runtime & Word-Count Targets

| Deliverable | Target Runtime | Spoken Word Budget (~155 WPM) | StoryLoop Count | Visual Cut Frequency |
| :--- | :---: | :---: | :---: | :---: |
| **YouTube 5-Min Pillar** | `4:45 – 5:30` | `740 – 850 words` | 3–4 nested loops | Every 6–12 seconds |
| **YouTube Short (x3)** | `45 – 58 sec` | `115 – 145 words` | 1–2 tight loops | Every 2.5–4 seconds |
| **Instagram Reel (x3)** | `45 – 58 sec` | `115 – 145 words` | 1–2 tight loops | Every 2–3.5 seconds |

---

## 3. Platform-Specific Packaging Requirements

### YouTube 5-Minute (`01-youtube-5min.md`)
- Winning Title (`Variant A`, <= 60 chars) + A/B Test Title (`Variant B`)
- Thumbnail Blueprint (Canvas, Focal Subject, Before/After Metric or Diagram, <= 4-word Overlay) + **Ready-to-Use AI Image Generation Prompt** (16:9)
- Top 6 Hook Variations + Locked 4-Channel 0–7s Opening
- Before -> After Retention Audit Score (`>= 85/100`)
- Clickable Timestamps (`0:00 Intro` through `~4:55`)
- Above-the-Fold Offer Ladder Description + 2 Pinned Comment Variants

### YouTube Shorts (`02-youtube-shorts.md`)
- 3 distinct vertical videos (e.g., *Short 1: The Live Speed Proof*, *Short 2: The Contrarian Mistake*, *Short 3: The Copy-Paste Prompt/Step*)
- Each Short gets: SEO Title (<= 50 chars + `#shorts`), Brand-New Cold 0–3s Hook, Scene Table (9:16 visual prompts), Clean Voiceover Block, and Pinned Comment bridging viewers to the full 5-min YouTube video.

### Instagram Reels (`03-instagram-reels.md`)
- 3 IG-native vertical videos optimized for **Saves, Shares, and DM Comments**
- Each Reel gets: 9:16 Cover Frame Text (<= 4 words), 0–2s Visual Scroll-Stop, Scene Table (9:16 visual prompts), Clean Voiceover Block, Caption with 2-line hook + bullet takeaways + **DM Keyword Automation CTA** (`"Comment '[KEYWORD]' and I'll DM you the exact 5-minute workflow + prompts"`), and 5–8 targeted hashtags.
