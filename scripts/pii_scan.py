#!/usr/bin/env python3
"""PII scan for MAOSUI profile files.

Usage: python3 scripts/pii_scan.py [path ...]     (default: resumes/)

Exit code 1 if anything matched. A hit is a hard block: profiles must be
public-by-design, so phone numbers, emails, ID numbers, addresses etc. never
belong in this repo (git history is permanent).
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from frontmatter import targets  # noqa: E402

PATTERNS = [
    ("phone", r"(?<![\d+])(?:\+?86[-\s]?)?1[3-9]\d{9}(?!\d)"),
    ("id_card", r"(?<![0-9])[1-9]\d{5}(?:19|20)\d{2}(?:0[1-9]|1[0-2])(?:0[1-9]|[12]\d|3[01])\d{3}[\dXx](?![0-9])"),
    ("email", r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    ("wechat", r"(?:微信|wechat|weixin)\s*号?\s*[:：]?\s*[A-Za-z0-9_-]{5,20}"),
    ("qq", r"(?:QQ|qq)\s*号?\s*[:：]?\s*\d{5,11}"),
    ("bank_card", r"(?<!\d)\d{16,19}(?!\d)"),
    ("address", r"(?:[\u4e00-\u9fa5]{2,10}(?:路|街|大道|巷))\s*\d+\s*号|\d+\s*号楼\s*\d*\s*单元?"),
]

COMPILED = [(name, re.compile(rx)) for name, rx in PATTERNS]


def scan_text(text):
    """Yield (kind, line_no, matched_text) for every hit."""
    for i, line in enumerate(text.splitlines(), start=1):
        for name, rx in COMPILED:
            for m in rx.finditer(line):
                yield name, i, m.group(0)


def scan_file(path):
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    return list(scan_text(text))


def main(argv=None):
    files = targets(sys.argv[1:] if argv is None else argv)
    hits = 0
    for f in files:
        for kind, line_no, matched in scan_file(f):
            hits += 1
            print(f"{f}:{line_no}: {kind}: {matched}")
    if hits:
        print(f"\nFAIL — {hits} PII hit(s). Remove them: only public-by-design facts are allowed.")
        return 1
    print(f"OK — PII scan clean ({len(files)} file(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main())
