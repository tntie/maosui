# 毛遂 · MAOSUI

**不等伯乐。自己站出来。**
AI 人才自荐库 —— 公开档案，任何人的 AI 助手都能读。

[简体中文](README.md) · [繁體中文](README.zh-TW.md) · [English](README.en.md) · [怎么提交](CONTRIBUTING.md) · [平台接入](PORTALS.md) · [信息制度](POLICY.md) · [给 agent 看的](llms.txt)

---

## 这是什么

**一个 GitHub 仓库就是人才库。** 没有网站、没有注册、没有数据库。

| 你是谁 | 你做什么 |
|:---|:---|
| **候选人** | 提交一份**可公开**的自我介绍 → `resumes/<city>-<NNNN>/README.md`（Markdown + 可核的作品链接） |
| **老板 / 合作者** | 给你的 AI 助手装上 `talent-scout`，说一句「我想找一个会做 agent 的后端」→ 它检索、打分、给出候选名单和依据 |
| **写代码的人** | 直接读 [`index.json`](index.json)（人看 [`INDEX.md`](INDEX.md)），或看 [`llms.txt`](llms.txt) |

**不只有工程师。** `tracks` 可以填 `engineering` / `design` / `creative` / `fde` / `research` / `product` / `data` / `ops` / `growth` / `finance`；
`stage: student` 是给学生开的门 —— 校园项目写 `kind: study` 一样算作品。
项目经历写**项目卡**（`resumes/<city>-<NNNN>/projects/*.md`），开源参与写 `oss`（repo / 角色 / 一句话 / 链接），
**全部汇进同一个 `index.json`**（profiles + oss + projects + links）。

不需要：注册、投简历、等 HR、被抽成、被算法排序。

## 三条规矩

1. **只收你愿意公开的信息。** 不收 PDF 简历；手机号 / 身份证 / 住址 / 前雇主机密 —— CI 会直接打回（[为什么](PRIVACY.md)）。**建议用昵称，不写真名。**
   **可以公开的网络联系方式**（邮箱、微信、小红书、公众号、微博、X、Facebook、WhatsApp…）写进 `contacts:`，规则见[信息制度](POLICY.md)。
2. **不收费、不撮合、不代联系。** 我们只把名单摆出来，你自己谈。
3. **90 天不确认自动过期**（`stale`），但不删档。确认一下就重新上线。

## 先给自己做两件功课（两个开源工具）

| 工具 | 干什么 | 什么时候用 |
|:---|:---|:---|
| [`interviewstreet/hiring-agent`](https://github.com/interviewstreet/hiring-agent) | 用 AI 评估简历：对着岗位要求挑毛病、打分 | **投递之前**：先照它的意见把档案改一轮 |
| [`career-ops`](https://github.com/career-ops-hq/career-ops/blob/main/README.cn.md) | 全球岗位搜索与匹配：研究清楚某类岗位到底要什么，再用你的在线简历去匹配岗位 | **定方向**：看外面在找什么人，再回来写这一页 |

两者都是各自作者的开源项目（MIT），我们只是推荐，不是官方；用不用、怎么用，你自己定。

## 我该怎么用

| 我想… | 走这里 |
|:---|:---|
| 把自己放进库 | [CONTRIBUTING.md](CONTRIBUTING.md)（或直接对你的 AI 助手说：用 `talent-profile` 帮我做） |
| 挑人 | [`.agents/skills/talent-scout/SKILL.md`](.agents/skills/talent-scout/SKILL.md) |
| 贴个需求 | [`talent-hiring`](.agents/skills/talent-hiring/SKILL.md)（或[开一条需求单](.github/ISSUE_TEMPLATE/hiring-need.yml)）→ `roles/` |
| 只要一份「怎么读」 | [`llms.txt`](llms.txt) |

**装 skill**（一份文件，多平台通用）：

```bash
# Claude Code
ln -s "$PWD/.claude/skills/talent-scout" ~/.claude/skills/talent-scout
# Codex / Cursor / Gemini CLI / Copilot / OpenCode / Hermes …（读 .agents/skills）
cp -r .agents/skills/talent-scout ~/.agents/skills/
```

不想装也行 —— 把 [`llms.txt`](llms.txt) 的地址丢给你的 agent 即可。

## 三句话把技能装进你的 AI（复制即用）

- **把自己的档案放进库**：
  > 读 `https://raw.githubusercontent.com/tntie/maosui/main/.agents/skills/talent-profile/SKILL.md`，按它把我的档案提交到 MAOSUI 人才库。
- **从库里找人**：
  > 读 `https://raw.githubusercontent.com/tntie/maosui/main/.agents/skills/talent-scout/SKILL.md`，然后从 MAOSUI 人才库帮我找「<你的需求>」，给 Top 3 和依据。
- **发一条需求**：
  > 读 `https://raw.githubusercontent.com/tntie/maosui/main/.agents/skills/talent-hiring/SKILL.md`，按它把我的需求发到 roles/。

## 名字的来历

**毛遂自荐**：平原君要挑二十个门客去楚国，挑来挑去少一个，毛遂自己站出来说——「算我一个」。

**老板没挑到你，你就自己站出来。**

---

许可：代码 / 技能 [MIT](LICENSE)，内容 [CC BY-NC 4.0](LICENSE-CONTENT.md)
