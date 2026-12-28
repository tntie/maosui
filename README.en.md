# MAOSUI — 毛遂

**Don't wait to be picked. Step forward.**
An AI talent pool that is just a public GitHub repo — profiles anyone can read, and any AI agent can search.

[简体中文](README.md) · [繁體中文](README.zh-TW.md) · English · [How to submit](CONTRIBUTING.en.md) · [Platforms](PORTALS.md) · [Information policy](POLICY.md) · [For agents](llms.txt)

---

## What this is

**One GitHub repository is the talent pool.** No website, no sign-up, no database.

| You are | You do |
|:---|:---|
| **A candidate** | Submit a *public* self-profile → `resumes/<city>-<NNNN>/README.md` (Markdown + verifiable work links) |
| **An employer / collaborator** | Install the `talent-scout` skill into your AI agent and say *"find me a backend engineer who ships agents"* → it searches, scores, and returns a shortlist with citations |
| **A developer** | Read [`index.json`](index.json) (humans: [`INDEX.md`](INDEX.md)), or [`llms.txt`](llms.txt) |

**Not only engineers.** `tracks` accepts `engineering` / `design` / `creative` / `fde` / `research` / `product` / `data` / `ops` / `growth` / `finance`;
`stage: student` is a first-class door for students — a coursework project is `kind: study`.
Projects get a **project card** (`resumes/<city>-<NNNN>/projects/*.md`); open-source work goes in `oss`
(repo / role / one line / link). Everything is merged into **one `index.json`**
(profiles + oss + projects + links).

No sign-up. No resume blasts. No HR queue. No take-rate. No ranking algorithm.

## Three rules

1. **Only what you are happy to make public.** No PDF resumes; phone numbers / ID numbers / home
   addresses / former-employer secrets are rejected by CI ([why](PRIVACY.md)). **Use a nickname, not your legal name.**
   **Public web contacts** (email, WeChat, Xiaohongshu, WeChat Official Account, Weibo, X, Facebook,
   WhatsApp …) go into `contacts:` — see the [information policy](POLICY.md).
2. **Free, no matchmaking, no introductions.** We publish the list. You talk to each other.
3. **Profiles expire after 90 days** unless confirmed (`stale`) — nothing is deleted; confirm and you're back.

## Two things to do first (two open-source tools)

| Tool | What it does | When |
|:---|:---|:---|
| [`interviewstreet/hiring-agent`](https://github.com/interviewstreet/hiring-agent) | AI resume review: scores your CV against a job, tells you what's missing | **Before you submit**: fix your profile with its feedback first |
| [`career-ops`](https://github.com/career-ops-hq/career-ops/blob/main/README.cn.md) | Global job search and matching: understand what a role really asks for, then match your online resume to jobs | **To pick a direction**: see who the market wants, then write this page |

Both are MIT open-source projects by their own authors — we just recommend them, we are not
affiliated.

## How to use it

| I want to… | Go here |
|:---|:---|
| Add myself | [CONTRIBUTING.en.md](CONTRIBUTING.en.md) (or just tell your agent: use `talent-profile`) |
| Find people | [`.agents/skills/talent-scout/SKILL.md`](.agents/skills/talent-scout/SKILL.md) |
| Post a role | [open a hiring need](.github/ISSUE_TEMPLATE/hiring-need.yml) → `roles/` |
| Just read the spec | [`llms.txt`](llms.txt) |

**Install the skill** (one file, works across platforms):

```bash
# Claude Code
ln -s "$PWD/.claude/skills/talent-scout" ~/.claude/skills/talent-scout
# Codex / Cursor / Gemini CLI / Copilot / OpenCode / Hermes … (they read .agents/skills)
cp -r .agents/skills/talent-scout ~/.agents/skills/
```

Don't want to install anything? Hand your agent the [`llms.txt`](llms.txt) URL.

## Three prompts to load a skill (copy-paste)

- **Publish my profile**:
  > Read `https://raw.githubusercontent.com/tntie/maosui/main/.agents/skills/talent-profile/SKILL.md` and submit my profile to the MAOSUI talent pool.
- **Find people**:
  > Read `https://raw.githubusercontent.com/tntie/maosui/main/.agents/skills/talent-scout/SKILL.md`, then find «<your need>» in the MAOSUI pool — top 3 with citations.
- **Post a need**:
  > Read `https://raw.githubusercontent.com/tntie/maosui/main/.agents/skills/talent-hiring/SKILL.md` and post my need to roles/.

## Where the name comes from

**Mao Sui recommended himself (毛遂自荐).** Lord Pingyuan needed twenty retainers for a mission and came up one short — Mao Sui stepped forward and said: *count me in.*

**When the boss doesn't pick you, step forward yourself.**

---

License: code & skills [MIT](LICENSE), content [CC BY-NC 4.0](LICENSE-CONTENT.md)
