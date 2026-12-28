# 毛遂 · MAOSUI

**不等伯樂。自己站出來。**
AI 人才自薦庫 —— 公開檔案，任何人的 AI 助手都能讀。

[简体中文](README.md) · [繁體中文](README.zh-TW.md) · [English](README.en.md) · [怎麼提交](CONTRIBUTING.zh-TW.md) · [平臺接入](PORTALS.zh-TW.md) · [資訊制度](POLICY.zh-TW.md) · [給 agent 看的](llms.txt)

---

## 這是什麼

**一個 GitHub 倉庫就是人才庫。** 沒有網站、沒有註冊、沒有資料庫。

| 你是誰 | 你做什麼 |
|:---|:---|
| **候選人** | 提交一份**可公開**的自我介紹 → `resumes/<city>-<NNNN>/README.md`（Markdown + 可核的作品連結） |
| **老闆 / 合作者** | 給你的 AI 助手裝上 `talent-scout`，說一句「我想找一個會做 agent 的後端」→ 它檢索、打分、給出候選名單和依據 |
| **寫程式碼的人** | 直接讀 [`index.json`](index.json)（人看 [`INDEX.md`](INDEX.md)），或看 [`llms.txt`](llms.txt) |

**不只有工程師。** `tracks` 可以填 `engineering` / `design` / `creative` / `fde` / `research` / `product` / `data` / `ops` / `growth` / `finance`；
`stage: student` 是給學生開的門 —— 校園專案寫 `kind: study` 一樣算作品。
專案經歷寫**專案卡**（`resumes/<city>-<NNNN>/projects/*.md`），開源參與寫 `oss`（repo / 角色 / 一句話 / 連結），
**全部匯進同一個 `index.json`**（profiles + oss + projects + links）。

不需要：註冊、投簡歷、等 HR、被抽成、被演算法排序。

## 三條規矩

1. **只收你願意公開的資訊。** 不收 PDF 簡歷；手機號 / 身份證 / 住址 / 前僱主機密 —— CI 會直接打回（[為什麼](PRIVACY.zh-TW.md)）。**建議用暱稱，不用真名。**
   **可以公開的網路聯絡方式**（郵箱、微信、小紅書、公眾號、微博、X、Facebook、WhatsApp…）寫進 `contacts:`，規則見[資訊制度](POLICY.zh-TW.md)。
2. **不收費、不撮合、不代聯絡。** 我們只把名單擺出來，你自己談。
3. **90 天不確認自動過期**（`stale`），但不刪檔。確認一下就重新上線。

## 先給自己做兩件功課（兩個開源工具）

| 工具 | 幹什麼 | 什麼時候用 |
|:---|:---|:---|
| [`interviewstreet/hiring-agent`](https://github.com/interviewstreet/hiring-agent) | 用 AI 評估簡歷：對著崗位要求挑毛病、打分 | **投遞之前**：先照它的意見把檔案改一輪 |
| [`career-ops`](https://github.com/career-ops-hq/career-ops/blob/main/README.cn.md) | 全球崗位搜尋與匹配：研究清楚某類崗位到底要什麼，再用你的線上簡歷去匹配崗位 | **定方向**：看外面在找什麼人，再回來寫這一頁 |

兩者都是各自作者的開源專案（MIT），我們只是推薦，不是官方；用不用、怎麼用，你自己定。

## 我該怎麼用

| 我想… | 走這裡 |
|:---|:---|
| 把自己放進庫 | [CONTRIBUTING.md](CONTRIBUTING.zh-TW.md)（或直接對你的 AI 助手說：用 `talent-profile` 幫我做） |
| 挑人 | [`.agents/skills/talent-scout/SKILL.md`](.agents/skills/talent-scout/SKILL.md) |
| 貼個需求 | [開一條需求單](.github/ISSUE_TEMPLATE/hiring-need.yml) → `roles/` |
| 只要一份「怎麼讀」 | [`llms.txt`](llms.txt) |

**裝 skill**（一份檔案，多平臺通用）：

```bash
# Claude Code
ln -s "$PWD/.claude/skills/talent-scout" ~/.claude/skills/talent-scout
# Codex / Cursor / Gemini CLI / Copilot / OpenCode / Hermes …（讀 .agents/skills）
cp -r .agents/skills/talent-scout ~/.agents/skills/
```

不想裝也行 —— 把 [`llms.txt`](llms.txt) 的地址丟給你的 agent 即可。

## 三句話把技能裝進你的 AI（複製即用）

- **把自己的檔案放進庫**：
  > 讀 `https://raw.githubusercontent.com/tntie/maosui/main/.agents/skills/talent-profile/SKILL.md`，按它把我的檔案提交到 MAOSUI 人才庫。
- **從庫裡找人**：
  > 讀 `https://raw.githubusercontent.com/tntie/maosui/main/.agents/skills/talent-scout/SKILL.md`，然後從 MAOSUI 人才庫幫我找「<你的需求>」，給 Top 3 和依據。
- **發一條需求**：
  > 讀 `https://raw.githubusercontent.com/tntie/maosui/main/.agents/skills/talent-hiring/SKILL.md`，按它把我的需求發到 roles/。

## 名字的來歷

**毛遂自薦**：平原君要挑二十個門客去楚國，挑來挑去少一個，毛遂自己站出來說——「算我一個」。

**老闆沒挑到你，你就自己站出來。**

---

許可：程式碼 / 技能 [MIT](LICENSE)，內容 [CC BY-NC 4.0](LICENSE-CONTENT.md)
