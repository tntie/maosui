#!/usr/bin/env python3
"""Print the next free candidate number (for resumes/NNNN-<handle>/).

Usage: python3 scripts/next_id.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIR_RE = re.compile(r"^(\d{4,5})-")


def next_id():
    nums = []
    res = ROOT / "resumes"
    if res.is_dir():
        for d in res.iterdir():
            if d.is_dir():
                m = DIR_RE.match(d.name)
                if m:
                    nums.append(int(m.group(1)))
    return f"{(max(nums) + 1) if nums else 1:04d}"


if __name__ == "__main__":
    print(next_id())
    sys.exit(0)
