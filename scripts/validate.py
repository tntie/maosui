#!/usr/bin/env python3
"""Validate MAOSUI files: profiles (resumes/<city>-<NNNN>/README.md) and project
cards (resumes/<city>-<NNNN>/projects/<slug>.md).

Usage: python3 scripts/validate.py [path ...]      (default: resumes/)

Checks: frontmatter schema (schema/*.schema.json), naming, dates, fixed body
sections, length, and a PII scan. Exit code 1 on any error.
"""
import datetime as dt
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from frontmatter import load  # noqa: E402
from pii_scan import scan_file  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
HANDLE_RE = re.compile(r"^[a-z0-9][a-z0-9-]{2,23}$")
DIR_RE = re.compile(r"^([a-z]{3,20})-(\d{4,5})$")
CITY_RE = re.compile(r"^[a-z]{3,20}$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
URL_RE = re.compile(r"^https://")
GH_URL_RE = re.compile(r"^https://github\.com/")
CONTACT_RE = re.compile(r"^(?:github-dm|issue|form:https://.+)$")
EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
REPO_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]{1,39}$")

REQUIRED = [
    "schema", "handle", "headline", "status", "open_to", "location", "remote",
    "skills", "links", "updated_at", "expires_at",
]
STATUS = {"open", "collab-only", "closed"}
OPEN_TO = {"full_time", "part_time", "contract", "advisory", "cofounder", "intern", "collab"}
VERIFIED = {"self", "github", "vouched"}
LANGUAGES = {"zh", "en", "ja", "ko", "fr", "de", "es", "ru", "other"}
TRACKS = {"engineering", "design", "creative", "fde", "research", "product", "data", "ops", "growth", "finance", "other"}
STAGE = {"student", "graduate", "early", "mid", "senior"}
OSS_ROLE = {"author", "maintainer", "contributor", "docs", "triage"}
ALLOWED_KEYS = set(REQUIRED) | {
    "name", "years", "stack", "languages", "availability", "comp", "verified",
    "tracks", "stage", "education", "oss", "contacts", "cities",
}

PROJECT_REQUIRED = ["schema", "slug", "title", "kind"]
PROJECT_ALLOWED = {"schema", "slug", "title", "kind", "role", "year", "summary", "links"}
KINDS = {"oss", "product", "research", "design", "creative", "writing", "hackathon", "study"}
PROJECT_ROLE = {"author", "maintainer", "contributor", "designer", "lead", "member"}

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

CONTACT_TYPES = []
_c = ROOT / "schema" / "contacts.txt"
if _c.exists():
    CONTACT_TYPES = [l.split("#")[0].strip() for l in _c.read_text(encoding="utf-8").splitlines()]
    CONTACT_TYPES = [c for c in CONTACT_TYPES if c]


def _validate_contacts(contacts, errors):
    if not isinstance(contacts, dict):
        errors.append("contacts must be a mapping: type -> value (or a list of values)")
        return
    total = 0
    for t, v in contacts.items():
        if CONTACT_TYPES and t not in CONTACT_TYPES:
            errors.append(f"contacts.{t} is not an allowed type (see schema/contacts.txt)")
            continue
        vals = v if isinstance(v, list) else [v]
        if isinstance(v, list):
            if not v or not all(isinstance(x, str) and 1 <= len(x) <= 200 for x in v):
                errors.append(f"contacts.{t} must be a string or a list of strings")
                continue
        elif not isinstance(v, str) or not (1 <= len(v) <= 200):
            errors.append(f"contacts.{t} must be a string (1-200 chars)")
            continue
        total += len(vals)
        for val in vals:
            if t == "email" and not EMAIL_RE.match(val):
                errors.append(f"contacts.{t}: {val!r} does not look like an email")
            if t == "whatsapp" and not re.match(r"^https://(wa\.me|api\.whatsapp\.com|wa\.link)/", val):
                errors.append(f"contacts.{t} must be a https://wa.me/... link")
            if t == "form" and not URL_RE.match(val):
                errors.append(f"contacts.{t} must be an https:// URL")
    if total > 12:
        errors.append(f"contacts has {total} values (max 12)")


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


