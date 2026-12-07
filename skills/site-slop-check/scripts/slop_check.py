#!/usr/bin/env python3
"""Find the patterns that make a web page look machine-made. Quotes the page word for word and gives one fix for each.

  python3 slop_check.py https://example.com            # a live page
  python3 slop_check.py build/index.html --json        # a local HTML file
  python3 slop_check.py https://example.com --top 3    # the three findings to fix first

Standard library only. It sends GET requests to the page and its own stylesheets, runs no page script, writes no file and
sends nothing anywhere else. A page that draws its text with JavaScript gives few words: save the rendered HTML and scan
that file.

Every finding is a prompt to look again. No study links these patterns to trust or sales, and people use each of them too.
"""
import argparse
import collections
import html
import json
import re
import sys
import unicodedata
import urllib.parse
import urllib.request
from html.parser import HTMLParser

SKIP = {"script", "style", "noscript", "template", "svg", "head", "iframe", "select", "textarea"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
BLOCK = {"p", "div", "section", "article", "li", "ul", "ol", "h1", "h2", "h3", "h4", "h5", "h6", "header", "footer", "main", "nav",
         "a", "button", "td", "th", "tr", "dt", "dd", "figcaption", "blockquote", "summary", "label", "form", "table"}
HEADS = {"h1", "h2", "h3"}
ACRONYM = re.compile(r"^[A-Z0-9&/+.-]{1,5}$")

META = [
    ("denies something nobody said", r"\b(never by|not for sale|no (fake|hidden|paid|tricks|gimmicks|spin|fluff|bs)\b|we (never|won'?t|will never) (sell|share|spam)|without the (fluff|hype|noise))"),
    ("praises itself", r"\b(honest(ly)?|transparen(t|cy|tly)|trustworthy|you can trust|built on trust|with integrity|unbiased)\b"),
    ("explains the page or its design", r"^(this (page|section|panel|tab|card) (shows|lets|displays|lists)|here you can|below you('ll| will| can))|\b(on purpose|we believe|our (mission|philosophy) is)\b"),
]
WORDS = ("seamless seamlessly robust leverage leveraging unlock unleash empower empowering elevate supercharge effortless "
         "effortlessly cutting-edge next-generation next-gen state-of-the-art revolutionize revolutionary game-changing "
         "game-changer transformative holistic streamline reimagine reimagined reimagining harness world-class best-in-class "
         "frictionless turbocharge paradigm delve tapestry").split()
VOCAB = re.compile(r"(?<![\w-])(" + "|".join(sorted(map(re.escape, WORDS), key=len, reverse=True)) + r")(?![\w-])", re.I)
NEGATE = re.compile(r"\b(?:it'?s|this is|we'?re|that'?s|is|are) (?:not|n't) (?:just |only |about )?[^.?!]{2,60}[.,;:]? ?(?:it'?s|this is|we'?re|that'?s|but)\b|"
                    r"\b(?:isn'?t|aren'?t) (?:just |only )?[^.?!]{2,60}[.,;:] ?(?:it'?s|they'?re|but)\b|\bnot just [^.?!]{2,50}, (?:but|it'?s)\b|"
                    r"\bno [\w -]{2,25}[.,] ?no [\w -]{2,25}[.,] ?(?:just|only|no)\b", re.I)
VAGUE_CTA = re.compile(r"^(get started|learn more|discover more|explore|explore more|find out more|start now|start your journey)\W*$", re.I)


class Page(HTMLParser):
    """Text blocks in reading order: tag, class names on the block and its near parents, the text, and where it sits."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.blocks, self.css, self.links, self.title = [], [], [], [], ""
        self._buf, self._raw = None, None

    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}
        if tag == "link" and "stylesheet" in a.get("rel", "").lower() and a.get("href"):
            self.links.append(a["href"])
        if tag in ("style", "title"):
            self._raw = (tag, [])
        if tag in VOID:
            if tag == "br" and self._buf:
                self._buf["text"].append(" ")
            return
        hidden = "hidden" in a or a.get("aria-hidden") == "true" or bool(re.search(r"display\s*:\s*none", a.get("style", "")))
        scope = " ".join(f"[{k}]" for k in a if k.startswith("data-"))      # Astro and Vue limit a rule with a data attribute
        self.stack.append({"tag": tag, "cls": f"{a.get('class', '')} {scope}", "style": a.get("style", ""), "hidden": hidden})
        if tag in BLOCK:
            self._flush()

    def handle_endtag(self, tag):
        if self._raw and tag == self._raw[0]:
            text = "".join(self._raw[1])
            if tag == "style":
                self.css.append(text)
            elif not self.title:
                self.title = text.strip()
            self._raw = None
        if tag in BLOCK:
            self._flush()
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i]["tag"] == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        if self._raw:
            self._raw[1].append(data)
            return
        if any(s["tag"] in SKIP or s["hidden"] for s in self.stack) or not data.strip():
            if self._buf and data:
                self._buf["text"].append(" ")
            return
        if self._buf is None:
            tags = [s["tag"] for s in self.stack]
            self._buf = {"tag": next((t for t in reversed(tags) if t in BLOCK), "div"), "tags": tags, "text": [],
                         "cls": " ".join(s["cls"] for s in self.stack[-3:]), "all": " ".join(s["cls"] for s in self.stack), "style": " ".join(s["style"] for s in self.stack[-4:])}
        else:                                               # an inline child: keep its classes (a coloured word in a headline)
            self._buf["cls"] += " " + (self.stack[-1]["cls"] if self.stack else "")
        self._buf["text"].append(data)

    def _flush(self):
        if self._buf:
            t = plain("".join(self._buf["text"]))
            if t:
                self._buf["text"] = t
                self.blocks.append(self._buf)
        self._buf = None

    def close(self):
        super().close()
        self._flush()


def css_rules(css, prop):
    """[(class on the element, every class the selector needs, value)] for one property, in source order."""
    out = []
    for sel, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        m = re.search(r"(?:^|[;\s-])" + prop + r"\s*:\s*([\w-]+)", body, re.I)
        if m:
            for part in sel.split(","):
                name = lambda t: [re.sub(r"\\(.)", r"\1", c) for c in re.findall(r"\.((?:[\w-]|\\.)+)", t)]
                scope = re.findall(r"\[data-[\w-]+\]", part)
                own = name(re.split(r"[\s>+~]+", part.strip())[-1])
                if own and ":" not in re.sub(r"\\.", "", part):
                    out.append((own[-1], frozenset(name(part) + scope), m.group(1).lower()))
    return out


def css_value(b, rules):
    """The value that wins for a block: most classes in the selector, then the later rule. A simple cascade."""
    near, every = set(b["cls"].split()), set(b["all"].split()) | set(b["cls"].split())
    hits = [(len(need), i, v) for i, (own, need, v) in enumerate(rules) if own in near and need <= every]
    return max(hits)[2] if hits else ""


def plain(t):
    """Page text with every invisible character removed: it is printed in a terminal and read by agents."""
    t = re.sub(r"\s+", " ", unicodedata.normalize("NFC", t))        # one line, whatever line break the page used
    return "".join(c for c in t if unicodedata.category(c) not in ("Cc", "Cf", "Cs", "Co", "Cn", "Zl", "Zp")
                   and not 0xFE00 <= ord(c) <= 0xFE0F and not 0xE0100 <= ord(c) <= 0xE01EF).strip()


def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()


def finding(key, title, quotes, why, fix, weight, count=None):
    title, quotes = plain(title), list(dict.fromkeys(plain(q) for q in quotes))
    return {"key": key, "title": title, "count": count or len(quotes), "quotes": [q[:180] for q in quotes[:6]], "why": why, "fix": fix,
            "weight": weight}


def scan(source, css=""):
    """Findings for one page, most important first. Pure function: no network, no files."""
    page = Page()
    page.feed(source)
    page.close()
    css = css + "\n" + "\n".join(page.css)
    case = [("uppercase", frozenset(["uppercase"]), "uppercase")] + css_rules(css, "text-transform")
    clip = [("bg-clip-text", frozenset(["bg-clip-text"]), "text")] + css_rules(css, "background-clip")
    body = [b for b in page.blocks if not {"nav", "footer"} & set(b["tags"])]
    out = []

    def is_caps(b):
        t = b["text"]
        words = [w for w in re.findall(r"[A-Za-z][\w&'-]*", t)]
        if not words or re.search(r"[A-Z]+-?\d{2,}|^\W*\d[\d,.%]*\W*$", t) or len(t) > 48 or len(words) > 7 or b["tag"] in ("h1", "a", "button"):
            return False
        literal = t == t.upper() and any(len(w) > 3 and not ACRONYM.match(w) or len(w) > 5 for w in words)
        by_css = css_value(b, case) == "uppercase" or "uppercase" in b["style"].lower()
        return literal or (by_css and any(len(w) > 3 for w in words))

    caps = [b["text"].upper() for b in body if is_caps(b)]
    if len(set(caps)) >= 2:
        out.append(finding("caps_labels", "All-caps labels above sections", caps,
                           "A small capital label over every section is a default of generated pages, and capitals are slower to scan.",
                           "Delete the label when the heading says the same thing. Set the ones you keep in sentence case.", 8, len(set(caps))))

    h1 = next((i for i, b in enumerate(body) if b["tag"] == "h1"), None)
    if h1:
        above = body[h1 - 1]
        if len(above["text"].split()) <= 8 and above["tag"] not in ("a", "button", "li") and \
                not re.search(r"(?i)\d{2,}|licen[cs]|regulated|certified|backed by|trusted by|acquired", above["text"]):
            out.append(finding("badge", "A badge above the headline", [above["text"]],
                               "It takes the first reading spot on the page and names a category, so the reader learns nothing to act on.",
                               "Remove it, or use the spot for one fact a buyer cares about: a number, a customer or a date.", 6))
        if css_value(body[h1], clip) == "text":
            out.append(finding("gradient", "Gradient text in the headline", [body[h1]["text"]],
                               "Gradient headline text is one of the most common defaults of generated pages.",
                               "Use one solid colour.", 4))

    pairs = []
    for b in body:
        if b["tag"] in HEADS:
            s = [x for x in re.split(r"(?<=[.!?])\s+", b["text"]) if x]
            if len(s) in (2, 3) and all(x[-1] in ".!" and len(x.split()) <= 6 for x in s):
                pairs.append(b["text"])
    if pairs:
        out.append(finding("pair_headline", "Headline made of short matching sentences", pairs,
                           "The rhythm carries the line, and the reader still does not know what they get.",
                           "Say what the buyer can do now, with the object named. One sentence.", 9))

    seen, reps = collections.defaultdict(list), []
    for i, b in enumerate(body):
        n = norm(b["text"])
        if b["tag"] in ("p", "li", "h2", "h3") and 6 <= len(n.split()) <= 60 and not re.search(r"[$€£]?\d[\d,.]{2,}", b["text"]):
            seen[n].append((i, b["text"]))
    for rows in seen.values():
        if len(rows) == 2 and rows[1][0] - rows[0][0] > 6:          # 3 or more copies are usually a moving strip
            reps.append(rows[0][1])
    if reps:
        out.append(finding("repeat", "The same line twice on one page", reps, "The reader scrolls further and learns nothing new.",
                           "Keep the stronger place and delete the other.", 5))

    meta = []
    for b in body:
        for s in re.split(r"(?<=[.!?])\s+", b["text"]):
            if len(s) <= 220 and not re.search(r"\d", s) and any(re.search(p, s.strip(), re.I) for _, p in META):
                meta.append(s)
    if meta:
        out.append(finding("meta_copy", "Lines about the page or the company's own virtue", meta,
                           "Nobody would write the opposite, so the line carries no information.",
                           "Cut it, or replace it with the fact behind it: a number, a name, a date or a limit.", 7))

    neg = [m.group(0) if len(b["text"]) > 180 else b["text"] for b in body for m in [NEGATE.search(b["text"])] if m]
    if neg:
        out.append(finding("negation", "\"It's not X, it's Y\"", neg, "The most discussed sentence shape in machine-written text.",
                           "Delete the first half. Keep the claim.", 7))

    words = [(m.group(1).lower(), b["text"]) for b in body for m in VOCAB.finditer(b["text"])]
    if len({w for w, _ in words}) >= 2 or len(words) >= 3:
        top = ", ".join(f"{w} ({n})" if n > 1 else w for w, n in collections.Counter(w for w, _ in words).most_common(6))
        out.append(finding("vocabulary", f"Stock words: {top}", [t for _, t in words], "Any company could use these words, so they do not set you apart.",
                           "Replace each one with what the product does, in the words a customer uses.", 6, len(words)))

    dash = [b["text"] for b in body if "\u2014" in b["text"]]       # the shorter dash is normal in British and Nordic text
    if len(dash) >= 3:
        out.append(finding("dashes", "Long dashes across the page", dash, "Readers now take a page full of them as a sign of generated text.",
                           "Use a full stop or a comma.", 4))

    cta = [b["text"] for b in body if b["tag"] in ("a", "button") and VAGUE_CTA.match(b["text"])]
    if cta:
        out.append(finding("vague_cta", "Buttons that do not say what happens", cta, "The reader cannot tell what the click gives.",
                           "Name the result: \"Book a 20-minute demo\", \"See the API docs\".", 3, len(cta)))

    out.sort(key=lambda f: (-f["weight"], -f["count"]))
    return {"title": plain(html.unescape(page.title)), "h1": plain(body[h1]["text"]) if h1 is not None else "",
            "words": sum(len(b["text"].split()) for b in body), "findings": out}


class Redirects(urllib.request.HTTPRedirectHandler):
    """Follow a redirect to http or https only. With a host set, follow it on that host only (stylesheets)."""

    def __init__(self, host=None):
        self.host = host

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        u = urllib.parse.urlparse(newurl)
        if u.scheme not in ("http", "https") or (self.host and u.netloc != self.host):
            raise ValueError(f"redirect to another place refused: {plain(newurl)[:120]}")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def get(url, limit=3_000_000, host=None):
    if urllib.parse.urlparse(url).scheme not in ("http", "https"):
        raise ValueError("only http and https addresses")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; site-slop-check)"})
    with urllib.request.build_opener(Redirects(host)).open(req, timeout=20) as r:
        return r.read(limit).decode(r.headers.get_content_charset() or "utf-8", "replace"), r.geturl()


def scan_url(url, fetch=get):
    """Fetch the page and up to 8 of its own stylesheets, then scan. fetch(url) returns (text, final address)."""
    source, final = fetch(url)
    page = Page()
    page.feed(source)
    host, css = urllib.parse.urlparse(final).netloc, []
    for href in page.links[:8]:
        u = urllib.parse.urljoin(final, href)
        if urllib.parse.urlparse(u).netloc == host:
            try:
                css.append((get(u, host=host) if fetch is get else fetch(u))[0])
            except Exception:
                pass                                       # a missing stylesheet only hides some capital labels
    return {"url": final, **scan(source, "\n".join(css))}


def show(r, top=None):
    print(f"{plain(r.get('url') or 'file')}\nHeadline: {r['h1'] or 'none found'}\n{r['words']} words, {len(r['findings'])} kinds of finding\n")
    if r["words"] < 80:
        print("NOTE: few words in the HTML. The page may draw its text with JavaScript. Save the rendered HTML and scan that file.\n")
    for i, f in enumerate(r["findings"][:top], 1):
        print(f"{i}. {f['title']} ({f['count']})")
        for q in f["quotes"][:4]:
            print(f"   \"{q}\"")
        print(f"   Why: {f['why']}\n   Fix: {f['fix']}\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("target", help="a web address or a local .html file")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--top", type=int)
    a = ap.parse_args()
    if re.match(r"https?://", a.target):
        r = scan_url(a.target)
    else:
        with open(a.target, encoding="utf-8", errors="replace") as f:
            r = scan(f.read())
    if a.json:
        r["findings"] = r["findings"][:a.top]
        print(json.dumps(r, indent=1, ensure_ascii=False))
    else:
        show(r, a.top)


if __name__ == "__main__":
    sys.exit(main())
