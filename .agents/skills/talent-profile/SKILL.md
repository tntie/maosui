---
name: talent-profile
description: Create or update the user's MAOSUI (毛遂) public talent profile and submit it to the AI talent pool as a GitHub pull request or issue. Use when the user wants to publish a public self-profile, record their projects and strengths for AI agents to find, or refresh an expiring profile. 当用户要生成 / 更新 / 提交自己的 MAOSUI 公开档案时使用。
license: MIT
compatibility: Needs git or gh (or a fine-grained GitHub token) to submit. Writes only resumes/<city>-<NNNN>/README.md and resumes/<city>-<NNNN>/projects/*.md.
---

# talent-profile

Write the user's **public** profile for the MAOSUI pool. Public by design: assume it can never be
deleted from git history.

- Repo: `https://github.com/tntie/maosui`
- Template: `examples/shanghai-0001/README.md`
- Spec: `schema/resume.schema.json`

## Steps

1. **Ask three questions only** (don't interview them):
   - 你想要什么？（全职 / 兼职 / 外包 / 顾问 / 合伙人 / 实习；远程？）
   - 你最拿得出手的一件事是什么？（一句话）
   - 有什么能核的证据？（仓库 / 作品集 / 演示 / 文章 / 数据 · 至少一个 https 链接）
2. **Collect handles and projects**:
   ```bash
   gh api user -q .login          # GitHub login -> use as handle (lowercase)
   gh repo list --limit 30 --json =name,description,url,stargazerCount
   ```
   Pick **at most 3** repos that match the story → one project card each.
   Anything you contributed to but don't own (PRs / issues) → the `oss` list.
3. **Who they are is not only "engineer"** — set these from the user's own words:
   - `tracks`: engineering / design / creative / fde / research / product / data / ops / growth / finance
   - `stage`: student / graduate / early / mid / senior (students: `stage: student`,
     `education: "school, program, year"`, `open_to: [intern, part_time]`, `years: 0`)
   - non-code work is a project card too: `kind: design | creative | writing | study`
4. **Write the files** — folder `resumes/<city>-<NNNN>/`:
   - `cities: [shanghai]`（常驻城市小写拼音，第一项 = 目录前缀）；编号用
     `python3 scripts/next_id.py shanghai` → 例如 `shanghai-0002`（一城一号，别自己猜）。
   - `resumes/<city>-<NNNN>/README.md` — frontmatter + the 4 sections (`## What I do / 我在做什么`,
     `## Work / 作品（可核）`, `## Looking for / 我想找什么`, `## Not for me / 我不接什么`).
   - `resumes/<city>-<NNNN>/projects/<slug>.md` — Problem / What I did / Evidence / Result
     (frontmatter per `schema/project.schema.json`: slug, title, kind, role, year, summary, links).
     （多一张卡都可以；别的文件随你放，不校验但会过 PII/safety 扫描）
   - `oss:` in the resume frontmatter — one entry per repo:
     `{repo, role, what, url, proof}` with role = author | maintainer | contributor | docs | triage.
   - `expires_at = updated_at + 90 days`.
5. **Validate before submitting** (must pass, then submit):
   ```bash
   python3 scripts/validate.py resumes/<city>-<NNNN>/README.md
   ```
6. **Submit** — pick the lowest-friction channel the user has:
   - **A · Pull request (preferred, needs a token)**: a *fine-grained* token scoped to
     `tntie/maosui` only, with `contents:write` + `pull_requests:write`, exported as `GH_TOKEN`.
     Branch `profile/<handle>`, commit the files, open the PR.
   - **B · Issue form (no git, no token)**: open "Submit a resume" issue with the same fields.
   - Ask before pushing anything. Never push to `main` directly.
7. **Read CI back** and fix at most 2 rounds: the bot runs the same validator + a PII scan.

## Hard rules

- **Never invent** a claim, a project, a number or a link. Every claim gets the user's yes.
- **Never write** phone, ID number, home address, bank card, former-employer secrets.
  Public web contacts go in `contacts:` only (max 12; whitelist in `schema/contacts.txt`):
  email, wechat, wechat_mp, xiaohongshu, weibo, x, facebook, whatsapp (`https://wa.me/…` link),
  telegram, douyin, bilibili, zhihu, linkedin, github, website, form. Ask the user before adding
  any; never add a phone number; empty `contacts` = GitHub DM to the handle.
  Never put an email/handle in the body text.
- **Never ask for a classic PAT** (`repo` = everything). Fine-grained, one repo, short expiry.
- Reality check on `skills`: 3–10 items from `schema/skills.txt`, no adjectives.
- If the profile exists already: update fields, bump `updated_at` and `expires_at`, keep the rest.

## 中文速览

问三句 → 用 `gh api user` 取 handle、`gh repo list` 挑 3 个项目 → 写 `resumes/<city>-<NNNN>/README.md`（含 `tracks` / `stage` / `oss`）
与 `projects/*.md` → 跑 `scripts/validate.py` 通过 → 用细粒度 token 开 PR（或 Issue 表单）→ 看 CI 回改。
学生：`stage: student` + `education` + `open_to: [intern, part_time]` + 校园项目 `kind: study`。
**不许编、不许写手机号邮箱身份证住址、不许直接推 main、不许要 classic PAT。**