def _validate_oss(oss, errors):
    if not isinstance(oss, list) or len(oss) > 12:
        errors.append("oss must be a list of <= 12 entries")
        return
    for i, e in enumerate(oss):
        tag = f"oss[{i}]"
        if not isinstance(e, dict):
            errors.append(f"{tag} must be a mapping")
            continue
        miss = [k for k in ("repo", "role", "what", "url") if k not in e]
        if miss:
            errors.append(f"{tag} missing: " + ", ".join(miss))
            continue
        extra = set(e) - {"repo", "role", "what", "url", "proof"}
        if extra:
            errors.append(f"{tag} unknown keys: " + ", ".join(sorted(extra)))
        if not isinstance(e["repo"], str) or not REPO_RE.match(e["repo"]):
            errors.append(f"{tag}.repo must look like owner/name")
        if e["role"] not in OSS_ROLE:
            errors.append(f"{tag}.role must be one of {sorted(OSS_ROLE)}")
        if not isinstance(e["what"], str) or len(e["what"]) > 160:
            errors.append(f"{tag}.what must be a string <= 160 chars")
        if not isinstance(e["url"], str) or not GH_URL_RE.match(e["url"]):
            errors.append(f"{tag}.url must be https://github.com/...")
        if "proof" in e and (not isinstance(e["proof"], str) or not GH_URL_RE.match(e["proof"])):
            errors.append(f"{tag}.proof must be https://github.com/...")


def validate(path):
    errors, warnings = [], []
    p = Path(path)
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
    dir_match = DIR_RE.match(p.parent.name) if p.name == "README.md" else None
    if p.name == "README.md" and not dir_match:
        errors.append(f"directory must be named <city>-<NNNN> (got {p.parent.name!r})")
    if not isinstance(handle, str) or not HANDLE_RE.match(handle):
        errors.append("handle must match ^[a-z0-9][a-z0-9-]{2,23}$")

    cities = fm.get("cities")
    if cities is not None:
        if not isinstance(cities, list) or not cities or len(cities) > 4 or \
                not all(isinstance(c, str) and CITY_RE.match(c) for c in cities):
            errors.append("cities must be a list of lowercase pinyin slugs, e.g. [shanghai, hongkong]")
        elif dir_match and dir_match.group(1) not in cities:
            errors.append(f"directory city '{dir_match.group(1)}' must be one of cities: {cities}")
        elif dir_match and cities[0] != dir_match.group(1):
            warnings.append("folder uses a non-first city; the convention is cities[0]")
    elif dir_match:
        warnings.append("cities missing — add cities: [<pinyin>, ...] so the folder city is explicit")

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

    if "tracks" in fm:
        t = fm["tracks"]
        if not isinstance(t, list) or not (1 <= len(t) <= 4) or set(t) - TRACKS:
            errors.append(f"tracks must be a list of 1-4 of {sorted(TRACKS)}")

    if "stage" in fm and fm["stage"] not in STAGE:
        errors.append(f"stage must be one of {sorted(STAGE)}")

    if "education" in fm and (not isinstance(fm["education"], str) or len(fm["education"]) > 80):
        errors.append("education must be a string <= 80 chars")

    if "oss" in fm:
        _validate_oss(fm["oss"], errors)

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

    if "contact" in fm:
        errors.append("`contact:` was replaced by `contacts:` — a list of {type, value} (see POLICY.md)")
    if "contacts" in fm:
        _validate_contacts(fm["contacts"], errors)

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
            warnings.append(f"body section missing: {name} (see examples/sample.md)")
    if found < 2:
        errors.append("body must use the 4 standard sections (see examples/sample.md)")
    if len(body.strip()) > 4000:
        errors.append(f"body too long: {len(body.strip())} chars (max 4000)")

    # ---- PII ----
    for kind, line_no, matched in scan_file(p):
        errors.append(f"PII hit ({kind}) line {line_no}: {matched}")

    return errors, warnings


