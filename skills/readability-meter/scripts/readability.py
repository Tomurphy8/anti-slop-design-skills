#!/usr/bin/env python3
"""Readability meter: score any text against reading limits backed by measured data (references/evidence.md).

  python3 readability.py score <file|URL|-> [...] [--profile sales|article|page|email|plan] [--json]
  python3 readability.py site <dir of built .html files> [--json out.json] [--compare before.json] [--group-depth 1]

Inputs: .md, .txt, .html, .htm, a live http(s) URL, or - for stdin. Markdown front matter is skipped.
Metrics: words, reading minutes at 238 words a minute (Brysbaert 2019), mean sentence length, share of sentences
over 25 words, Flesch-Kincaid grade, paragraphs over 60 words, longest list, tables larger than 2 rows by 2 columns.
`score` prints PASS or FAIL against the profile and exits 1 on any FAIL. `site` prints one row per page group.
No dependencies beyond the standard library.
"""
import html as H
import json
import re
import sys
import urllib.request
from pathlib import Path

PROFILES = {   # word budget, sentence cap, paragraph cap, list cap; tables over 2 by 2 always fail
    "sales":   {"words": 850, "sentence": 25, "paragraph": 60, "list": 5},   # shared sales docs: under 3.6 min
    "plan":    {"words": 850, "sentence": 25, "paragraph": 60, "list": 5},
    "article": {"words": 900, "sentence": 25, "paragraph": 60, "list": 5},   # answer-first articles: under 4 min
    "page":    {"words": 950, "sentence": 25, "paragraph": 60, "list": 5},   # a landing page
    "email":   {"words": 65, "sentence": 20, "paragraph": 40, "list": 3},    # a cold email body before sign-off
}
WORD = re.compile(r"[A-Za-z0-9£$€][A-Za-z0-9'’%&-]*(?:[.,]\d+)*")   # B2B, $4.4M, 7.3% count as one word


def fetch(src):
    if src == "-":
        return sys.stdin.read(), "text"
    if re.match(r"https?://", src):
        req = urllib.request.Request(src, headers={"User-Agent": "Mozilla/5.0 readability-meter"})
        return urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore"), "html"
    p = Path(src)
    kind = "html" if p.suffix.lower() in (".html", ".htm") else "md"
    return p.read_text(encoding="utf-8", errors="ignore"), kind


def blocks_from_html(src):
    m = re.search(r"<main[^>]*>(.*)</main>", src, re.S) or re.search(r"<body[^>]*>(.*)</body>", src, re.S)
    t = m.group(1) if m else src
    t = re.sub(r"<(script|style|svg|noscript|nav|footer)[^>]*>.*?</\1>", " ", t, flags=re.S)
    big = 0
    for tb in re.findall(r"<table.*?</table>", t, re.S):
        rows = re.findall(r"<tr.*?</tr>", tb, re.S)
        cols = max([len(re.findall(r"<t[hd][ >]", r)) for r in rows] or [0])
        big += len(rows) > 3 or cols > 2          # header row plus 2 rows
    lists = [len(re.findall(r"<li[ >]", l)) for l in re.findall(r"<[ou]l[ >].*?</[ou]l>", t, re.S)]
    paras = [H.unescape(re.sub(r"<[^>]+>", " ", p)) for p in re.findall(r"<p[ >].*?</p>", t, re.S)]
    plain = H.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"</(p|li|h[1-6]|td|th|div|dt|dd|blockquote)>", ". ", t)))
    return re.sub(r"\s+", " ", plain), paras, max(lists or [0]), big


def blocks_from_md(src):
    if src.startswith("---"):
        parts = re.split(r"^---\s*$", src, maxsplit=2, flags=re.M)
        src = parts[2] if len(parts) > 2 else src
    body = re.sub(r"\]\([^)]*\)", "]", src)
    big = 0
    for tb in re.findall(r"(?:^\|.*\|\s*$\n?)+", body, flags=re.M):
        rows = [r for r in tb.strip().splitlines() if not re.match(r"^\|\s*:?-", r)]
        cols = max(len(r.strip().strip("|").split("|")) for r in rows)
        big += len(rows) - 1 > 2 or cols > 2
    run = worst = 0
    for l in body.splitlines():
        run = run + 1 if re.match(r"\s*([-*]|\d+\.)\s", l) else 0
        worst = max(worst, run)
    paras = [p for p in re.split(r"\n\s*\n", body) if p.strip() and not p.lstrip().startswith(("|", "-", "*", "#", ">")) and not re.match(r"\s*\d+\.", p)]
    plain = re.sub(r"^\s*(#+|[-*]|\d+\.|>)\s*", "", body, flags=re.M)
    plain = re.sub(r"\n+", ". ", plain)
    plain = re.sub(r"[*_`]{1,3}", "", plain)
    return plain, paras, worst, big


