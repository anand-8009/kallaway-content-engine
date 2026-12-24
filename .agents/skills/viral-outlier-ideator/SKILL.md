---
name: viral-outlier-ideator
description: >-
  Use this skill to discover high-probability viral content ideas, analyze outlier videos in a niche, reframe evergreen topics with the Illusion of Novelty, and score concepts before packaging or scripting. Produces ranked concept briefs aligned with the 40-40-20 rule and Sample Fit.
---

# Viral Outlier Ideator (Stage 2)

Nothing can save a weak idea. This skill mines structural outlier mechanics (never copying wording verbatim), applies proprietary reframing, and outputs scored, high-upside concept briefs ready for Stage 3 (`viral-packaging-architect`).

Read [outlier-patterns.md](./references/outlier-patterns.md) for the Outlier Ratio math, Shock Score rubric, Illusion of Novelty reframing steps, and cross-niche idea mining playbook.

## Inputs Needed

1. `brand-bullseye.md` (from Stage 1, or user's niche + ICP + offer).
2. Optional: 3–10 outlier examples (titles/links/metrics from target or adjacent niches), or a seed topic/campaign goal.
3. Target format: `long-form` (YouTube 10–35m), `short-form` (Reels/TikTok/Shorts 45–90s), or `mixed`.

## Step-by-Step Procedure

1. **Outlier Pattern Extraction (if examples provided or researched):**
   - Identify **Outliers** (videos earning >= 3x the channel's median views or > 1x subscriber count).
   - Extract the **underlying structural mechanic**, NOT the surface topic:
     - *Pain point addressed*
     - *Hidden mechanism / contrarian tension*
     - *Payoff timeframe or magnitude*
     - *Emotional trigger (curiosity, FOMO, status, relief, surprise)*

2. **Cross-Niche Concept Synthesis (5–10 Raw Angles):**
   - Generate candidate concepts distributed across the **40-40-20 matrix** (Core / Inner / Outer).
   - Prioritize two high-leverage lanes:
     - **Common idea + First-to-market** (timely shift, new AI workflow, platform reset), OR
     - **Evergreen pain + Uncommon angle** (hidden psychology, reverse-engineered system, teardown).

3. **Apply the "Illusion of Novelty" Reframe:**
   - Take every familiar/evergreen topic and reframe it so the viewer thinks *"I've never heard it explained like THIS"*:
     - Give the core mechanic a **memorable proprietary name** (e.g., "The Dopamine Ladder", "The 3-Second Sample Fit Filter").
     - Anchor it to a **Key Visual** (a concrete demo, teardown chart, diagram, or famous case study that makes the concept immediately visual).
     - Attach the highest available **Trust Ladder proof**.

4. **Score & Prune Concepts (Virality Pre-Filter):**
   - Score each concept 1–5 on four axes (max 20):
     - **Shock / Novelty Score:** Does it challenge an assumption or reveal a hidden mechanism?
     - **Specificity Score:** Is the claim concrete and measurable (zero vague advice)?
     - **Sample Fit Score:** Will the first 3 seconds immediately attract the Bullseye ICP?
     - **Key Visual Score:** Does it have a compelling visual anchor (demo, data curve, teardown)?
   - Cut anything scoring under **15/20**. Keep the top **5 ranked concepts**.

## Output Contract

Output `concept-briefs.md` with the Top 5 Ranked Concepts, each formatted with:
- **Concept Name & Working Angle**
- **Targeting Tier:** `Core (40%)` | `Inner (40%)` | `Outer (20%)`
- **Core Idea (1 sentence):** The single sharp thesis (strictly ONE idea per video).
- **Proprietary Mechanism Name (Illusion of Novelty)**
- **Key Visual Anchor:** What viewers will literally watch on screen.
- **Trust Ladder Proof:** Exact Bullseye/Warm-Crowd/Cold proof to cite.
- **Virality Score Breakdown:** Shock / Specificity / Sample Fit / Key Visual (`XX/20`)
- **Recommended Next Step:** Flag the `#1 Pick` to send to `viral-packaging-architect`.

## Validation Checklist

- [ ] Every concept expresses ONE clear, single-idea thesis (no multi-topic mashups).
- [ ] At least 3 concepts challenge conventional wisdom or reveal a hidden mechanism.
- [ ] Every concept includes a concrete Key Visual (not just talking-head advice).
- [ ] No generic "5 tips for X" concepts survive the cut.