def validate_project(path):
    """Validate a project card: resumes/<handle>/projects/<slug>.md"""
    errors, warnings = [], []
    p = Path(path)
    fm, body = load(p)
    if fm is None:
        return ["no YAML frontmatter on project card"], warnings
    missing = [k for k in PROJECT_REQUIRED if k not in fm]
    if missing:
        errors.append("missing fields: " + ", ".join(missing))
    extra = sorted(set(fm) - PROJECT_ALLOWED)
    if extra:
        errors.append("unknown fields: " + ", ".join(extra))
    if fm.get("schema") != 1:
        errors.append("schema must be 1")
    if not isinstance(fm.get("slug"), str) or not SLUG_RE.match(fm["slug"]):
        errors.append("slug must match ^[a-z0-9][a-z0-9-]{1,39}$")
    elif fm["slug"] != p.stem:
        errors.append(f"slug ({fm['slug']}) must equal the file name ({p.stem})")
    if fm.get("kind") not in KINDS:
        errors.append(f"kind must be one of {sorted(KINDS)}")
    if "role" in fm and fm["role"] not in PROJECT_ROLE:
        errors.append(f"role must be one of {sorted(PROJECT_ROLE)}")
    if "year" in fm and not isinstance(fm["year"], int):
        errors.append("year must be an integer")
    if "summary" in fm and (not isinstance(fm["summary"], str) or len(fm["summary"]) > 160):
        errors.append("summary must be a string <= 160 chars")
    links = fm.get("links")
    if links is not None:
        if not isinstance(links, dict) or not links:
            errors.append("links must be a non-empty mapping")
        else:
            for k, v in links.items():
                if not isinstance(v, str) or not URL_RE.match(v):
                    errors.append(f"links.{k} must be an https:// URL")
    for kind, line_no, matched in scan_file(p):
        errors.append(f"PII hit ({kind}) line {line_no}: {matched}")
    return errors, warnings


ROLE_REQUIRED = ["schema", "slug", "role", "type", "about", "contact", "posted_at", "expires_at"]
ROLE_KEYS = set(ROLE_REQUIRED) | {"location"}
DISCRIM = re.compile(r"(年龄|30 ?岁|35 ?岁|性别|限男|限女|男女不限|婚育|户籍|民族|相貌)")


def validate_role(path):
    """Validate a hiring need: roles/<slug>.md"""
    errors, warnings = [], []
    p = Path(path)
    fm, body = load(p)
    if fm is None:
        return ["no YAML frontmatter"], warnings
    missing = [k for k in ROLE_REQUIRED if k not in fm]
    if missing:
        errors.append("missing fields: " + ", ".join(missing))
    extra = sorted(set(fm) - ROLE_KEYS)
    if extra:
        errors.append("unknown fields: " + ", ".join(extra))
    if fm.get("schema") != 1:
        errors.append("schema must be 1")
    if not isinstance(fm.get("slug"), str) or not SLUG_RE.match(fm["slug"]):
        errors.append("slug must match ^[a-z0-9][a-z0-9-]{1,39}$")
    elif fm["slug"] != p.stem:
        errors.append(f"slug ({fm['slug']}) must equal the file name ({p.stem})")
    if not isinstance(fm.get("role"), str) or not (1 <= len(fm.get("role", "")) <= 80):
        errors.append("role must be a string <= 80 chars")
    if fm.get("type") not in OPEN_TO:
        errors.append(f"type must be one of {sorted(OPEN_TO)}")
    about = fm.get("about")
    if not isinstance(about, str) or not (2 <= len(about) <= 120):
        errors.append("about must be a string (2-120 chars) — real name or team name")
    elif any(w in about for w in ("某大厂", "某公司", "匿名", "保密")):
        errors.append("about must not be anonymous (某大厂/某公司/匿名/保密 ...)")
    if not isinstance(fm.get("contact"), str) or not CONTACT_RE.match(fm["contact"]):
        errors.append("contact must be github-dm | issue | form:https://...")
    post, exp = _date(fm.get("posted_at")), _date(fm.get("expires_at"))
    if not post:
        errors.append("posted_at must be YYYY-MM-DD")
    if not exp:
        errors.append("expires_at must be YYYY-MM-DD")
    if post and exp:
        if exp < post:
            errors.append("expires_at is earlier than posted_at")
        elif (exp - post).days != 90:
            warnings.append(f"expires_at should be posted_at + 90 days (got +{(exp - post).days})")
    if len(re.findall(r"^##\s+", body, flags=re.M)) < 2:
        warnings.append("body should have the 4 sections (see roles/README.md)")
    if DISCRIM.search(body) or DISCRIM.search(str(about)):
        warnings.append("possible discriminatory wording — review (age/gender/marital/hukou/ethnicity)")
    for kind, line_no, matched in scan_file(p):
        errors.append(f"PII hit ({kind}) line {line_no}: {matched}")
    return errors, warnings


