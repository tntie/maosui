#!/usr/bin/env python3
"""Build the unified MAOSUI index.

Reads resumes/<handle>.md (profiles) and resumes/<handle>/projects/*.md
(project cards) and writes:

  index.json   — unified machine index: profiles + oss + projects + links
  INDEX.md     — human-readable table of everyone

Usage:
  python3 scripts/build_index.py            # write index.json + INDEX.md
  python3 scripts/build_index.py --dry-run  # report only (for PR jobs)
"""
import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from frontmatter import load  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RAW = "https://raw.githubusercontent.com/tntie/maosui/main/"
PROFILE_FIELDS = [
    "handle", "name", "headline", "tracks", "stage", "education", "status", "open_to",
    "location", "cities", "remote", "years", "skills", "languages", "availability", "verified",
    "updated_at", "expires_at", "links",
]
PROJECT_FIELDS = ["slug", "title", "kind", "role", "year", "summary", "links"]
ROLE_FIELDS = ["slug", "role", "type", "location", "about", "posted_at", "expires_at"]


def _plain(v):
    return v.isoformat() if isinstance(v, dt.date) else v


def _profile_cards():
    """Yield (card_path, folder) for every candidate.

    Layout: resumes/<city>-<NNNN>/README.md (+ projects/*.md). Legacy flat files
    (resumes/<handle>.md) are still picked up.
    """
    res = ROOT / "resumes"
    for d in sorted(x for x in res.iterdir() if x.is_dir() and not x.name.startswith(("_", "."))):
        card = d / "README.md"
        if card.exists():
            yield card, d
    for f in sorted(res.glob("*.md")):
        if f.name != "INDEX.md":
            yield f, res / f.stem


def build():
    profiles, oss, projects, links = [], [], [], []

    for p, folder in _profile_cards():
        fm, _body = load(p)
        if not isinstance(fm, dict):
            continue
        row = {k: _plain(fm[k]) for k in PROFILE_FIELDS if k in fm}
        rel = f"resumes/{folder.name}/{p.name}" if p.name == "README.md" else f"resumes/{p.name}"
        row["profile_url"] = f"{RAW}{rel}"
        row["profile_path"] = rel

        handle = fm.get("handle", folder.name)
        # project cards
        proj_dir = folder / "projects"
        proj_slugs = []
        for pp in sorted(proj_dir.glob("*.md")) if proj_dir.exists() else []:
            pfm, _ = load(pp)
            if not isinstance(pfm, dict):
                continue
            proj = {"handle": handle}
            proj.update({k: _plain(pfm[k]) for k in PROJECT_FIELDS if k in pfm})
            proj["project_url"] = f"{RAW}resumes/{folder.name}/projects/{pp.name}"
            projects.append(proj)
            proj_slugs.append(pfm.get("slug", pp.stem))
            for k, v in (pfm.get("links") or {}).items():
                links.append({"handle": handle, "type": f"project:{k}", "url": v})

        # open-source participation
        for e in fm.get("oss") or []:
            if not isinstance(e, dict):
                continue
            entry = {"handle": handle, **{k: e[k] for k in ("repo", "role", "what", "url", "proof") if k in e}}
            oss.append(entry)
            links.append({"handle": handle, "type": "oss", "url": e.get("url")})

        # profile links
        for k, v in (fm.get("links") or {}).items():
            links.append({"handle": handle, "type": k, "url": v})

        row["oss_count"] = len(fm.get("oss") or [])
        row["project_count"] = len(proj_slugs)
        profiles.append(row)

    roles = []
    for rf in sorted((ROOT / "roles").glob("*.md")):
        if rf.name == "README.md":
            continue
        rfm, _ = load(rf)
        if isinstance(rfm, dict):
            row = {k: _plain(rfm[k]) for k in ROLE_FIELDS if k in rfm}
            row["role_url"] = f"{RAW}roles/{rf.name}"
            roles.append(row)

    profiles.sort(key=lambda r: r.get("updated_at", ""), reverse=True)
    return {
        "schema": 1,
        "generated_by": "scripts/build_index.py",
        "generated_at": dt.date.today().isoformat(),
        "counts": {"profiles": len(profiles), "oss": len(oss), "projects": len(projects),
                   "links": len(links), "roles": len(roles)},
        "profiles": profiles,
        "oss": oss,
        "projects": projects,
        "links": links,
        "roles": roles,
    }


