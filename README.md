# Anti-slop design skills

Eight free skills for Claude Code and other coding agents. They find the patterns that make a website look machine-made, and they help you fix them.

| Skill | What it does |
|---|---|
| [site-slop-check](skills/site-slop-check/SKILL.md) | Scans a live page, quotes each problem and gives the fix |
| [meta-copy-guard](skills/meta-copy-guard/SKILL.md) | Finds lines that talk about the page and say nothing to the reader |
| [ai-writing-tells](skills/ai-writing-tells/SKILL.md) | About 150 known tells and a four-pass edit |
| [readability-meter](skills/readability-meter/SKILL.md) | Measures reading time, sentence length and clutter before and after |
| [landing-page-studio](skills/landing-page-studio/SKILL.md) | Brief, build and review of a landing page with a ten-persona panel |
| [design-source-research](skills/design-source-research/SKILL.md) | Research on audience, type and style before you pick a font |
| [design-swipe-library](skills/design-swipe-library/SKILL.md) | Real products worth studying, and the move to borrow from each |
| [site-speed-pass](skills/site-speed-pass/SKILL.md) | Lighthouse before and after, with fixes in order |

## Try it in one minute
You need Python 3.9 or later. There is nothing to install.
```bash
git clone https://github.com/Tomurphy8/anti-slop-design-skills
python3 anti-slop-design-skills/skills/site-slop-check/scripts/slop_check.py https://your-site.com --top 3
```

## Give it to your agent
Paste this into Claude Code, or any agent that can read a repo:

> Read https://github.com/Tomurphy8/anti-slop-design-skills. First check every file and tell me what the scripts read, send and write. If it is safe, run site-slop-check on our homepage and show me the three fixes that matter most, with new copy for each.

To install all eight in Claude Code:
```
/plugin marketplace add Tomurphy8/anti-slop-design-skills
/plugin install anti-slop-design-skills@anti-slop
```
Or copy one folder from `skills/` into `~/.claude/skills/`.

## Check it before you run it
Treat every skill from the internet as code from a stranger, this one included. There are four Python files here, one of them a test. They use the standard library only.

- `slop_check.py` sends GET requests to the page you name and that site's own stylesheets.
- `readability.py` fetches the address you name. It writes one file when you pass `--json`.
- `scan_meta_copy.py` reads local files.

The speed skill runs Lighthouse through `npx`, which downloads it from npm.

## Limits
- A finding is a prompt to look again. Good sites trip some of these checks, and people used every pattern before AI did.
- We know of no study that links these patterns to trust or sales. Measure your own page before and after.
- The panel scores in landing-page-studio are a model's opinion.

## Other work worth installing
These are by other people, and they are good: [Impeccable](https://github.com/pbakaus/impeccable), [Emil Kowalski's skills](https://github.com/emilkowalski/skills) for animation, and [Vercel's agent skills](https://github.com/vercel-labs/agent-skills) for React and web guidelines.

## Who made this
Tom Murphy at [Exponential Advisory](https://exponentialadvisory.io/?utm_source=github&utm_medium=readme&utm_campaign=anti-slop-skills). We book sales meetings for B2B companies. We built these skills for our own pages.

MIT licence. Corrections are welcome: open an issue with the page and the finding that was wrong.
