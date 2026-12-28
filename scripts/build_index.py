#!/usr/bin/env python3
"""Build resumes/index.json from resumes/*.md frontmatter.

Usage:
  python3 scripts/build_index.py            # write resumes/index.json
  python3 scripts/build_index.py --dry-run  # validate + report only
"""
import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from frontmatter import load  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RAW = "https://raw.githubusercontent.com/tntie/maosui/main/"
FIELDS = [
    "handle", "headline", "status", "open_to", "location", "remote", "years",
    "skills", "languages", "availability", "verified", "updated_at", "expires_at",
]


def build():
    rows = []
    for p in sorted((ROOT / "resumes").glob("*.md")):
        fm, _body = load(p)
        if not isinstance(fm, dict):
            continue
        row = {k: (v.isoformat() if isinstance(v, dt.date) else v)
               for k, v in ((k, fm[k]) for k in FIELDS if k in fm)}
        row["profile_url"] = f"{RAW}resumes/{p.name}"
        rows.append(row)
    rows.sort(key=lambda r: r.get("updated_at", ""), reverse=True)
    return {
        "schema": 1,
        "generated_by": "scripts/build_index.py",
        "count": len(rows),
        "profiles": rows,
    }


def main(argv):
    idx = build()
    if "--dry-run" in argv:
        print(f"dry-run: {idx['count']} live profile(s)")
        return 0
    out = ROOT / "resumes" / "index.json"
    out.write_text(json.dumps(idx, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {out} ({idx['count']} profile(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