def render_markdown(idx):
    rows = ["# INDEX — 所有人 / everyone", "",
            f"{idx['counts']['profiles']} profiles · {idx['counts']['oss']} open-source records · "
            f"{idx['counts']['projects']} project cards", "",
            "| handle | headline | tracks | stage | skills | oss | updated |",
            "|:---|:---|:---|:---|:---|--:|:---|"]
    for p in idx["profiles"]:
        if p.get("status") == "closed":
            continue
        stg = p.get("stage", "") or "—"
        if stg == "student":
            stg = "🎓 student"
        rows.append("| [{}]({}) | {} | {} | {} | {} | {} | {} |".format(
            p.get("handle", ""), p.get("profile_path", f"resumes/{p.get('handle','')}.md"), p.get("headline", ""),
            ", ".join(p.get("tracks", []) or []), stg,
            ", ".join(p.get("skills", [])[:6] or []), p.get("oss_count", 0),
            p.get("updated_at", "")))
    rows += ["", "> 本文件由 `scripts/build_index.py` 生成，请勿手改。",
             "> Generated by `scripts/build_index.py` — do not edit by hand.", ""]
    return "\n".join(rows)


def render_snapshot(idx):
    """Single-file markdown of every live profile — for upload into a platform knowledge base."""
    out = [
        "# MAOSUI snapshot — 毛遂 AI 人才自荐库",
        "",
        f"generated_at: {idx['generated_at']} · profiles: {idx['counts']['profiles']} · "
        f"oss: {idx['counts']['oss']} · projects: {idx['counts']['projects']}",
        "Source: https://github.com/tntie/maosui · "
        "llms.txt: https://raw.githubusercontent.com/tntie/maosui/main/llms.txt",
        "",
        "> Upload this file into a platform knowledge base to make the pool searchable there.",
        "> 把这份文件上传到平台的「知识库」，平台里的智能体就能搜到这些人。",
        "",
    ]
    for p, _folder in _profile_cards():
        fm, body = load(p)
        if not isinstance(fm, dict) or fm.get("status") == "closed":
            continue
        out.append(f"## {fm.get('handle')} — {fm.get('headline', '')}")
        out.append("")
        meta = []
        for k in ("tracks", "skills", "open_to", "languages"):
            if fm.get(k):
                meta.append(f"{k}: " + ", ".join(str(x) for x in fm[k]))
        for k in ("stage", "education", "location", "availability", "updated_at"):
            if fm.get(k):
                meta.append(f"{k}: {fm[k]}")
        if meta:
            out.append(" · ".join(meta))
            out.append("")
        out.append(body.strip())
        for o in fm.get("oss") or []:
            if isinstance(o, dict):
                out.append(f"- oss: {o.get('repo')} ({o.get('role')}) — {o.get('what')} — {o.get('url')}")
        # contacts stay in the profile file only — not in the batch snapshot
        out.append("")
    return "\n".join(out)


def main(argv):
    idx = build()
    if "--dry-run" in argv:
        print("dry-run:", idx["counts"])
        return 0
    (ROOT / "index.json").write_text(json.dumps(idx, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (ROOT / "INDEX.md").write_text(render_markdown(idx), encoding="utf-8")
    (ROOT / "resumes" / "INDEX.md").write_text(render_markdown(idx), encoding="utf-8")
    (ROOT / "maosui.md").write_text(render_snapshot(idx), encoding="utf-8")
    print("wrote index.json + INDEX.md + resumes/INDEX.md + maosui.md:", idx["counts"])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
