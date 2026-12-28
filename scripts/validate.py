#!/usr/bin/env python3
"""Validate MAOSUI profile files.

Usage: python3 scripts/validate.py [path ...]      (default: resumes/)

Checks: frontmatter schema (schema/resume.schema.json), naming, dates,
fixed body sections, length, and a PII scan.
Exit code 1 on any error.
"""
import datetime as dt
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from frontmatter import load, targets  # noqa: E402
from pii_scan import scan_file  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
HANDLE_RE = re.compile(r"^[a-z0-9][a-z0-9-]{2,23}$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
URL_RE = re.compile(r"^https://")
CONTACT_RE = re.compile(r"^(?:github-dm|issue|form:https://.+)$")

REQUIRED = [
    "schema", "handle", "headline", "status", "open_to", "location", "remote",
    "skills", "links", "contact", "updated_at", "expires_at",
]
STATUS = {"open", "collab-only", "closed"}
OPEN_TO = {"full_time", "contract", "advisory", "cofounder", "intern", "collab"}
VERIFIED = {"self", "github", "vouched"}
LANGUAGES = {"zh", "en", "ja", "ko", "fr", "de", "es", "ru", "other"}
ALLOWED_KEYS = set(REQUIRED) | {"name", "years", "stack", "languages", "availability", "comp", "verified"}

# body sections: any of the pair counts as that section
SECTIONS = {
    "what i do": ("what i do", "我在做什么"),
    "work": ("work", "作品", "selected work"),
    "looking for": ("looking for", "我想找什么"),
    "not for me": ("not for me", "我不接什么", "我不做什么"),
}

VOCAB = []
_v = ROOT / "schema" / "skills.txt"
if _v.exists():
    VOCAB = [l.strip() for l in _v.read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]


def _date(v):
    # YAML turns 2026-12-28 into a datetime.date, not a string — accept both.
    if isinstance(v, dt.date) and not isinstance(v, dt.datetime):
        return v
    if not isinstance(v, str) or not DATE_RE.match(v):
        return None
    try:
        return dt.date.fromisoformat(v)
    except ValueError:
        return None


def validate(path):
    errors, warnings = [], []
    p = Path(path)
    text = p.read_text(encoding="utf-8")
    fm, body = load(p)

    if fm is None:
        return ["no YAML frontmatter (file must start with --- ... ---)"], warnings

    missing = [k for k in REQUIRED if k not in fm]
    if missing:
        errors.append("missing fields: " + ", ".join(missing))
    extra = sorted(set(fm) - ALLOWED_KEYS)
    if extra:
        errors.append("unknown fields: " + ", ".join(extra))

    if fm.get("schema") != 1:
        errors.append("schema must be 1")

    handle = fm.get("handle")
    if not isinstance(handle, str) or not HANDLE_RE.match(handle):
        errors.append("handle must match ^[a-z0-9][a-z0-9-]{2,23}$")
    elif handle != p.stem:
        errors.append(f"handle ({handle}) must equal the file name ({p.stem})")

    if fm.get("status") not in STATUS:
        errors.append(f"status must be one of {sorted(STATUS)}")

    ot = fm.get("open_to")
    if not isinstance(ot, list) or not ot or set(ot) - OPEN_TO:
        errors.append(f"open_to must be a non-empty list of {sorted(OPEN_TO)}")

    if not isinstance(fm.get("headline"), str) or len(fm.get("headline", "")) > 80:
        errors.append("headline must be a string <= 80 chars")

    if not isinstance(fm.get("location"), str) or len(fm.get("location", "")) > 60:
        errors.append("location must be a string <= 60 chars (city/region only)")

    if not isinstance(fm.get("remote"), bool):
        errors.append("remote must be true/false")

    if "years" in fm and not isinstance(fm["years"], int):
        errors.append("years must be an integer")

    skills = fm.get("skills")
    if not isinstance(skills, list) or not (3 <= len(skills) <= 10):
        errors.append("skills must be a list of 3-10 strings")
    else:
        if len(set(skills)) != len(skills):
            errors.append("skills contains duplicates")
        if VOCAB:
            unknown = [s for s in skills if s not in VOCAB]
            if unknown:
                warnings.append("skills not in schema/skills.txt: " + ", ".join(map(str, unknown)))

    links = fm.get("links")
    if not isinstance(links, dict) or not links:
        errors.append("links must be a mapping with at least one entry")
    else:
        for k, v in links.items():
            if not isinstance(v, str) or not URL_RE.match(v):
                errors.append(f"links.{k} must be an https:// URL")

    contact = fm.get("contact")
    if not isinstance(contact, str) or not CONTACT_RE.match(contact):
        errors.append("contact must be github-dm | issue | form:https://...")

    if "verified" in fm and fm["verified"] not in VERIFIED:
        errors.append(f"verified must be one of {sorted(VERIFIED)}")

    if "languages" in fm:
        lg = fm["languages"]
        if not isinstance(lg, list) or set(lg) - LANGUAGES:
            errors.append(f"languages must be a list of {sorted(LANGUAGES)}")

    upd, exp = _date(fm.get("updated_at")), _date(fm.get("expires_at"))
    if not upd:
        errors.append("updated_at must be YYYY-MM-DD")
    if not exp:
        errors.append("expires_at must be YYYY-MM-DD")
    if upd and exp:
        if exp < upd:
            errors.append("expires_at is earlier than updated_at")
        elif (exp - upd).days != 90:
            warnings.append(f"expires_at should be updated_at + 90 days (got +{(exp - upd).days})")

    # ---- body ----
    headings = [h.strip().lower() for h in re.findall(r"^##\s+(.+)$", body, flags=re.M)]
    found = 0
    for name, needles in SECTIONS.items():
        if any(any(n in h for n in needles) for h in headings):
            found += 1
        else:
            warnings.append(f"body section missing: {name} (see examples/sample-resume.md)")
    if found < 2:
        errors.append("body must use the 4 standard sections (see examples/sample-resume.md)")
    if len(body.strip()) > 4000:
        errors.append(f"body too long: {len(body.strip())} chars (max 4000)")

    # ---- PII ----
    for kind, line_no, matched in scan_file(p):
        errors.append(f"PII hit ({kind}) line {line_no}: {matched}")

    return errors, warnings


def main(argv=None):
    files = targets(sys.argv[1:] if argv is None else argv)
    if not files:
        print("OK — no profile files to validate")
        return 0
    bad = 0
    for f in files:
        errors, warnings = validate(f)
        for w in warnings:
            print(f"WARN {f}: {w}")
        if errors:
            bad += 1
            for e in errors:
                print(f"ERR  {f}: {e}")
        else:
            print(f"OK   {f}")
    print(f"\n{len(files) - bad}/{len(files)} file(s) valid")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
