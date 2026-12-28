# roles/ — 需求单

老板 / 合作者提的需求放这里（一条一个文件 `roles/<slug>.md`），
这样候选人（和他们自己的 agent）也能反着找。

提法：装 [`talent-hiring`](../.agents/skills/talent-hiring/SKILL.md) 让 AI 写，或[开一条 hiring need issue](https://github.com/tntie/maosui/issues/new?template=hiring-need.yml)（维护者代转）。
字段规范：`schema/role.schema.json`；校验：`python3 scripts/validate.py roles/<slug>.md`

```markdown
---
schema: 1
slug: agent-backend-zh
role: AI agent 后端工程师（合同，远程）
type: contract        # full_time | contract | advisory | cofounder | intern | collab
location: 远程
about: 某跨境 SaaS 团队（实名 / 团队名必填）
contact: github-dm
posted_at: 2026-12-28
expires_at: 2027-03-28
---

## 具体要干什么
## 硬要求
## 加分项
## 预算 / 薪酬
```

规矩：不写歧视性要求（年龄、性别、婚育、户籍）；不写匿名「某大厂」；
不收费、不代收简历 —— 对方通过 `contact` 直接找你。
