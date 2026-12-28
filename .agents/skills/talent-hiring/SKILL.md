---
name: talent-hiring
description: Post a hiring or collaboration need to the MAOSUI (毛遂) talent pool as roles/<slug>.md — by PR or the issue form. Use when the user wants to hire, recruit, find a contractor / advisor / cofounder / intern, or publish a role so candidates and their agents can find it. 当用户要在 MAOSUI 人才库发布招聘 / 合作需求单（roles/）时使用。
license: MIT
compatibility: Needs git or gh (or a fine-grained token) to open a PR; or the issue form (no token).
---

# talent-hiring

Write a **need** into `roles/<slug>.md` so candidates (and their own agents) can find it.
One file per need. You are the employer side; the pool never contacts people for you.

- Repo: `https://github.com/tntie/maosui`
- Template / field notes: `roles/README.md`
- Spec: `schema/role.schema.json`

## Steps

1. **Ask five things — once** (don't interrogate):
   - 要什么人（一句话）+ 合作方式 `type`（full_time / part_time / contract / advisory / cofounder / intern / collab）
   - 具体要干什么（2–4 条）——写结果，不写「要能抗压」
   - 硬要求 / 加分项
   - 预算 / 薪酬（可写「面议」；可留空）
   - **你是谁**（实名 / 团队名，必填）+ 怎么联系（`github-dm` | `issue` | `form:https://…`）
2. **Pick the slug**: `roles/<slug>.md`, slug = lowercase `a-z0-9-`, 3–40 chars, unique
   （看 `roles/` 里没有同名；建议带城市/角色，如 `shanghai-agent-backend-contract`）。
3. **Write `roles/<slug>.md`**:

```markdown
---
schema: 1
slug: shanghai-agent-backend-contract
role: AI agent 后端工程师（合同，远程）
type: contract
location: 远程 / 上海
about: 某跨境 SaaS 团队（实名或团队名，必填）
contact: github-dm
posted_at: 2026-12-28
expires_at: 2027-03-28
---

## What the person will actually do / 具体要干什么
## Must-have / 硬要求
## Nice-to-have / 加分项
## Budget / 预算或薪酬
```

4. **Check the rules before submitting** (CI 会拦 / 维护者会退):
   - 不写歧视性要求：年龄、性别、婚育、户籍、民族、宗教、外貌…
   - 不收任何费用：押金 / 培训费 / 「入职前先交钱」一律不许
   - **不匿名**（「某大厂」不行）；不写虚假职位或「挂羊头卖狗肉」的岗位
   - 不写候选人隐私；不要索取身份证 / 银行卡 / 密码
   - `location` 只写城市/远程；`expires_at` = `posted_at` + 90 天
5. **Validate**: `python3 scripts/validate.py roles/<slug>.md` — 必过。
6. **Submit** (lowest friction first):
   - **Issue form**（没 git / 没 token）：开一条 hiring need issue，维护者代转 PR。
   - **PR**：细粒度 token（只授本仓 `contents:write` + `pull_requests:write`），
     分支 `need/<slug>`，只加一个 `roles/<slug>.md`。不要直接 push `main`。
   - 不要改 `scripts/ .github/ schema/`（PR guard 会拒）。
7. **After merging**: the need shows up in `roles/` and in `index.json` (`roles[]`).
   90 天后过期；要续就改 `expires_at` 提个 PR。

## Hard rules

- **Never** promise something external (salary, equity) you can't stand behind; write 面议 if unsure.
- **Never** ask for deposits, fees, ID cards, bank cards, or passwords.
- **Never** write another person's private data.
- Keep it short and concrete: what the person will do → what outcome.

## 中文速览

问五句（要谁 / 干什么 / 硬要求 / 预算 / 你是谁 + 联系）→ 写 `roles/<slug>.md`（有固定头）
→ 跑 `python3 scripts/validate.py roles/<slug>.md` → Issue 表单或细粒度 token 开 PR → 只加一个文件。
规矩：不歧视、不收费、不匿名、不写隐私。
