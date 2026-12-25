# Kallaway-Inspired Viral Content Automation Skill System

A modular, reusable **9-skill autonomous content system** modeled on the viral engineering, retention psychology, and conversion architecture of **@kallawaymarketing**.

> Read the full channel virality teardown & framework mapping in [`docs/kallaway-channel-analysis.md`](./docs/kallaway-channel-analysis.md).

## One-Command Workflow (`"run the content system"`)

Once your `context/brand-bullseye.md` is set up, you never need to hunt for topics manually:

1. **You say:** `"run the content system"`
2. **Phase 1 (Auto-Research):** `niche-trend-scout` scans live trends, launches, pain points, and breakout outliers in your niche, filters out hype, and returns your **Top 3 Topics** (`1 Core`, `1 Inner`, `1 Outer`).
3. **You reply:** `1`, `2`, or `3`
4. **Phase 2 (Full Video-Generation Kit):** `viral-content-pipeline` runs Packaging -> Hooks -> Scripting -> `>= 85/100` Retention Audit -> Repurposing and outputs ready-to-generate files inside `campaigns/<YYYY-MM-DD>-<slug>/`:
   - `00-campaign-summary.md` — Executive summary, audit score, asset checklist
   - `01-youtube-5min.md` — 5-minute YouTube video script (scene-by-scene visual/text/SFX table + clean TTS/teleprompter voiceover block + Title A/B + Thumbnail AI prompt + SEO/chapters/pinned comment)
   - `02-youtube-shorts.md` — 3 native 45–60s YouTube Shorts (cold hooks, 9:16 visual tables, clean voiceover blocks, funnel comments)
   - `03-instagram-reels.md` — 3 native 45–60s Instagram Reels (cover text, 9:16 visual tables, clean voiceover blocks, DM keyword CTAs & hashtags)

## Skill Roster (9 Skills)

| Stage | Skill Name | Role in Workflow | Primary Output |
| :---: | :--- | :--- | :--- |
| **0 (Orchestrator)** | [`viral-content-pipeline`](./.agents/skills/viral-content-pipeline/SKILL.md) | Runs `"run the content system"` end-to-end (Top 3 research -> pick 1 -> full YT 5-min + YT Shorts + IG Reels kit) | `campaigns/<date>-<slug>/*` |
| **1** | [`content-bullseye-strategist`](./.agents/skills/content-bullseye-strategist/SKILL.md) | Defines Awareness vs. Conversion game, Bullseye ICP, 40-40-20 matrix, Trust Ladder & Offer Ladder | `context/brand-bullseye.md` |
| **1.5** | [`niche-trend-scout`](./.agents/skills/niche-trend-scout/SKILL.md) | Autonomously researches live niche trends across 4 signal lanes, filters hype, and pitches Top 3 Topics | `campaigns/latest-topic-radar.md` |
| **2** | [`viral-outlier-ideator`](./.agents/skills/viral-outlier-ideator/SKILL.md) | Extracts outlier mechanics, applies Illusion of Novelty reframing, scores Shock/Specificity/Sample Fit/Key Visual | `concept-briefs.md` |
| **3** | [`viral-packaging-architect`](./.agents/skills/viral-packaging-architect/SKILL.md) | Locks high-CTR titles + visual thumbnail blueprints BEFORE scripting | `packaging-spec.md` |
| **4** | [`viral-hook-machine`](./.agents/skills/viral-hook-machine/SKILL.md) | Builds 6 Hook Archetypes + Desire Hook using 3-Step Formula & 4-Channel Sync; kills the 4 Hook Mistakes | `hook-pack.md` |
| **5** | [`dopamine-script-architect`](./.agents/skills/dopamine-script-architect/SKILL.md) | Writes spoken scripts with Dopamine Ladder, StoryLoops, The Dance (`but/therefore`), Provost Rhythm & cues | `script-draft.md` |
| **6** | [`retention-script-auditor`](./.agents/skills/retention-script-auditor/SKILL.md) | Scores scripts on a 100-point rubric (`>= 85` gate) and delivers a tightened, higher-retention rewrite | `script-audit-and-rewrite.md` |
| **7** | [`content-repurpose-funnel`](./.agents/skills/content-repurpose-funnel/SKILL.md) | Produces YouTube Offer-Ladder description, timestamps, pinned comments, cold-hook Shorts/Reels, LinkedIn/X & email | `distribution-kit.md` |

## Directory Layout

```text
kallaway-content-engine/
├── README.md
├── docs/
│   └── kallaway-channel-analysis.md
├── context/
│   └── brand-bullseye.template.md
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
        └── content-repurpose-funnel/
```
