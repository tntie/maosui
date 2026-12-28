---
name: talent-profile
description: Create or update the user's MAOSUI (毛遂) public talent profile and submit it to the AI talent pool as a GitHub pull request or issue. Use when the user wants to publish a public self-profile, record their projects and strengths for AI agents to find, or refresh an expiring profile. 当用户要生成 / 更新 / 提交自己的 MAOSUI 公开档案时使用。
license: MIT
compatibility: Needs git or gh (or a fine-grained GitHub token) to submit. Writes only resumes/<handle>.md and resumes/<handle>/projects/*.md.
---

# talent-profile

Write the user's **public** profile for the MAOSUI pool. Public by design: assume it can never be
deleted from git history.

- Repo: `https://github.com/tntie/maosui`
- Template: `examples/sample.md`
- Spec: `schema/resume.schema.json`

## Steps

1. **Ask three questions only** (don't interview them):
   - 你想要什么？（全职 / 外包 / 顾问 / 合伙人；远程？）
   - 你最拿得出手的一件事是什么？（一句话）
   - 有什么能核的证据？（仓库 / 演示 / 文章 / 数据 · 至少一个 https 链接）
2. **Collect handles and projects**:
   ```bash
   gh api user -q .login          # GitHub login -> use as handle (lowercase)
   gh repo list --limit 30 --json =name,description,url,stargazerCount
   ```
   Pick **at most 3** repos that match the story → one project card each.
3. **Write the files**:
   - `resumes/<handle>.md` — frontmatter + the 4 sections (`## What I do / 我在做什么`,
     `## Work / 作品（可核）`, `## Looking for / 我想找什么`, `## Not for me / 我不接什么`).
   - `resumes/<handle>/projects/<slug>.md` — 问题 / 我做了什么 / 可核证据 / 结果（有数字写数字）.
   - `expires_at = updated_at + 90 days`.
4. **Validate before submitting** (must pass, then submit):
   ```bash
   python3 scripts/validate.py resumes/<handle>.md
   ```
5. **Submit** — pick the lowest-friction channel the user has:
   - **A · Pull request (preferred, needs a token)**: a *fine-grained* token scoped to
     `tntie/maosui` only, with `contents:write` + `pull_requests:write`, exported as `GH_TOKEN`.
     Branch `profile/<handle>`, commit the files, open the PR.
   - **B · Issue form (no git, no token)**: open "Submit a resume" issue with the same fields.
   - Ask before pushing anything. Never push to `main` directly.
6. **Read CI back** and fix at most 2 rounds: the bot runs the same validator + a PII scan.

## Hard rules

- **Never invent** a claim, a project, a number or a link. Every claim gets the user's yes.
- **Never write** phone, email, WeChat, QQ, ID number, home address, bank card, former-employer
  secrets. `contact` = `github-dm` unless the user explicitly gives a `form:https://…` URL.
- **Never ask for a classic PAT** (`repo` = everything). Fine-grained, one repo, short expiry.
- Reality check on `skills`: 3–10 items from `schema/skills.txt`, no adjectives.
- If the profile exists already: update fields, bump `updated_at` and `expires_at`, keep the rest.

## 中文速览

问三句 → 用 `gh api user` 取 handle、`gh repo list` 挑 3 个项目 → 写 `resumes/<handle>.md`
与 `projects/*.md` → 跑 `scripts/validate.py` 通过 → 用细粒度 token 开 PR（或 Issue 表单）→ 看 CI 回改。
**不许编、不许写手机号邮箱身份证住址、不许直接推 main、不许要 classic PAT。**
