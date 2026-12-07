---
name: landing-page-studio
description: >-
  Use whenever the user wants to create, build, redesign, write, critique,
  stress-test, score, or optimize a landing page, marketing site, hero section,
  pricing page, or conversion copy for a company, product, or service. Also use
  when the user asks for an expert review of an existing page, wants to know why
  a page is not converting, or asks to "make the site convert." Covers the full
  lifecycle: brief, build, a ten-legend expert-panel stress test with scoring
  and pushback, a prioritized optimization roadmap, and ship (build, verify,
  deploy). Trigger this even when the user does not say the word "skill": phrases
  like "build a landing page," "review my homepage," "rewrite my hero," "rank my
  site," or "help my pricing page convert" should all pull this in.
---

# Landing Page Studio

A repeatable pipeline for creating and optimizing high-converting landing pages,
with a ten-expert review built in. The experts are personas that your model plays from
published books. Their scores are a model's opinion, so use them to rank fixes and use
your own conversion data to judge results.

The core idea: build with strong defaults, then stress-test the page through a
panel of ten marketing and psychology legends who score a shared rubric, argue
with each other, and hand back a ranked, prioritized fix list. Iterate until the
panel calls diminishing returns.

## When to run the full pipeline vs. part of it

- **New page from scratch**: run all six stages.
- **Critique or score an existing page**: jump to Stage 3 (Panel) and Stage 4
  (Synthesize). You do not need to rebuild first.
- **Targeted rewrite** (just the hero, just pricing): use Stage 5
  (Optimization Playbook) directly, then a single panel round to confirm.

## The six stages

1. **Brief.** Capture the one thing this page must do (book a call, start a
   trial, raise a round). Capture the buyer, their bleed, the proof you own, the
   single primary action, and the price. If any of these are missing, ask. A
   page with no single goal cannot be scored.

2. **Build.** Construct the page with strong defaults. See
   `references/build-and-ship.md` for the stack-agnostic component patterns,
   section discipline, and the build/verify/deploy loop. Default to fewer, fatter
   sections: cognitive load is the dimension that sinks most pages.

3. **Panel.** Convene the ten-legend expert panel. Each legend reads the actual
   page, scores the eight-dimension rubric, names their top fixes, and pushes
   back on the other experts. Run all ten in parallel as subagents. See
   `references/expert-panel.md` for the roster, the real frameworks each one
   applies, and the exact persona prompt template.

4. **Synthesize and rank.** Aggregate the ten scorecards into one master table,
   rank the dimensions weakest-first, surface the cross-expert debates, and
   produce a prioritized roadmap. See `references/scoring-rubric.md` for the
   eight dimensions and the aggregation method.

5. **Optimize.** Apply the highest-leverage fixes. See
   `references/optimization-playbook.md` for the move set distilled from real
   rounds: hero, CTA, cognitive load, positioning, pricing, scarcity, proof,
   and the StoryBrand/Cialdini/Schwartz/Kahneman principles behind each.

6. **Iterate and ship.** Re-run the panel with each expert's prior scores so they
   show deltas and confirm the lift. Stop when the panel calls diminishing
   returns or the only remaining gaps are operational (a real booking link, a
   named client testimonial). Then build, verify, and deploy.

## Writing style

All copy this skill produces follows a house style by default: no em-dashes, and
no contrastive-negation rhetoric ("X, not Y" / "it is not X, it is Z" /
"instead of" / "No X. No Y."). These read as AI tells and weaken institutional
copy. Write the affirmative claim directly, then grep the output to verify. Full
rules and the grep patterns are in `references/writing-style.md`. This default is
configurable per project.

## How to run one panel round (quick reference)

1. Point each of the ten subagents at the real page source (the file, or the live
   URL) and tell them to read it in full before scoring.
2. Give each its persona, its real frameworks, the eight-dimension rubric, and a
   tight output format (verdict, scorecard, top fixes, one pushback). On re-score
   rounds, also give each its prior scores so it reports deltas.
3. Aggregate, rank weakest-first, and write the synthesis yourself. The raw
   subagent outputs are not the deliverable; the ranked roadmap is.
4. Surface the debates explicitly. The pushback between experts is where the real
   judgment calls live (for example, a status-claim headline vs. a numbers-built
   headline, or a No-oriented CTA vs. a clean positive ask).

## Meta-lessons the panel keeps repeating

These show up round after round and are worth holding from the start:

- **Cut, do not add.** The usual failure mode of a proof-rich page is volume.
  More sections, more case studies, and more founder assets deepen the load
  problem. Collapse and subtract first.
- **Proof is the crown jewel.** Specific, attributable numbers are the hardest
  asset to fake and the easiest to score a 9. Protect them through every edit.
  A named client testimonial is the path from 9 to 10.
- **One taxonomy, one spine.** Two parallel lists (for example five "outcomes"
  and five "capabilities") force the reader to reconcile your filing system.
  Pick the buyer-facing spine and subordinate the rest to it.
- **Do not A/B test at low traffic.** Most early-stage pages lack the volume for
  significance. Use judgment, not split tests.
- **The booking mechanic caps the page.** A "Book a call" button that opens a
  blank email is a message-match break at the highest-intent click. A real
  calendar link is often the single largest remaining lever.
