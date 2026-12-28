#!/usr/bin/env python3
"""PII scan for MAOSUI profile files.

Usage: python3 scripts/pii_scan.py [path ...]     (default: resumes/)

A hit is a hard block — except for values that the candidate declared on purpose in
the frontmatter `contacts:` list (see POLICY.md):

  * an email  matchess an `email` contact value
  * a phone    matches a `whatsapp` contact value (wa.me links are public by definition)
  * 微信/QQ     match a `wechat` / `wechat_mp` contact value

Phone numbers, ID numbers, home addresses and bank cards are never allowed anywhere else.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from frontmatter import split  # noqa: E402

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

# kinds whose hits may be excused by a declared contact of the matching type
ALLOWABLE = {"email": "email", "phone": "phone", "wechat": "wechat", "qq": "wechat"}


def allowlists_from(text):
    """Build {'email': [...], 'phone': [...], 'wechat': [...]} from the contacts: field."""
    a = {"email": [], "phone": [], "wechat": []}
    fm, _ = split(text)
    if not isinstance(fm, dict):
        return a
    contacts = fm.get("contacts")
    pairs = []
    if isinstance(contacts, dict):                      # current shape: type -> value | [values]
        for t, v in contacts.items():
            for val in (v if isinstance(v, list) else [v]):
                pairs.append((str(t), str(val)))
    elif isinstance(contacts, list):                    # legacy shape: [{type, value}]
        for c in contacts:
            if isinstance(c, dict):
                pairs.append((str(c.get("type", "")), str(c.get("value", ""))))
    for t, v in pairs:
        if not v:
            continue
        if t == "email":
            a["email"].append(v)
        elif t == "whatsapp":
            a["phone"].append(v)
        elif t in ("wechat", "wechat_mp"):
            a["wechat"].append(v)
    return a


def scan_text(text, allow=None):
    """Yield (kind, line_no, matched_text) for every hit not excused by `allow`."""
    allow = allow or {"email": [], "phone": [], "wechat": []}
    for i, line in enumerate(text.splitlines(), start=1):
        for name, rx in COMPILED:
            for m in rx.finditer(line):
                hit = m.group(0)
                bucket = ALLOWABLE.get(name)
                if bucket and any(hit in v or v in hit for v in allow.get(bucket, [])):
                    continue
                yield name, i, hit


def scan_file(path):
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    return list(scan_text(text, allowlists_from(text)))


def _collect(argv):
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
    files = _collect(sys.argv[1:] if argv is None else argv)
    hits = 0
    for f in files:
        for kind, line_no, matched in scan_file(f):
            hits += 1
            print(f"{f}:{line_no}: {kind}: {matched}")
    if hits:
        print(f"\nFAIL — {hits} PII hit(s). Remove them: only public signals declared in "
              f"`contacts:` are allowed.")
        return 1
    print(f"OK — PII scan clean ({len(files)} file(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main())