def metrics(src, kind):
    plain, paras, longest_list, big = blocks_from_html(src) if kind == "html" else blocks_from_md(src)
    sents = [s for s in re.split(r"(?<=[.!?])\s+", plain) if len(WORD.findall(s)) >= 3]
    lens = [len(WORD.findall(s)) for s in sents] or [0]
    words = len(WORD.findall(plain))
    sw = sum(lens) or 1
    syl = sum(max(1, len(re.findall(r"[aeiouy]+", w.lower())) - (w.lower().endswith("e") and len(re.findall(r"[aeiouy]+", w.lower())) > 1))
              for s in sents for w in re.findall(r"[A-Za-z]+", s))
    return {"words": words, "minutes": round(words / 238, 1), "mean_sentence": round(sw / max(1, len(sents)), 1),
            "over25_pct": round(100 * sum(l > 25 for l in lens) / max(1, len(lens)), 1),
            "longest_sentence": max(lens), "fk_grade": round(0.39 * sw / max(1, len(sents)) + 11.8 * syl / sw - 15.59, 1),
            "long_paragraphs": sum(len(p.split()) > 60 for p in paras), "longest_paragraph": max([len(p.split()) for p in paras] or [0]),
            "longest_list": longest_list, "big_tables": big}


def verdict(m, prof, src):
    L, fails = PROFILES[prof], []
    if m["words"] > L["words"]: fails.append(f"{m['words']} words (limit {L['words']})")
    if m["longest_sentence"] > L["sentence"]: fails.append(f"a {m['longest_sentence']}-word sentence (limit {L['sentence']})")
    if m["longest_paragraph"] > L["paragraph"]: fails.append(f"a {m['longest_paragraph']}-word paragraph (limit {L['paragraph']})")
    if m["longest_list"] > L["list"]: fails.append(f"a list of {m['longest_list']} (limit {L['list']})")
    if m["big_tables"]: fails.append(f"{m['big_tables']} tables over 2 by 2")
    if re.search("[—–]", src): fails.append("em or en dash")
    return fails


def cmd_score(args):
    prof = args[args.index("--profile") + 1] if "--profile" in args else "article"
    items = [a for i, a in enumerate(args) if not a.startswith("--") and (i == 0 or args[i - 1] != "--profile")]
    out, bad = [], 0
    for it in items:
        src, kind = fetch(it)
        m = metrics(src, kind)
        f = verdict(m, prof, src)
        bad += bool(f)
        out.append({"item": it, "profile": prof, **m, "fails": f})
        if "--json" not in args:
            print(("PASS " if not f else "FAIL ") + f"{it}: {m['words']} words, {m['minutes']} min, grade {m['fk_grade']}, "
                  f"mean sentence {m['mean_sentence']}" + ("" if not f else " | " + "; ".join(f)))
    if "--json" in args:
        print(json.dumps(out, indent=1))
    return 1 if bad else 0


def cmd_site(args):
    root = Path(args[0])
    depth = int(args[args.index("--group-depth") + 1]) if "--group-depth" in args else 1
    pages = {}
    for p in sorted(root.rglob("*.html")):
        rel = str(p.relative_to(root))
        if re.search(r" \d+\.html$|^_|/_", rel):
            continue
        grp = "home" if rel == "index.html" else "/".join(rel.replace(".html", "").split("/")[:depth])
        pages[rel] = dict(metrics(p.read_text(errors="ignore"), "html"), group=grp)
    keys = ["words", "minutes", "mean_sentence", "over25_pct", "fk_grade", "long_paragraphs", "big_tables"]
    agg = {}
    for g in sorted({v["group"] for v in pages.values()}):
        ps = [v for v in pages.values() if v["group"] == g]
        agg[g] = {"pages": len(ps), **{k: round(sum(p[k] for p in ps) / len(ps), 1) if k not in ("long_paragraphs", "big_tables")
                                       else sum(p[k] for p in ps) for k in keys}}
    if "--json" in args:
        Path(args[args.index("--json") + 1]).write_text(json.dumps({"pages": pages, "groups": agg}, indent=1))
    before = json.loads(Path(args[args.index("--compare") + 1]).read_text())["groups"] if "--compare" in args else {}
    print("group".ljust(22) + "".join(k.rjust(15) for k in ["pages"] + keys))
    for g, v in agg.items():
        print(g[:21].ljust(22) + "".join((f"{before[g][k]}>{v[k]}" if g in before and k in before[g] else str(v[k])).rjust(15)
                                         for k in ["pages"] + keys))
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("score", "site"):
        print(__doc__); sys.exit(2)
    sys.exit(cmd_score(a[1:]) if a[0] == "score" else cmd_site(a[1:]))