def collect(args):
    """Scan directories for candidate folders (<city>-<NNNN>/README.md + projects/)."""
    args = list(args) or ["resumes"]
    profs, projs = [], []
    for a in args:
        p = Path(a)
        if p.is_dir():
            for d in sorted(x for x in p.iterdir() if x.is_dir()):
                if d.name.startswith(("_", ".")):
                    continue
                card = d / "README.md"
                if card.exists():
                    profs.append(card)
                pj = d / "projects"
                if pj.is_dir():
                    projs += sorted(pj.glob("*.md"))
            # legacy flat files (resumes/<handle>.md); INDEX.md is generated, not a profile
            profs += [f for f in sorted(p.glob("*.md")) if f.name != "INDEX.md"]
            projs += sorted(p.glob("projects/*.md"))
        elif p.exists():
            (projs if p.parent.name == "projects" else profs).append(p)
        else:
            print(f"! path not found: {a}")
    return profs, projs


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv) or ["resumes", "roles"]
    role_files, rest = [], []
    for a in args:
        pa = Path(a)
        if pa.is_dir() and pa.name == "roles":
            role_files += [f for f in sorted(pa.glob("*.md")) if f.name != "README.md"]
        else:
            rest.append(a)
    profs, projs = collect(rest)
    if not profs and not projs and not role_files:
        print("OK — no files to validate")
        return 0
    bad = 0
    total = 0
    seen_dirs, seen_handles = {}, {}
    for f in profs:
        m = DIR_RE.match(f.parent.name) if f.name == "README.md" else None
        if m:
            if f.parent.name in seen_dirs:
                print(f"ERR  {f}: folder {f.parent.name} duplicated")
                bad += 1
            seen_dirs[f.parent.name] = f
            fm, _ = load(f)
            h = fm.get("handle") if isinstance(fm, dict) else None
            if h in seen_handles:
                print(f"ERR  {f}: handle {h} already used by {seen_handles[h]}")
                bad += 1
            seen_handles[h] = f
        total += 1
        errors, warnings = validate(f)
        for w in warnings:
            print(f"WARN {f}: {w}")
        if errors:
            bad += 1
            for e in errors:
                print(f"ERR  {f}: {e}")
        else:
            print(f"OK   {f}")
    for f in projs:
        total += 1
        errors, warnings = validate_project(f)
        for w in warnings:
            print(f"WARN {f}: {w}")
        if errors:
            bad += 1
            for e in errors:
                print(f"ERR  {f}: {e}")
        else:
            print(f"OK   {f}")
    for f in role_files:
        total += 1
        errors, warnings = validate_role(f)
        for w in warnings:
            print(f"WARN {f}: {w}")
        if errors:
            bad += 1
            for e in errors:
                print(f"ERR  {f}: {e}")
        else:
            print(f"OK   {f}")
    print(f"\n{total - bad}/{total} file(s) valid")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
