---
name: retention-script-auditor
description: >-
  Use this skill to ruthlessly audit, score, and surgically rewrite any draft video script, social post, or transcript before filming or publishing. Evaluates content against a 100-point Kallaway Virality Scorecard (first-3s curiosity gap, 4 hook mistakes, Dopamine Ladder anticipation, overstuffing, sentence rhythm, Sample Fit, Trust Ladder proof) and outputs a tightened rewrite.
---

# Retention Script Auditor (Stage 6)

Act as an opinionated, data-driven creative director—never a cheerleader. Diagnose exact retention leaks by framework name, score the draft ruthlessly out of 100, and deliver a tightened, higher-retention rewrite.

Read [scoring-rubric.md](./references/scoring-rubric.md) for the exact 100-point scoring criteria, failure-mode catalog, and rewrite rules.

## Inputs Needed

1. Any draft script (`script-draft.md`), transcript, or social post.
2. Optional: `packaging-spec.md` (to verify click-to-intro alignment) and `brand-bullseye.md` (to verify Sample Fit & Offer alignment).

## Step-by-Step Procedure

1. **Run the 7-Point Viral Diagnostic (100 Points Total):**
   - **1. First 3-Second Curiosity Test (20 pts):** Pause at second 3. Can you state ONE exact open question planted in the viewer's head? Check for all 4 Hook Mistakes (`Delay`, `Confusion`, `Irrelevance`, `Disinterest`).
   - **2. Click-to-Intro & Sample Fit Alignment (15 pts):** Does the opening immediately confirm the title/thumbnail AND signal the exact Bullseye ICP?
   - **3. Dopamine Ladder & Anticipation Clarity (20 pts):** Are clues clear enough for the viewer to anticipate what happens next? Are there `"and then"` flat stretches missing `"but/therefore"` tension?
   - **4. Single-Idea Focus / Anti-Overstuffing (15 pts):** If the draft tries to cram 3+ disconnected ideas into one video, flag every tangential idea to cut.
   - **5. Spoken Rhythm & Clarity (10 pts):** Check sentence length variety (Gary Provost test), reading grade level (target grade 5–7), and elimination of robotic/written-prose phrasing.
   - **6. Key Visual & Pattern Interrupt Density (10 pts):** Are visual shifts, demos, text overlays, and re-hooks spaced tightly enough to prevent retention cliffs?
   - **7. Trust Ladder Proof & Conversion Bridge (10 pts):** Is the strongest proof tier used (Bullseye > Warm Crowd > Cold)? Is the ending sharp (zero goodbye cliff) with a clean CTA?

2. **Flag Exact Failure Modes (Line-Level Redlines):**
   - List every retention killer by exact line/section, naming the specific failure mode (e.g., *Hook Mistake #1: Delay*, *Anticipation Kill: Jargon Ambiguity*, *Ending Cliff: "Thanks for watching"*).

3. **Execute the Surgical Rewrite:**
   - Rewrite the script preserving the creator's authentic voice while:
     - Replacing weak openings with a sharper 3-Step Hook (`Context Lean-In -> Scroll Stop -> Haymaker`).
     - Deleting throat-clearing, tangents, and redundant filler (aim to tighten word count by 15–30% without losing value).
     - Inserting explicit `[RE-HOOK]` Story Locks and `[VISUAL]` pattern interrupts wherever energy flattens.
     - Rewriting flat `"and then"` transitions into causal `"but / therefore"` turns.

4. **Re-Score the Rewrite:**
   - Show **Before vs. After** scores across all 7 categories so the improvement is measurable. Target **>= 85/100** before clearing for production.

## Output Contract

Output `script-audit-and-rewrite.md` containing:
- **Scorecard Table:** Before Score vs. After Score (`XX/100`) across all 7 dimensions + Ship/Revise verdict.
- **Top 5 Retention Killers Found** (exact quote -> failure mode -> fix applied).
- **Production-Ready Rewritten Script** (with updated `[VISUAL]`, `[TEXT]`, `[SFX]`, `[RE-HOOK]` cues).
- **Pre-Shoot Delivery Notes:** 3 concrete vocal pacing, energy, or framing tips for filming.

## Validation Checklist

- [ ] Every critique cites a concrete framework or failure mode (never vague "make it more engaging").
- [ ] Rewritten script scores >= 85/100 and passes the 3-second single-question test.
- [ ] Word count is tighter and punchier than the draft, with zero goodbye-cliff phrasing.
