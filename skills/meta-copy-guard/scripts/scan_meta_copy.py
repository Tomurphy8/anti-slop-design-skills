#!/usr/bin/env python3
"""Find meta-copy in UI source: sentences about the system or its virtues, written
to no one. Scans string literals and JSX/HTML text in .tsx .jsx .ts .js .html .md
files. Prints file:line, family, and the text. Exit 1 when anything is found.

usage: scan_meta_copy.py PATH [PATH ...]   (files or directories)
"""
import os, re, sys

FAMILIES = [
    ("rule-echo / unprompted denial",
     r"\b(never by|not for sale|never (sold|paid|fabricated|bought|faked)|no (fake|fabricated|paid|sponsored|hidden|tricks|gimmicks|manipulation)|we (never|do not|don'?t|won'?t|will never)|without (bias|favou?r|favou?ritism)|placement is|pay[- ]to[- ](play|win|rank))\b"),
    ("virtue caption / self-certification",
     r"\b(honest(ly)?|transparen(cy|tly)|unbiased|impartial|integrity|trustworthy|you can trust|credib(le|ility) is|not claimed|on purpose|no (bet|agenda|spin))\b"),
    ("process narration",
     r"\b(is (read|ranked|sorted|computed|derived|fetched|pulled|sourced|calculated) (live )?(from|by|off)|server[- ]side|client[- ]side|under the hood|by design|straight from|pulled straight|directly from (the )?(chain|feed|api|source)|deepest (on-chain )?venue|live from the)\b"),
    ("stage direction",
     r"^\s*(this (panel|page|section|view|tab|card|column) (shows|lets|displays|lists)|here you can|below you can|use this (panel|page) to)\b"),
    ("rationale leak",
     r"\b(designed to|built (for|to)|we believe|our (mission|goal|philosophy)|so (that )?you can trust|to keep (it|things) (honest|fair|clean))\b"),
]
CLASS_TELLS = re.compile(r"class(Name)?=[\"'][^\"']*\b(honest|trust|note-to|rationale|why-this|integrity)\b", re.I)
CODE_TEXT = re.compile(r"color-mix\(|var\(--|\b(bg|border|text|from|via|to|hover|rounded|px|py|gap|flex|grid|inline|items|justify)-[a-z0-9\[\]]", re.I)
STRING = re.compile(r"\"((?:[^\"\\]|\\.){12,240})\"|'((?:[^'\\]|\\.){12,240})'|`((?:[^`\\]|\\.){12,240})`")
JSX_TEXT = re.compile(r">\s*([^<>{}]{12,240}?)\s*<")
EXTS = {".tsx", ".jsx", ".ts", ".js", ".html", ".md", ".mdx", ".css"}
# All-caps eyebrows, kickers and labels are a default of generated pages. Use sentence case.
CAPS_TELL = re.compile(r"text-transform\s*:\s*uppercase|class(Name)?=[\"'{`][^\"'`]*\buppercase\b|\buppercase\b[^\"'`]*[\"'`]\s*;?\s*$", re.I)
SKIP_DIRS = {"node_modules", ".git", ".next", "dist", "build", "out", "coverage"}
SKIP_LINE = re.compile(r"^\s*(//|/\*|\*|import |export )|aria-label=|className=|data-[a-z-]+=|href=|src=|\.(css|svg|png)\b")

def texts(line):
    for m in STRING.finditer(line):
        yield next(g for g in m.groups() if g)
    for m in JSX_TEXT.finditer(line):
        yield m.group(1)

def scan_file(path):
    hits = []
    try:
        lines = open(path, encoding="utf-8", errors="ignore").read().splitlines()
    except OSError:
        return hits
    for n, line in enumerate(lines, 1):
        if CLASS_TELLS.search(line):
            hits.append((path, n, "class name tell", line.strip()[:160]))
        if CAPS_TELL.search(line):
            hits.append((path, n, "all-caps eyebrow (use sentence case)", line.strip()[:160]))
        if SKIP_LINE.search(line) and "class" not in line.lower():
            continue
        for text in texts(line):
            if CODE_TEXT.search(text):
                continue
            for family, pattern in FAMILIES:
                if re.search(pattern, text, re.I):
                    hits.append((path, n, family, text.strip()[:160]))
                    break
    return hits

def walk(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p
            continue
        for root, dirs, files in os.walk(p):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for f in files:
                if os.path.splitext(f)[1] in EXTS:
                    yield os.path.join(root, f)

if __name__ == "__main__":
    targets = sys.argv[1:] or ["."]
    found = [h for f in walk(targets) for h in scan_file(f)]
    for path, n, family, text in found:
        print(f"{path}:{n}  [{family}]  {text}")
    print(f"\n{len(found)} candidate(s). Apply the three tests before cutting: opposite, subject, action.")
    sys.exit(1 if found else 0)
