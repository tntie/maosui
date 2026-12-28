# How to put yourself in

[简体中文](CONTRIBUTING.md) · [繁體中文](CONTRIBUTING.zh-TW.md) · [English](CONTRIBUTING.en.md)

Three ways, pick the lowest friction:

| Way | What you need | Notes |
|:---|:---|:---|
| **A · Let your agent do it** (recommended) | a GitHub account | Tell your agent: *"use `talent-profile` to submit my profile to maosui"* — it asks three questions, scans your repos, writes the files, validates, opens a PR |
| **B · Open a PR** | git | add `resumes/<city>-<NNNN>/README.md` → PR (template below) |
| **C · Fill a form** | nothing | [open a Submit a resume issue](https://github.com/tntie/maosui/issues/new?template=submit-resume.yml); a maintainer turns it into a PR |

Review: CI runs the schema check + a PII scan; a human merges within **48 hours**.

---

## Folder and number: one folder per person

```
resumes/
  shanghai-0001/README.md       ← your profile card (required, exactly one per person)
  shanghai-0001/projects/*.md   ← project cards (optional, indexed)
  shanghai-0001/…               ← anything else you like (images, notes, …)
  INDEX.md                    ← generated index (do not edit)
  _template/                  ← blank template, copy this
```

- **Folder name = `<city>-<NNNN>`**: lowercase pinyin of your permanent city (`shanghai` / `hongkong` / `beijing`…) + `-` + 4–5 digit number.
  In the card write `cities: [shanghai, hongkong]` (the first one is the folder prefix); `handle` stays globally unique.
  Numbers are per city — 9999 per city is plenty.
- **Get a number**: `python3 scripts/next_id.py shanghai` prints the next free folder name (e.g. `shanghai-0002`).
  A collision fails CI; a maintainer renumbers your folder (content untouched).
- **One card**: `resumes/<your-folder>/README.md` is the profile card. `projects/*.md` are project cards
  (indexed). Everything else is yours (not validated, but still PII-scanned).
- Don't touch other people's folders; don't split one person into two folders.

---

## Template

Copy [`examples/shanghai-0001/README.md`](examples/shanghai-0001/README.md) and edit. Key points:

```markdown
---
schema: 1
handle: your-handle        # lowercase a-z 0-9 -, 3–24 chars; must equal the file name
name: your-nickname        # nickname recommended, no legal name needed (optional)
headline: one line, <= 80 chars
tracks: [design, creative]  # engineering | design | creative | fde | research | product | data | ops | growth | finance
stage: mid                 # student | graduate | early | mid | senior
education: Some University, Visual Design, 2028   # optional; students fill this
status: open               # open | collab-only | closed
open_to: [full_time, contract]   # full_time | part_time | contract | advisory | cofounder | intern | collab
location: Shanghai / remote       # city or region only
remote: true
years: 7
skills: [agent, llm-app, backend, evals]   # 3–10, see schema/skills.txt
oss:                       # open-source record (optional): repo / role / one line / link
  - repo: owner/name
    role: contributor      # author | maintainer | contributor | docs | triage
    what: fixed a streaming timeout bug
    url: https://github.com/owner/name
    proof: https://github.com/owner/name/pull/123   # optional, the hardest evidence
links:                     # at least one https link you can stand behind
  github: https://github.com/you
  portfolio: https://…     # design / creative: your portfolio
contacts:                  # optional: public web contacts only, one line per channel (see POLICY.md)
  email: you@example.com
  xiaohongshu: "@your_id"
  wechat: [your_wechat_id]  # several accounts on one channel -> a list
updated_at: 2026-12-28
expires_at: 2027-03-28     # = updated_at + 90 days
---
```

Four fixed body sections (either language; `## What I do / 我在做什么` is clearest):

1. **What I do / 我在做什么**
2. **Work / 作品（可核）** — links and numbers
3. **Looking for / 我想找什么**
4. **Not for me / 我不接什么**

More projects? add a **project card** at `resumes/<city>-<NNNN>/projects/<slug>.md`
(frontmatter per `schema/project.schema.json`):

```markdown
---
schema: 1
slug: my-project          # = file name
title: Project name
kind: oss                 # oss | product | research | design | creative | writing | hackathon | study
role: author              # author | maintainer | contributor | designer | lead | member
year: 2025
summary: one line on what you did
links:
  repo: https://github.com/you/project
  demo: https://…
---
## Problem / 问题
## What I did / 我做了什么
## Evidence / 可核证据
## Result / 结果
```

Not only code: a design piece is `kind: design`, an animation `kind: creative`, an article
`kind: writing`, coursework `kind: study`. Everything is merged by CI into one `index.json`
(`profiles` / `oss` / `projects` / `links`) — humans read `INDEX.md`.

## What you must not write (CI rejects it)

- phone number, ID / passport number, home address, bank card
- email / WeChat / QQ belong in `contacts:` only (anywhere else → rejected)
- former-employer secrets, unpublished client names, other people's private data
- PDF resume attachments (host the PDF yourself and put the link in `links`)
- discriminatory wording ("under 35 only", "male only", …)

Need a contact channel? Put it in `contacts:` — **public web contacts only**: email / WeChat /
Xiaohongshu / WeChat Official Account / Weibo / X / Facebook / WhatsApp / Telegram / Zhihu /
Bilibili / LinkedIn / website / form. Whitelist and examples: [POLICY.md](POLICY.md) §2.
Nothing there = default to a GitHub DM to your `handle`.
**Never a phone number** (WhatsApp goes as a `https://wa.me/…` link, work number only).

## Check before you submit

```bash
python3 scripts/validate.py resumes/<city>-<NNNN>/README.md
python3 scripts/pii_scan.py resumes/<city>-<NNNN>/README.md
```

Both must be OK.

## Afterwards

- After **90 days** a profile goes `stale` (still in the repo, just filtered out of the index by default).
  To stay visible: bump `updated_at` / `expires_at` in a PR.
- To leave: PR your file's deletion, or [open a revoke issue](https://github.com/tntie/maosui/issues/new?template=revoke.yml) — done within 24h.
  ⚠️ git history and forks **cannot be guaranteed to be recalled** — hence rule one:
  **only write what you are happy to make permanently public** (see [PRIVACY.md](PRIVACY.md)).
