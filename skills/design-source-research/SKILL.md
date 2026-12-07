---
name: design-source-research
description: Research pass before choosing a typeface, palette, or aesthetic for any design work. Runs an audience psychology analysis first, then checks three sources (fontsinuse.com for real product type-in-use, archives.design for historical print and screen precedent, cari.institute for named aesthetic movements) and returns a ranked, licensed recommendation. Use for any landing page, app UI, deck, card, poster, mockup, or brand work.
---

# Design source research

Run this before you pick a font or an aesthetic. Start with the audience, every time.

## When to Use
- Any new UI, landing page, mockup, deck, social card, PDF, or brand exploration.
- Any time a typeface or aesthetic is inherited from a parent brand: check it still
  fits THIS audience before keeping it.
- Any "make it look like X" request: resolve X against cari.institute first so the
  reference is a named movement with known traits, not a vibe.

## Quick Reference
| Source | What it answers | How to query |
|---|---|---|
| https://fontsinuse.com | What real products in this category set their type in, with foundry and year | `/search?terms=<category>`; read 8 to 15 uses; record typefaces by role (display, UI, numerals) |
| https://archives.design | What the serious, pre-digital version of this category looked like on paper and early screens | search org and artifact types (annual report, manual, brochure, terminal); record numeral setting, tables, rules, grids, named faces |
| https://cari.institute | Which named aesthetic the work should sit in, which to avoid, and the type each carries | browse the aesthetics index; pick 3 to 4 to own, 3 to avoid, with dates and traits |

## Procedure
1. **Audience analysis, written down first.** For each audience
   segment: what they want to feel, what they fear, what they read as competence, what
   they read as a red flag, how they consume the surface (scan vs read, phone vs desktop,
   seconds vs minutes). Then map each to a type job: which face carries the fear of
   segment A, which carries the scan speed of segment B. Two audiences usually means two
   faces with two jobs; one face for both fails one of them.
2. **fontsinuse pass.** Search the category and 6 to 10 named competitors or analogues.
   Table: brand, year, display face, UI face, numeral face, foundry, URL. Note what the
   category converges on (that is what NOT to do if differentiation matters).
3. **archives.design pass.** Search the pre-digital institutions of the category. Extract
   8 to 12 borrowable moves (numeral setting, rules, ledger grids, column rhythm, display
   contrast) with artifact URLs. This is where legitimacy signals come from.
4. **cari.institute pass.** Identify the aesthetics competitors occupy, the ones the
   product can own, the ones to avoid. Record each aesthetic's typefaces and devices.
5. **Shortlist and rank** 8 to 10 faces or pairings: foundry, licence and cost (Google
   Fonts, free, or web-licence price), precedent URL, why it serves each audience, risk.
6. **Recommend one pairing** in three sentences, and state whether it changes an inherited
   brand face or only the UI half.
7. **Save the research** to the project's docs folder.
8. Hand off to the build with the pairing pinned; then run `meta-copy-guard` on the copy.

## Pitfalls
- Skipping step 1 and starting at fontsinuse produces "what everyone uses", which is
  the opposite of the goal when the brief asks for differentiation.
- fontsinuse search pages are slow and sometimes block fetches; use the browser tools.
- archives.design tags faces inconsistently; describe letterforms when it does not name them.
- cari.institute names aesthetics, not fonts; the typeface list per aesthetic is
  reconstructed from its examples, say so.
- Inherited brand type is a starting point. The parent site can have a different audience.
- Check the licence first. A paid face needs a web licence before launch. State the cost.

## Verification
- A written audience analysis exists before any typeface is named.
- Every cited use, artifact, or aesthetic has a URL on its source site.
- The recommendation names foundry, licence, cost, and which audience each face serves.

## Extended source list (verified live 14 Sep 2026)
Jobs: (a) named aesthetics, (b) historical print/screen precedent, (c) type in use, (d) live UI precedent.

| Source | URL | Jobs | Strongest for | Access |
|---|---|---|---|---|
| Are.na, CARI channels | are.na/consumer-aesthetics-research-institute | a b | Y2K, Frutiger Aero, Neo-Y2K | free, some login |
| Aesthetics Wiki | aesthetics.fandom.com | a | Metalheart, Frutiger Aero, Neo-Aero | free |
| Frutiger Aero Wiki | frutigeraero.fandom.com | a c | Frutiger Aero | free |
| Frutiger Aero Archive | frutigeraeroarchive.org | b c | 2000s aero/Y2K | free |
| Y2K Aesthetic Institute | y2kaestheticinstitute.tumblr.com | b c | Y2K, Neo-Y2K (CARI's own researchers) | free, Tumblr |
| Web Design Museum | webdesignmuseum.org | c d | Y2K style filter, 1991-2010 web | free |
| Old Web Today | oldweb.today | c d | live browsing of archived sites in period browsers | free |
| People's Graphic Design Archive | peoplesgdarchive.org | a b | broad, has a Y2K tag | free |
| Cooper Hewitt Collection | collection.cooperhewitt.org | b | 215k objects, open data | free |
| MoMA Collection, A&D | moma.org/collection | b | modernist/postmodern | free |
| RIT Cary Graphic Design Archive | rit.edu/carycollection | b | mid-century American | free |
| Letterform Archive | letterformarchive.org | b c | type history (Emigre, Linotype) | visit/appointment |
| Standards Manual | standardsmanual.com | b | corporate/federal identity manuals | paid reprints |
| Unit Editions Manuals 1 & 2 | uniteditions.com | b | 1960s-80s identity manuals | paid book |
| Type Specimens | typespecimens.xyz | c | specimen design | free, slow updates |
| Typewolf | typewolf.com | c d | web type identification, very active | free |
| Typographica | typographica.org | c | type criticism, Library | free |
| Hoverstat.es | hoverstat.es | d | experimental UI | free |
| Siteinspire | siteinspire.com | d | contemporary web | free |
| Land-book | land-book.com | d | landing pages, fintech tag | free |
| Dark | dark.design | d | dark/terminal-adjacent UI | free |
| Mobbin | mobbin.com | d | 600k real app screens, fintech | Pro $10/mo |
| Page Flows | pageflows.com | d | recorded flows | paid from $8/mo |
| Nicely Done | nicelydone.club | d | SaaS screens by page type | free/paid |
| Logobook | logobook.com | b | 60s-80s marks | free |
| LogoArchive | logo-archive.org | b | modernist marks | free |
| Ads of the World | adsoftheworld.com | b | 88k campaigns | free |
| Museum of Brands | museumofbrands.com | b | packaging history | mostly physical |
| Vintage Computing and Gaming | vintagecomputing.com | b | terminal/early computing | free |
| BYTE complete run | archive.org/details/BYTE-MAGAZINE-COMPLETE | b | 1975-98 computing print | free |
| The Designers Republic | thedesignersrepublic.com | b | Wipeout, Metalheart-adjacent | free |
| WipEout: Futurism | readonlymemory.com | b | Metalheart, liquid chrome | paid book |

Dead or moved: vintageadbrowser.com (404), tdr.co.uk (domain for sale, use thedesignersrepublic.com), AIGA Eye on Design (shut June 2024, top-100 only).
Top ten for Y2K/terminal/fintech work: Web Design Museum, Frutiger Aero Archive, People's GD Archive, Mobbin, Page Flows, Typewolf, Aesthetics Wiki, Cooper Hewitt, Siteinspire, Land-book.
