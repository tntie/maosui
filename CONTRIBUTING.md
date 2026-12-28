# 怎么把自己放进来

[简体中文](CONTRIBUTING.md) · [繁體中文](CONTRIBUTING.zh-TW.md) · [English](CONTRIBUTING.en.md)

三条路，挑门槛最低的：

| 方式 | 你要准备 | 说明 |
|:---|:---|:---|
| **A · 让 AI 助手做**（推荐） | 一个 GitHub 账号 | 对你的 agent 说：**「用 `talent-profile` 把我的档案提交到 maosui」** —— 它会问你三句、扫你的仓库、写好文件、跑校验、开 PR |
| **B · 提 PR** | 会 git | 加 `resumes/<city>-<NNNN>/README.md` → 提 PR（模板见下） |
| **C · 填表单** | 什么都不用 | [开一条 Submit a resume 的 issue](https://github.com/tntie/maosui/issues/new?template=submit-resume.yml)，维护者代转 PR |

审核：CI 自动跑校验 + PII 扫描；**48 小时内**有人复核合入。

---

## 目录与编号：一人一个目录

```
resumes/
  shanghai-0001/README.md       ← 你的档案卡（必须有，且一个人只有这一张）
  shanghai-0001/projects/*.md   ← 项目卡（可选，会进索引）
  shanghai-0001/…               ← 其余随你放（作品图、素材、补充说明…）
  INDEX.md                    ← 自动生成的总表（勿手改）
  _template/                  ← 空白模板，抄这个
```

- **目录名 = `<city>-<NNNN>`**：常驻城市的小写拼音（`shanghai` / `hongkong` / `beijing`…）+ `-` + 4–5 位编号。
  卡片里写 `cities: [shanghai, hongkong]`（第一项就是目录前缀）；`handle` 仍然要全局唯一。
  城市写在城市里，编号按城市各自累加 —— 一个城市 9999 个，够用。
- **取号**：`python3 scripts/next_id.py shanghai` → 打印下一个空目录名（如 `shanghai-0002`）。
  撞号 CI 会报错，维护者会给你挪号（只改目录名，不动你的内容）。
- **一张卡**：`resumes/<你的目录>/README.md` 就是档案卡。`projects/*.md` 是项目卡，会进索引。
  其它文件你自由组织（不会校验、会过 PII 扫描）。
- **别改别人目录**，也别把一个目录拆成两个。

---

## 模板

复制 [`examples/shanghai-0001/README.md`](examples/shanghai-0001/README.md)，改自己的。要点：

```markdown
---
schema: 1
handle: your-handle        # 小写 a-z 0-9 -，3–24 字；= 目录名里数字后面的那一串
name: 你的昵称             # 建议用昵称，不用真名（可省略）
headline: 一句话定位        # ≤ 80 字
tracks: [design, creative] # engineering | design | creative | fde | research | product | data | ops | growth | finance
stage: mid                 # student | graduate | early | mid | senior
education: 某大学 视觉传达 2028 届   # 可选；学生填这个
status: open               # open | collab-only | closed
open_to: [full_time, contract]   # full_time | part_time | contract | advisory | cofounder | intern | collab
location: 上海 / 可远程      # 只写城市/区域
remote: true
years: 7
skills: [agent, llm-app, backend, evals]   # 3–10 个，见 schema/skills.txt
oss:                       # 开源参与（可选）：repo / 角色 / 一句话 / 链接
  - repo: owner/name
    role: contributor      # author | maintainer | contributor | docs | triage
    what: 修了流式输出的超时 bug
    url: https://github.com/owner/name
    proof: https://github.com/owner/name/pull/123   # 可选，最硬的证据
links:                     # ≥1 个能核的 https 链接
  github: https://github.com/you
  portfolio: https://…     # 设计 / 创意：作品集
contacts:                  # 可选，0–12 条：只写公开的网络联系方式（见 POLICY.md）
  - type: email
    value: you@example.com
  - type: xiaohongshu
    value: "@your_id"
updated_at: 2026-12-28
expires_at: 2027-03-28     # = updated_at + 90 天
---
```

正文四个固定小节（中英均可，写成 `## What I do / 我在做什么` 最清楚）：

1. **What I do / 我在做什么**
2. **Work / 作品（可核）** —— 有链接、有数字
3. **Looking for / 我想找什么**
4. **Not for me / 我不接什么**

项目多的话，另加**项目卡** `resumes/<city>-<NNNN>/projects/<slug>.md`（有固定头，`schema/project.schema.json`）：

```markdown
---
schema: 1
slug: my-project          # = 文件名
title: 项目名
kind: oss                 # oss | product | research | design | creative | writing | hackathon | study
role: author              # author | maintainer | contributor | designer | lead | member
year: 2025
summary: 一句话说清你干了什么
links:
  repo: https://github.com/you/project
  demo: https://…
---
## Problem / 问题
## What I did / 我做了什么
## Evidence / 可核证据
## Result / 结果
```

不是开发也一样：设计作品 `kind: design`、创意/动画 `kind: creative`、文章 `kind: writing`、
校园作业或课设 `kind: study`。

所有人写完后，CI 把它们汇进**同一个** `index.json`（`profiles` / `oss` / `projects` / `links` 四段），
人也看 `INDEX.md`。

## 不能写的（CI 会直接打回）

- 手机号、身份证、护照、住址、银行卡
- 邮箱 / 微信 / QQ 等只能写在 `contacts:` 里（其他位置出现会被打回）
- 前雇主机密、未公开客户名、他人隐私
- PDF 简历附件（要放 PDF 就放你自己的站点，在 `links` 里给链接）
- 歧视性表述（「限 35 岁以下」「限男性」…）

真需要留联系方式？写进 `contacts:`，**只允许公开的网络联系方式**：邮箱 / 微信 / 小红书 /
公众号 / 微博 / X / Facebook / WhatsApp / Telegram / 知乎 / B站 / LinkedIn / 个人主页 / 表单 —
白名单与例子见 [POLICY.md](POLICY.md) §2。什么都不写 = 默认「GitHub 私信我」（你的 `handle`）。
**手机号永远不要写**（WhatsApp 用 `https://wa.me/…` 链接，且建议只放工作号）。

## 提交前自查

```bash
python3 scripts/validate.py resumes/<city>-<NNNN>/README.md
python3 scripts/pii_scan.py resumes/<city>-<NNNN>/README.md
```

两条都 OK 再提。

## 之后

- **90 天**后自动 `stale`（仍在库里，只是默认不返回）。想继续被看到：改一下 `updated_at` / `expires_at`，提个 PR。
- 想撤下：提 PR 删自己的文件，或[开一条 revoke issue](https://github.com/tntie/maosui/issues/new?template=revoke.yml)，24 小时内办。
  ⚠️ git 历史与 fork 里的副本**不能保证收回** —— 所以第一原则是：**只写你愿意永久公开的东西**（见 [PRIVACY.md](PRIVACY.md)）。
