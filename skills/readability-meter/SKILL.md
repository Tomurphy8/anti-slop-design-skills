---
name: readability-meter
description: Measure how much reading a page asks for and cut it. Scores markdown, HTML, live URLs, built sites and emails on words, reading time, sentence length, paragraph length, list length and table size, then gives a rewrite order. Use for "too much text", "make this easier to read", "reading time", "is this too long", or before shipping a page, article or email.
---

# Readability meter

## Limits
| Profile | Words | Words per sentence | Words per paragraph | List items |
|---|---|---|---|---|
| `sales` / `plan` | 850 | 25 | 60 | 5 |
| `article` | 900 | 25 | 60 | 5 |
| `page` | 950 | 25 | 60 | 5 |
| `email` | 65 | 20 | 40 | 3 |

Reading time uses 238 words a minute (Brysbaert 2019). The limits are our house limits, informed by the studies in [references/evidence.md](references/evidence.md). No study sets an exact cut-off.

```bash
M=scripts/readability.py            # relative to this skill's folder
python3 $M score page.md --profile article
python3 $M score https://example.com --profile page
python3 $M score - --profile email < email.txt
python3 $M site build/ --json before.json       # every built page
python3 $M site build/ --compare before.json    # after the rewrite
```
The script needs no packages. It fetches only the address you give it. It writes only the file you name with `--json`.

## Procedure
1. Measure first and save the numbers.
2. Pick the profile by what the reader does: buys, learns, lands or replies.
3. Rewrite in this order:
   1. Put the outcome or the answer first, in three lines or fewer.
   2. Cut repetition, scene-setting and weak examples. Keep every number with its source.
   3. Split long sentences. Give one instruction in each.
   4. Turn a process into numbered steps.
   5. Shorten long lists and paragraphs.
4. Measure again. Show the before and after numbers.

## Pitfalls
- A reading grade alone misleads, because lists and headings lower it. Report words and minutes too.
- Reference and legal pages can need more words.
- Do not apply these limits to an essay. Admired essays use longer, linked sentences.
- Never change a number or a claim to meet a limit.
