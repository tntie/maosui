"""Shared helpers: read the YAML frontmatter of a MAOSUI profile file."""

import re
from pathlib import Path

import yaml

FM_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n?", re.S)


def split(text):
    """Return (frontmatter_dict_or_None, body)."""
    m = FM_RE.match(text)
    if not m:
        return None, text
    return yaml.safe_load(m.group(1)) or {}, text[m.end():]


def load(path):
    p = Path(path)
    return split(p.read_text(encoding="utf-8"))


def targets(argv, default_dir="resumes"):
    """Expand CLI args (files or dirs) to a list of .md files."""
    args = list(argv) or [default_dir]
    out = []
    for a in args:
        p = Path(a)
        if p.is_dir():
            out.extend(sorted(p.glob("*.md")))
        elif p.exists():
            out.append(p)
        else:
            print(f"! path not found: {a}")
    return out
