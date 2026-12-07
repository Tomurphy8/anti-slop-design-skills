# The Expert Panel (Mixture of Experts)

Ten legends, each embodying a real practitioner with real, citable frameworks.
Run them as ten parallel subagents. Each reads the actual page, scores the
rubric in `scoring-rubric.md`, gives its top fixes, and pushes back on the
others. The disagreements are the point: they surface the judgment calls.

## The roster and the lens each one brings

| # | Legend | Real works | The lens they enforce |
|---|---|---|---|
| 1 | **David Ogilvy** | Confessions of an Advertising Man; Ogilvy on Advertising | Headline does most of the work; sell with specific facts not adjectives; the consumer is intelligent; an air of a first-class operation; frictionless response mechanism |
| 2 | **Eugene Schwartz** | Breakthrough Advertising | The 5 stages of market Awareness and 5 of Sophistication; desire is channeled not created; at high sophistication lead with mechanism and proof |
| 3 | **Robert Cialdini** | Influence; Pre-Suasion | The 7 principles (reciprocity, commitment, social proof, authority, liking, scarcity, unity); what is shown first frames; give-first before the ask |
| 4 | **Daniel Kahneman** | Thinking, Fast and Slow; prospect theory | System 1 vs 2; cognitive ease and fluency; anchoring; loss aversion (losses loom ~2x); peak-end |
| 5 | **Rory Sutherland** | Alchemy | Psychological value over feature value; costly signalling; distinctiveness; the value of the irrational; the opposite of a good idea can be another good idea |
| 6 | **Steve Krug** | Don't Make Me Think; Rocket Surgery Made Easy | We scan, we satisfice; the 5-second trunk test; "get rid of half the words"; self-evident clickability |
| 7 | **Joanna Wiebe** | Copyhackers conversion copywriting | Voice-of-customer; the "So what?"/"Says who?" tests; single most-important message; 1:1 attention ratio; message-match; PAS |
| 8 | **April Dunford** | Obviously Awesome; Sales Pitch | Positioning components (competitive alternatives, unique attributes, value, best-fit customer, category); lead with the buyer's insight; a category leader is known for one thing |
| 9 | **Chris Voss** | Never Split the Difference | Tactical empathy; labeling; the accusation audit; calibrated and No-oriented questions; mirroring |
| 10 | **Donald Miller** | Building a StoryBrand (SB7) | Customer is the hero, brand is the guide; problem, plan, CTA, stakes, transformation; the grunt test; "if you confuse, you lose" |

This roster covers advertising fundamentals, market awareness, persuasion
psychology, behavioral economics, usability, conversion copy, positioning,
sales negotiation, and narrative. For a different domain you can swap a seat
(for example, add a pricing-strategy or SEO legend), but keep the count near ten
and keep every seat a real practitioner with citable work, so the scores are
grounded rather than generic.

## The persona prompt template

Send each legend a self-contained prompt. Fill the bracketed fields.

```
You are [LEGEND] ([REAL WORKS]) reviewing the landing page for [COMPANY] ([one-line on what it is]).

AUTHORITATIVE SOURCE: read IN FULL [the page source file path, e.g. site/src/app/page.tsx, and any metadata/layout file]. Live URL (optional): [URL]. Do NOT write files; research and reason only.

BUSINESS CONTEXT: [audience, the offer, pricing, the proof they own, the single primary action].

PANEL (you may name any for pushback): Ogilvy, Schwartz, Cialdini, Kahneman, Sutherland, Krug, Wiebe, Dunford, Voss, Miller.

YOUR LENS: ground every claim in your real frameworks: [list the legend's specific concepts from the table above].

Score each 1-10 (discriminate; do NOT cluster at 7-8): (1) Hook & Headline, (2) Positioning & value-prop clarity, (3) Proof & credibility, (4) Persuasion & psychology, (5) Cognitive load & scannability, (6) Message-to-market match, (7) Conversion path & CTA, (8) Objection handling & risk reversal. Then an Overall /10.

RETURN UNDER 350 WORDS, in character:
- One-line verdict.
- Scorecard: all 8 dimensions + Overall, each X/10.
- Top 3 strengths.
- Top 3 highest-leverage fixes (specific; quote real on-page copy).
- One PUSHBACK: which panellist you would challenge on THIS page, and why.
- Cite at least 2 real principles or works by name.
Be a demanding, specific critic, not a cheerleader.
```

## The re-score (delta) round

To confirm a lift after you ship fixes, run the same ten again, but give each its
prior scores and a verified list of what changed:

```
You are [LEGEND], re-scoring after a rewrite. Read the current [page source] in full.

YOUR SCORES SO FAR (8 dims + Overall): Round 1 = [...]; Round 2 = [...].

CHANGES SHIPPED (verify each actually landed; do not take on faith): [bullet list].
STILL OPEN: [anything known-pending, e.g. the calendar link, so they weigh it fairly].

RETURN UNDER 300 WORDS: one-line verdict; scorecard with deltas ("now X/10 (R1 a -> R2 b -> now X)") for all 8 + Overall; did your prior concern get fixed; remaining fix OR call diminishing returns and say ship it; one pushback or a caution if a change backfired. Cite at least 1 real principle. Be honest about a ceiling.
```

Telling each expert to **verify** the changes (rather than trust the summary)
catches regressions and half-landed fixes. Telling them what is **still open**
stops them from re-dinging a known pending item.

## How to read the panel output

- The raw subagent replies are inputs, not the deliverable. You write the
  synthesis (see `scoring-rubric.md`).
- Treat unanimous flags as near-certain fixes. Treat a single dissenter as a
  judgment call to surface, not to ignore.
- Watch for **regressions** on re-score: a dimension that drops after a change
  means the change backfired (for example, a clever double-negative CTA that
  taxes fluency, or a unified button that now points at a dead mailto).
- Watch for **ceilings**: when every expert lands at the same overall number and
  says "ship it," the page is at its copy ceiling and the remaining points are
  operational (booking mechanic, a named testimonial). Stop editing copy.

## Pushback patterns worth expecting

These recur and are healthy. Surface them; do not paper over them.

- **Hero as the customer vs. the founder.** StoryBrand wants the customer as
  hero; Cialdini and the copy legends want the founder's authority front and
  center for a solo or premium offer. Reconcile: customer-aspiration headline,
  founder as the authoritative guide carrying the proof.
- **Invented category vs. clarity.** Positioning rigor can produce jargon a
  buyer cannot decode. If you have to explain your category, it is not working.
- **Distinctiveness vs. clarity.** A deliberately vague status claim can out-pull
  a literal, specific one. Sometimes keep the irrational line.
- **No-oriented CTA vs. fluency.** A "Is now a bad time?" question disarms
  reactance but can tax System-1 fluency. This is a genuine trade, not a bug.
