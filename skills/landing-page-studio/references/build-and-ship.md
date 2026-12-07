# Build and Ship

Stack-agnostic patterns for constructing the page and a tight build/verify/deploy
loop. The examples use Next.js (App Router) plus Tailwind because that is a common
default, but the principles transfer to any stack.

## Section discipline (the most important build rule)

Cognitive load is the dimension that sinks most pages. Decide the section list
before writing components, and keep it short. A focused landing page is roughly
10 to 13 sections, in this order:

1. Nav (5 links max, one CTA button)
2. Hero (one headline, one subhead, one primary CTA, one transitional CTA)
3. Social-proof strip (logos or a marquee)
4. Proof (3-4 case studies)
5. Outcomes (the buyer-facing spine: what they get)
6. Capabilities (the delivery engine behind the outcomes, collapsed/expandable)
7. How it works (the plan, two or three steps)
8. Pricing (one clear spine)
9. Founder/operator (authority, the guide)
10. Fit check (qualify in and out)
11. FAQ (objection handling)
12. CTA (the close)
13. Footer

If you find yourself with five near-identical "service" sections, collapse them
into one section with expandable rows. The detail belongs behind a click, not
stacked vertically. "Get rid of half the words, then half of what is left."

## Component patterns that keep a page consistent

Build a few small reusable components and feed them data, so the page stays
visually uniform and easy to trim:

- A `SectionHeader` (title, optional sub; no all-caps label above it) used by every section.
- A `Stat` tile for proof numbers, used in a 4-up strip.
- A `CaseCard` for the proof section.
- An `OutcomeCard` for the outcomes.
- A collapsed `<details>`/`<summary>` block for capabilities and the FAQ, so
  depth lives behind a self-evident click.

## One CTA, one action

Use a single booking constant and one verb everywhere:

```tsx
const BOOKING = "https://cal.com/your-handle/20min"; // a real calendar, not a mailto
```

A "Book a call" button that resolves to a blank email is a message-match break at
the highest-intent click, and the panel will dock the CTA score for it every time.
If no calendar link exists yet, flag it as the top operational gap.

## The verify loop (run before every deploy)

```bash
cd <site dir>
# style checks on your authored content
grep -rn "—" src/ || echo "no em-dashes"
grep -rnE ", not |[Nn]ot just | rather than | instead of |is not |\. No [A-Z]" src/ || echo "no contrastive"
# build must pass clean
npm run build
```

After deploy, confirm the live page actually serves what you shipped:

```bash
curl -s -o /dev/null -w "%{http_code}\n" https://<your-domain>   # expect 200
curl -s https://<your-domain> | grep -o "<a key headline phrase>" # confirm content is live
curl -s https://<your-domain> | grep -c "—"                       # expect 0
```

Remember that a `&` in copy renders as `&amp;` in served HTML, so grep for the
encoded form when verifying.

## Deploy and commit conventions

- Deploy from the site directory (for Vercel: `vercel --prod`), then confirm the
  canonical domain returns 200 and shows the new copy.
- Keep commits scoped. If the project has both a content/plan layer and a site
  layer, commit them separately with clear messages so each diff is reviewable.
- Do not push or deploy to production when the user has asked to review a diff
  first. Build locally, show the diff, then ship on their go-ahead.

## Trust-but-verify on every claim

Every proof number on the page must be real and attributable. Self-reported
numbers cap credibility at a 9; a named client quote or a linked logo is the path
to a 10. Never invent metrics, prices, or logos to fill a section.
