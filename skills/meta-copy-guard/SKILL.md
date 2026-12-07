---
name: meta-copy-guard
description: Find and remove meta-copy, the lines on a page that talk about the page, the system or the author's principles instead of helping the reader (for example "ranked by live price, never by payment"). Use before shipping any page, panel, empty state, caption or tooltip, when reviewing generated frontend copy, or when a line "sounds like AI" and you want the name for why.
---

# Meta-copy guard

Meta-copy is text on the page that is about the page, the system or the author's principles. The reader learns nothing they can act on. A model often writes it because a brief gave it a rule, and it printed the rule on the screen.

Three real examples from generated trading-app screens:
> trending is ranked by live price action and depth, never by payment · placement is not for sale

> sorted by value, never by PnL · cost basis shows at order entry, not here · both on purpose

> pulled straight from your fills. Credibility is automatic, not claimed.

## The five families
| Family | Tell | Example |
|---|---|---|
| Unprompted denial | Denies a bad practice nobody raised | "never by payment" |
| Virtue caption | Adjectives that certify the author | "an honest view of the market" |
| Process narration | Implementation shown as copy | "Trend is read from the live screener feed." |
| Stage direction | Describes the screen to someone looking at it | "This panel shows your open positions." |
| Rationale leak | A design decision as body text | "Designed to keep ranking fair." |

Keep a disclosure that names a limit the reader needs: "Smart contracts are unaudited." "Rates as of 14:00 UTC."

## Three tests
1. **Opposite.** Would anyone write the negation on their site? If nobody would, the line carries no information. Cut it.
2. **Subject.** If the subject is "we", "the system" or "this panel", look again. Good interface copy is about the reader or the thing they act on.
3. **Action.** Does the reader do anything differently after this line? If not, cut it, or turn it into a fact or an action.

## Procedure
1. Scan the source: `python3 scripts/scan_meta_copy.py <files or folders>`. It prints `file:line [family] text` and exits 1 on a hit. It reads files only.
2. Apply the three tests to each hit. Cut the line, turn it into a fact, or turn it into an action.
3. Search class names and comments for `honest`, `trust`, `note` and `rationale`. A class named after a virtue often holds a printed rule.
4. Fix the mock-up or design source too, or the line returns on the next port.
5. Run the scan again. Keep only the disclosures you can defend.

## Stop it at the source
Write briefs as behaviour: "rank by depth". A brief that says "never rank by payment" gives the model a denial to repeat.

## Pitfalls
- The scanner casts a wide net. "Trusted contacts" can be a feature name.
- Keep legal and safety disclosures.
- "Powered by X" is fine when X is a named partner.
- Empty states collect the most meta-copy. They need the next action.
