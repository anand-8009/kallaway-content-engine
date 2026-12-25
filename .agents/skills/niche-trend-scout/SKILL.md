---
name: niche-trend-scout
description: >-
  Use this skill to autonomously research live trending tools, viral discussions, breakout videos, and emerging pain points in the user's niche (from context/brand-bullseye.md), filter out empty hype, and pitch the Top 3 highest-upside video topics for the user to choose from.
---

# Niche Trend Scout (Autonomous Live Research Engine)

Eliminate blank-page topic picking. This skill uses live web search to scan what is surging *right now* in the user's niche, cross-references it against `context/brand-bullseye.md`, applies Kallaway's Outlier + Illusion of Novelty lens, and outputs **3 sharp, ready-to-choose topics** (1 Core, 1 Inner, 1 Outer — or matched to the user's current campaign goal).

Read [trend-research-playbook.md](./references/trend-research-playbook.md) for the exact search query templates, signal-vs-hype filter, and Top-3 pitch output format.

## Inputs Needed

1. `context/brand-bullseye.md` (reads niche, Bullseye ICP, 40-40-20 matrix, Trust Ladder, Anti-Hype rules, and primary video format automatically).
2. Optional: User focus override (e.g., *"focus on free tools this week"* or *"focus on freelancing/money angles"*).
3. Current date (to ensure trends are genuinely fresh—last 7–30 days).

## Step-by-Step Procedure

1. **Read Brand Context First:**
   - Load `context/brand-bullseye.md` to pull exact ICP pain points, banned clichés, named brand mechanisms, and 40-40-20 pillars.
   - Check `campaigns/` (if present) so you NEVER pitch a topic the user already produced recently.

2. **Run 4 Parallel Live Trend & Outlier Searches:**
   Execute targeted web searches across 4 distinct signal lanes (anchored to the current month/year):
   - **Lane A — Breakout Tools & Launches:** New or newly updated tools/features in the niche that actually solve a real workflow problem (not vaporware demos).
   - **Lane B — Viral YouTube & Short-Form Outliers:** High-performing recent videos/topics in the niche (high curiosity framing, strong viewer demand).
   - **Lane C — Acute Community Pain Points:** Reddit, X, Hacker News, or forum threads where learners, professionals, or business owners are asking *"how do I automate/solve/make money with [X]?"*
   - **Lane D — Money & Real-World Use Cases:** Concrete freelance gigs, micro-products, agency workflows, or speed-up stacks people are actively paying for right now.

3. **Apply the Anti-Hype & Viral Pre-Filter:**
   Discard any candidate that fails these checks:
   - Pure news/press-release hype with no repeatable 5-minute workflow viewers can actually run.
   - Generic listicle ("10 crazy AI tools") with no single sharp thesis.
   - Missing a clear **Key Visual** (live screen build, before/after timer benchmark, or teardown).
   - Already saturated with identical takes unless reframed through a proprietary **Illusion of Novelty** mechanism.

4. **Select & Balance the Top 3 Topics:**
   Select the **3 strongest distinct candidates**, deliberately covering:
   - **Topic 1 (Core — Money / Business Value):** Direct revenue, client service, or high-ROI business automation build.
   - **Topic 2 (Inner — 5-Minute Speed / Mastery):** High-utility daily workflow that turns a multi-hour task into a 5-minute build.
   - **Topic 3 (Outer — High-Ceiling Viral Trend / Contrarian Shift):** Timely breakout tool, bold comparison, or contrarian reality check built for 100K discovery velocity.
   *(Score each on the 20-point Virality Pre-Filter: Shock / Specificity / Sample Fit / Key Visual — every finalist must score >= 16/20.)*

5. **Present the Top 3 Decision Menu & Pause:**
   Present the 3 topics cleanly so the user can pick in 5 seconds by replying `1`, `2`, or `3` (or `custom` to tweak an angle).

## Output Contract

Output a crisp **Top 3 Trending Topics** table/cards (and save to `campaigns/latest-topic-radar.md` if running in a workspace), where each topic shows:
- **Option # (`1`, `2`, `3`) & 40-40-20 Tier** (`Core` / `Inner` / `Outer`)
- **Working Title** (packaging-first, <= 60 chars)
- **Why It's Trending Right Now** (1–2 sentences backed by live search signal/sources)
- **The 5-Minute Live Build / Key Visual** (what viewers literally see built on screen)
- **Viral Hook Preview (0–3s)** (1-line sample scroll-stop)
- **Virality Score (`XX/20`)** (Shock / Specificity / Sample Fit / Key Visual)

End with one direct prompt:
> **"Reply `1`, `2`, or `3` (or tell me any tweak) and I'll generate the complete production kit: 5-Min YouTube video + YouTube Shorts + Instagram Reels."**

## Validation Checklist

- [ ] Live web search was actually executed for current trends (never hallucinated "trending" news).
- [ ] Zero generic "10 insane AI tools" listicles or banned hype clichés.
- [ ] All 3 topics are distinct across Core, Inner, and Outer tiers and score >= 16/20.
- [ ] Every topic includes a concrete, demonstrable 5-minute Key Visual and clear ICP payoff.
