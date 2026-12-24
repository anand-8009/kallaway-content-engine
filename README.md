# Kallaway-Inspired Viral Content Automation Skill System

A modular, reusable 8-skill workflow modeled on the viral engineering, retention psychology, and conversion architecture of **@kallawaymarketing**.

> Read the full channel virality teardown & framework mapping in [`docs/kallaway-channel-analysis.md`](./docs/kallaway-channel-analysis.md).

## Skill Roster

| Stage | Skill Name | Role in Workflow | Primary Output |
| :---: | :--- | :--- | :--- |
| **0 (Orchestrator)** | [`viral-content-pipeline`](./.agents/skills/viral-content-pipeline/SKILL.md) | Chains Stages 1–7 end-to-end (`auto` or `interactive` mode) | Full `campaigns/<slug>/` folder |
| **1** | [`content-bullseye-strategist`](./.agents/skills/content-bullseye-strategist/SKILL.md) | Defines Awareness vs. Conversion game, Bullseye ICP, 40-40-20 matrix, Trust Ladder & Offer Ladder | `brand-bullseye.md` |
| **2** | [`viral-outlier-ideator`](./.agents/skills/viral-outlier-ideator/SKILL.md) | Extracts outlier mechanics, applies Illusion of Novelty reframing, scores Shock/Specificity/Sample Fit/Key Visual | `concept-briefs.md` |
| **3** | [`viral-packaging-architect`](./.agents/skills/viral-packaging-architect/SKILL.md) | Locks high-CTR titles + visual thumbnail blueprints BEFORE scripting | `packaging-spec.md` |
| **4** | [`viral-hook-machine`](./.agents/skills/viral-hook-machine/SKILL.md) | Builds 6 Hook Archetypes + Desire Hook using 3-Step Formula & 4-Channel Sync; kills the 4 Hook Mistakes | `hook-pack.md` |
| **5** | [`dopamine-script-architect`](./.agents/skills/dopamine-script-architect/SKILL.md) | Writes spoken scripts with Dopamine Ladder, StoryLoops, The Dance (`but/therefore`), Provost Rhythm & cues | `script-draft.md` |
| **6** | [`retention-script-auditor`](./.agents/skills/retention-script-auditor/SKILL.md) | Scores scripts on a 100-point rubric (>= 85 gate) and delivers a tightened, higher-retention rewrite | `script-audit-and-rewrite.md` |
| **7** | [`content-repurpose-funnel`](./.agents/skills/content-repurpose-funnel/SKILL.md) | Produces YouTube Offer-Ladder description, timestamps, pinned comments, 3 cold-hook Shorts/Reels, LinkedIn/X & email | `distribution-kit.md` |

## Quick Start

1. **One-Time Brand Setup:** Copy [`context/brand-bullseye.template.md`](./context/brand-bullseye.template.md) or run `content-bullseye-strategist`.
2. **Run the full pipeline:**
   > *"Use `viral-content-pipeline` in interactive mode for my [niche/business] targeting [ICP] with offer [offer]."*
3. **Or run any single specialist skill on demand:**
   - *"Use `viral-hook-machine` to generate 6 hooks for a video about [topic]."*
   - *"Use `retention-script-auditor` to audit and rewrite this draft script: [paste script]."*
   - *"Use `content-repurpose-funnel` to turn this script into a YouTube description, 3 Reels, and a LinkedIn post."*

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
        ├── viral-outlier-ideator/
        ├── viral-packaging-architect/
        ├── viral-hook-machine/
        ├── dopamine-script-architect/
        ├── retention-script-auditor/
        └── content-repurpose-funnel/
```
