#!/usr/bin/env python3
"""Print the next free candidate folder for a city.

Usage: python3 scripts/next_id.py <city>
   e.g. python3 scripts/next_id.py shanghai  ->  shanghai-0002

Folder convention: resumes/<city>-<NNNN>/  (city = lowercase pinyin, NNNN = 4–5 digits)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIR_RE = re.compile(r"^([a-z]{3,20})-(\d{4,5})$")


def cities():
    res = ROOT / "resumes"
    out = set()
    if res.is_dir():
        for d in res.iterdir():
            m = DIR_RE.match(d.name) if d.is_dir() else None
            if m:
                out.add(m.group(1))
    return sorted(out)


def next_id(city):
    city = city.strip().lower()
    nums = []
    res = ROOT / "resumes"
    if res.is_dir():
        for d in res.iterdir():
            m = DIR_RE.match(d.name) if d.is_dir() else None
            if m and m.group(1) == city:
                nums.append(int(m.group(2)))
    return f"{city}-{(max(nums) + 1) if nums else 1:04d}"


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: python3 scripts/next_id.py <city>   (city = lowercase pinyin, e.g. shanghai)")
        print("cities in use: " + (", ".join(cities()) or "(none)"))
        sys.exit(2)
    print(next_id(sys.argv[1]))
    sys.exit(0)
