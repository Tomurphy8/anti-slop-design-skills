# Writing Style (house default)

Two rules govern all copy this skill produces. They are the default because they
remove the most common AI tells from institutional and conversion copy. They are
configurable per project: if a client wants a different voice, set it in the
brief and override here.

## Rule 1: No em-dashes

Never use the em-dash character (the long dash). Use parentheses, periods,
colons, or semicolons instead. En-dashes in numeric ranges (3-5 weeks, $15-50K,
H1-H9) are fine; they are not em-dashes.

## Rule 2: No contrastive-negation rhetoric

State the affirmative claim directly. Avoid these shapes, which read as an AI
cadence:

- "X, not Y"
- "X is not Y. It is Z."
- "X rather than Y"
- rhetorical "instead of"
- "not just X but Y"
- anaphoric "No X. No Y." lists

These constructions feel punchy in isolation and formulaic in bulk. The fix is
almost always to assert the positive and let it stand. For example, "Decisions,
not decks" becomes "Decisions you can act on." "It is not a report, it is a
prospect list" becomes "That is a prospect list."

## Verify with grep before you finish

Write clean from the start, then check. From the project root:

```bash
# em-dashes (expect none in your authored content)
grep -rn "—" <paths>

# contrastive-negation patterns (review each hit; some are legitimate)
grep -rnE ", not |[Nn]ot just | rather than | instead of |is not |isn't |\. No [A-Z]" <paths>
```

Review every hit. Genuine interrogative comparisons ("Why monthly recurring?")
and verbatim quotes from external sources are exempt; rewrite the rest.

## Why this matters

The buyer for a serious page is skeptical and has read a thousand pages of
agency copy. The em-dash pile-up and the affirm-by-denying cadence are exactly
the texture of generated marketing copy, so they quietly signal "this was
churned out." Clean, direct, affirmative copy reads as a first-class operation.

## Scope

These rules apply to newly written and edited copy. Do not retroactively rewrite
untouched existing text on a page you were only asked to extend, unless asked.

## Rule 3: Never break the fourth wall

Customer-facing copy must never narrate its own marketing mechanics. Banned:
calling anything "the sales pitch", "the commitment filter", "the funnel",
"the on-ramp", or "lead magnet" in reader-visible text; exposing framework
labels raw (Dream Outcome / Likelihood / Time / Effort); leaving internal
variant labels visible ("alt.funnel", "FUNNEL VARIANT"); naming frameworks
(Hormozi, StoryBrand) where a prospect can see them.

The frameworks build the page; the reader only ever sees benefit, proof, and
honest terms. Answer the reader's real question ("What's the catch?" gets
terms, ownership, no obligation) instead of explaining the seller's motive.
Before delivery, grep for the machinery vocabulary above and rewrite hits.

## Rule 4: Buyer-side editorial standard

Sell the outcome before the machine. Use the words your buyer uses. Keep one idea
in each sentence. Put numbers in the proof sections, and use one figure for one
fact across the whole site.
