---
name: talent-scout
description: Search and score candidates in the MAOSUI (毛遂) public AI talent pool. Use when the user asks to find, screen, shortlist or compare AI people (engineers, researchers, product, ops, designers) for hiring, contract, advisory or cofounder roles. Read-only, no token needed. 当用户要从 MAOSUI 人才库找 AI 人才 / 筛候选人 / 出候选名单时使用。
license: MIT
compatibility: Needs HTTPS access to raw.githubusercontent.com. Read-only; no install, no authentication.
---

# talent-scout

Read candidates from the public MAOSUI pool and score them against a need.

- Repo: `https://github.com/tntie/maosui`
- Raw base: `https://raw.githubusercontent.com/tntie/maosui/main/`

## Steps

1. **Load the index** (always this first; never crawl the repo):
   ```bash
   curl -sL https://raw.githubusercontent.com/tntie/maosui/main/index.json
   ```
   It has four arrays: `profiles` (one row per person), `oss` (open-source participation),
   `projects` (project cards), `links` (every link, flat).
2. **Hard-filter in code, not by eye**: `status in {open, collab-only}` · `open_to` contains the
   requested type · `tracks` (engineering / design / creative / fde / research / product / data /
   ops / growth / finance) · `stage` (student / graduate / early / mid / senior) · `languages` · `remote` ·
   `years` · `skills`. Print the funnel counts (e.g. 132 → 31 → 9) so the user sees what was cut.
3. **Take at most 15** by skill overlap, then fetch those full profiles
   (`.../resumes/<city>-<NNNN>/README.md`) and their project cards (`.../resumes/<city>-<NNNN>/projects/*.md`).
   For open-source claims, use the `oss` entries (repo / role / what / url / proof) — quote them.
4. **Score with the fixed rubric below.** Read the *work / project* sections, not the tags.
5. **Write the report** to `reports/<YYYY-MM-DD>-<slug>.md` (gitignored, stays local) and show
   the top 3–5 to the user.
6. **Ask which two to dig into** — don't dump 15 profiles into the chat.

## Rubric (100 points — keep it fixed so runs are comparable)

| Dimension | Max | What counts |
|:---|:--|:---|
| Skill fit | 40 | matches the *asked* skills; adjacent evidence counts half |
| Verifiable work | 25 | links that exist + a project card with numbers; no links = low |
| Domain relevance | 20 | has worked on *this kind of problem*, not just the tech |
| Reachability | 15 | `status: open`, fresh `updated_at`, realistic `availability` / `remote` |

Any score you explain **must quote one line** from `resumes/<city>-<NNNN>/README.md`.
Format: `"…quoted line…" — resumes/<city>-<NNNN>/README.md`

## Output format

```
需求: <one line>  ·  粗筛: 132 → 31 → 9 → top 5

| handle | 一句话 | 分 | 依据（引文） | 怎么联系 |
|:--|:--|:--|:--|:--|

这批里缺什么: <the gap, honestly>
建议下一步: <which two to look at closer; do NOT contact anyone for the user>
```

## Hard rules

- **Never invent a fact or a conclusion.** No quote → no point.
- **Never contact anyone** and never ask the user for a candidate's private contact; the profile's
  `contacts:` list is the only channel (public types: email, wechat, xiaohongshu, wechat_mp, weibo,
  x, facebook, whatsapp, telegram, douyin, bilibili, zhihu, linkedin, github, website, form).
  If `contacts` is empty → GitHub DM to the `handle`. Quote the type+value exactly.
- **Never return `status: closed`** profiles. Mention them only as "recently closed" if asked.
- **Nothing matches → say so.** Offer the 3 closest and how they fall short. No padding.
- Don't read more than ~15 full profiles; if the user wants depth, narrow the need instead.

---

## 中文版

**输入**：一句需求（岗位 / 技能 / 时区 / 合作方式 / 年限；也可以是「找个设计师」「找个 FDE」「找个能实习的学生」）。
**做法**：读 `index.json` 粗筛（打印漏斗计数；`tracks` / `stage` 都算筛子）→ 最多取 15 人读正文与项目卡 →
按上面的固定评分表打分 → 写 `reports/<date>-<slug>.md` → 只在对话里给前 3–5 名。
**硬规矩**：每条结论必须附 `resumes/<city>-<NNNN>/README.md` 的原文引文；不许联系候选人（只给 `contact` 字段里的方式）；
不许编；不返回 `closed`；没有就直说没有。
