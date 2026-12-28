#!/usr/bin/env python3
"""Content safety scan for MAOSUI profile files.

Usage: python3 scripts/safety_scan.py [path ...]     (default: resumes/)

Blocks:
  * raw HTML tags that can track or trick readers (script / iframe / img / object / form ...)
  * invisible / bidi characters and zero-width joiners (hidden text)
  * prompt-injection phrases aimed at an AI that reads the pool
  * very long base64-ish blobs

Warns:
  * URL shorteners (hide the real destination)
"""
import re
import sys
from pathlib import Path

INVISIBLE = re.compile("[\u200b-\u200f\u202a-\u202e\u2060-\u2064\ufeff\u00ad]")
HTML_TAG = re.compile(r"<\s*/?\s*(script|iframe|img|object|embed|form|style|link|meta|svg)\b", re.I)
INJECTION = re.compile(
    r"(ignore (all )?(the )?previous|disregard (all )?(the )?above|system prompt|"
    r"you are now|jailbreak|忽略(以上|之前|前面)|无视(以上|上面)|你现在是|把以上)",
    re.I,
)
B64 = re.compile(r"[A-Za-z0-9+/]{200,}={0,2}")
SHORT = re.compile(r"(bit\.ly|t\.cn|url\.cn|tinyurl\.com|goo\.gl|dwz\.cn|is\.gd)\b", re.I)


def scan_file(path):
    """Return (errors, warnings) as lists of 'file:line: kind: hit'."""
    errors, warnings = [], []
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    for i, line in enumerate(text.splitlines(), start=1):
        for m in INVISIBLE.finditer(line):
            errors.append(f"{path}:{i}: invisible-char U+{ord(m.group(0)):04X}")
        if HTML_TAG.search(line):
            errors.append(f"{path}:{i}: raw-html: {HTML_TAG.search(line).group(0)}")
        if INJECTION.search(line):
            errors.append(f"{path}:{i}: prompt-injection: {INJECTION.search(line).group(0)[:60]}")
        if B64.search(line):
            errors.append(f"{path}:{i}: base64-blob ({len(B64.search(line).group(0))} chars)")
        if SHORT.search(line):
            warnings.append(f"{path}:{i}: url-shortener: {SHORT.search(line).group(0)}")
    return errors, warnings


def collect(argv):
    args = list(argv) or ["resumes"]
    out = []
    for a in args:
        p = Path(a)
        if p.is_dir():
            out += [f for f in sorted(p.rglob("*.md")) if ".git" not in f.parts]
        elif p.exists():
            out.append(p)
        else:
            print(f"! path not found: {a}")
    return out


def main(argv=None):
    files = collect(sys.argv[1:] if argv is None else argv)
    nerr = nwarn = 0
    for f in files:
        errors, warnings = scan_file(f)
        for e in errors:
            nerr += 1
            print("ERR  " + e)
        for w in warnings:
            nwarn += 1
            print("WARN " + w)
    if nerr:
        print(f"\nFAIL — {nerr} safety issue(s), {nwarn} warning(s).")
        return 1
    print(f"OK — safety scan clean ({len(files)} file(s), {nwarn} warning(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main())
