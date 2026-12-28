#!/usr/bin/env python3
"""PR scope guard for MAOSUI.

Runs in CI on pull requests (env: BASE_SHA, PR_AUTHOR).
Rules:
  * a contributor PR may only touch ONE candidate folder: resumes/<city>-<NNNN>/
  * a contributor PR may not touch scripts/ .github/ schema/ (those are maintainer-only)
  * maintainer PRs (PR_AUTHOR == repo owner) are not restricted
"""
import os
import re
import subprocess
import sys

PROFILE = re.compile(r"^resumes/([a-z]{3,20}-\d{4,5})/")
ALLOW_TOP = ("resumes/", "roles/")
OWNER = "tntie"


def changed(base):
    out = subprocess.run(["git", "diff", "--name-only", f"{base}...HEAD"],
                         capture_output=True, text=True).stdout
    return [l.strip() for l in out.splitlines() if l.strip()]


def main():
    author = os.environ.get("PR_AUTHOR", "")
    base = os.environ.get("BASE_SHA", "")
    if author == OWNER:
        print(f"maintainer PR ({author}) — scope guard skipped")
        return 0
    if not base:
        print("BASE_SHA not set — skip guard")
        return 0

    files = changed(base)
    areas, bad = set(), []
    for f in files:
        m = PROFILE.match(f)
        if m:
            areas.add(m.group(1))
            continue
        if f.startswith(("scripts/", ".github/", "schema/")):
            bad.append(f"{f} (maintainer-only path)")
        elif f.startswith("roles/"):
            areas.add("roles")
        elif f in ("INDEX.md", "resumes/INDEX.md"):
            continue  # generated
        else:
            bad.append(f)

    rc = 0
    if bad:
        rc = 1
        print("ERR — these files are outside what a contributor PR may change:")
        for b in bad[:20]:
            print("  -", b)
    if len(areas) > 1:
        rc = 1
        print(f"ERR — one PR may touch ONE folder only, got: {sorted(areas)}")
    if rc == 0:
        print(f"scope OK: {sorted(areas) or ['(no profile change)']}")
    return rc


if __name__ == "__main__":
    sys.exit(main())
