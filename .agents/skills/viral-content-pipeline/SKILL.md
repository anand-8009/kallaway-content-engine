---
name: viral-content-pipeline
description: >-
  Master orchestrator skill for running the complete Kallaway-inspired viral content automation workflow end-to-end. Chains all 7 specialist skills (Bullseye Strategy -> Outlier Ideation -> Packaging-First -> Hook Machine -> Dopamine Scripting -> Retention Audit -> Omnichannel Distribution & Funnel) from a single topic, niche, or campaign brief.
---

# Viral Content Pipeline (End-to-End Orchestrator)

Run the full 7-stage viral content production engine from strategy to publish-ready scripts and omnichannel distribution kits. Use this skill when the user wants a complete, repeatable content campaign built from scratch, or wants to automate their weekly content workflow.

## Workflow Architecture

```text
[Stage 1] content-bullseye-strategist  -->  brand-bullseye.md
                  |
[Stage 2] viral-outlier-ideator        -->  concept-briefs.md
                  |
[Stage 3] viral-packaging-architect    -->  packaging-spec.md  (LOCK BEFORE SCRIPTING)
                  |
[Stage 4] viral-hook-machine           -->  hook-pack.md
                  |
[Stage 5] dopamine-script-architect    -->  script-draft.md
                  |
[Stage 6] retention-script-auditor     -->  script-audit-and-rewrite.md  (GATE: >= 85/100)
                  |
[Stage 7] content-repurpose-funnel     -->  distribution-kit.md
```

## Execution Modes

Ask the user (or infer from their prompt) which mode they want:
- **Full Autopilot (`auto`):** Runs all 7 stages sequentially, picking the `#1` scored option at each gate, and writes all deliverables into a campaign folder `campaigns/<slug>/`.
- **Interactive Co-Pilot (`interactive` — recommended for flagship videos):** Pauses after **Stage 2** (pick concept) and **Stage 3** (approve title/thumbnail packaging) before drafting the script.
- **Single-Stage Sprint:** Jump straight to any individual specialist skill when you already have upstream inputs (e.g., use `retention-script-auditor` directly on an existing draft).

## Step-by-Step Orchestration Procedure

1. **Check for Existing Brand Context:**
   - Look for `brand-bullseye.md` in the current project/workspace.
   - If present, reuse it and skip to **Stage 2** (unless the user wants a strategy refresh).
   - If missing, invoke/follow `content-bullseye-strategist` to create `brand-bullseye.md`.

2. **Stage 2 — Outlier Ideation (`viral-outlier-ideator`):**
   - Generate 5 scored concepts across the 40-40-20 matrix with Illusion of Novelty reframes and Key Visuals.
   - Save to `campaigns/<slug>/02-concept-briefs.md`.
   - *(In `interactive` mode, pause for user selection; in `auto` mode, pick `#1`.)*

3. **Stage 3 — Packaging Lock (`viral-packaging-architect`):**
   - Generate 10 titles + 3 visual thumbnail blueprints + A/B test pair.
   - Save to `campaigns/<slug>/03-packaging-spec.md`.
   - **Hard Rule:** Do NOT proceed to scripting until packaging is locked.

4. **Stage 4 — Hook Pack (`viral-hook-machine`):**
   - Generate all 6 Viral Hook Archetypes (+ Desire-Based Hook if conversion-focused), 3-Step breakdowns, and 4-Channel sync specs for the Top 2 hooks.
   - Save to `campaigns/<slug>/04-hook-pack.md`.

5. **Stage 5 — Dopamine Script (`dopamine-script-architect`):**
   - Draft the full spoken script with StoryLoops, The Dance (`but/therefore`), Gary Provost rhythm, and inline `[VISUAL]`, `[TEXT]`, `[SFX]`, `[RE-HOOK]` cues.
   - Save to `campaigns/<slug>/05-script-draft.md`.

6. **Stage 6 — Viral Quality Gate (`retention-script-auditor`):**
   - Score `05-script-draft.md` on the 100-point rubric and surgically rewrite any retention leaks.
   - **Quality Gate:** Loop until the rewritten script scores **>= 85/100**.
   - Save to `campaigns/<slug>/06-script-final.md`.

7. **Stage 7 — Omnichannel Echo & Funnel (`content-repurpose-funnel`):**
   - Generate YouTube Offer-Ladder description, timestamps, pinned comments, 3 native short-form vertical cutdowns (with fresh cold hooks), LinkedIn/X post, and launch newsletter.
   - Save to `campaigns/<slug>/07-distribution-kit.md`.

## Final Handoff Summary

Upon completion, provide a concise executive summary linking all generated campaign files, highlighting:
- Locked Title + A/B Variant & Thumbnail Concept
- Winning Hook Archetype & 3-Second Curiosity Question
- Before -> After Audit Score (`XX/100 -> YY/100`)
- Ready-to-publish omnichannel asset checklist
