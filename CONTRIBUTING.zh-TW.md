# 怎麼把自己放進來

[简体中文](CONTRIBUTING.md) · [繁體中文](CONTRIBUTING.zh-TW.md) · [English](CONTRIBUTING.en.md)

三條路，挑門檻最低的：

| 方式 | 你要準備 | 說明 |
|:---|:---|:---|
| **A · 讓 AI 助手做**（推薦） | 一個 GitHub 賬號 | 對你的 agent 說：**「用 `talent-profile` 把我的檔案提交到 maosui」** —— 它會問你三句、掃你的倉庫、寫好檔案、跑校驗、開 PR |
| **B · 提 PR** | 會 git | 加 `resumes/<city>-<NNNN>/README.md` → 提 PR（模板見下） |
| **C · 填表單** | 什麼都不用 | [開一條 Submit a resume 的 issue](https://github.com/tntie/maosui/issues/new?template=submit-resume.yml)，維護者代轉 PR |

稽核：CI 自動跑校驗 + PII 掃描；**48 小時內**有人複核合入。

---

## 目錄與編號：一人一個目錄

```
resumes/
  shanghai-0001/README.md       ← 你的檔案卡（必須有，且一個人只有這一張）
  shanghai-0001/projects/*.md   ← 專案卡（可選，會進索引）
  shanghai-0001/…               ← 其餘隨你放（作品圖、素材、補充說明…）
  INDEX.md                    ← 自動生成的總表（勿手改）
  _template/                  ← 空白模板，抄這個
```

- **目錄名 = `<city>-<NNNN>`**：常駐城市的小寫拼音（`shanghai` / `hongkong` / `beijing`…）+ `-` + 4–5 位編號。
  卡片裡寫 `cities: [shanghai, hongkong]`（第一項就是目錄字首）；`handle` 仍然要全域性唯一。
  城市寫在城市裡，編號按城市各自累加 —— 一個城市 9999 個，夠用。
- **取號**：`python3 scripts/next_id.py shanghai` → 列印下一個空目錄名（如 `shanghai-0002`）。
  撞號 CI 會報錯，維護者會給你挪號（只改目錄名，不動你的內容）。
- **一張卡**：`resumes/<你的目錄>/README.md` 就是檔案卡。`projects/*.md` 是專案卡，會進索引。
  其它檔案你自由組織（不會校驗、會過 PII 掃描）。
- **別改別人目錄**，也別把一個目錄拆成兩個。

---

## 模板

複製 [`examples/shanghai-0001/README.md`](examples/shanghai-0001/README.md)，改自己的。要點：

```markdown
---
schema: 1
handle: your-handle        # 小寫 a-z 0-9 -，3–24 字；= 目錄名裡數字後面的那一串
name: 你的暱稱             # 建議用暱稱，不用真名（可省略）
headline: 一句話定位        # ≤ 80 字
tracks: [design, creative] # engineering | design | creative | fde | research | product | data | ops | growth | finance
stage: mid                 # student | graduate | early | mid | senior
education: 某大學 視覺傳達 2028 屆   # 可選；學生填這個
status: open               # open | collab-only | closed
open_to: [full_time, contract]   # full_time | part_time | contract | advisory | cofounder | intern | collab
location: 上海 / 可遠端      # 只寫城市/區域
remote: true
years: 7
skills: [agent, llm-app, backend, evals]   # 3–10 個，見 schema/skills.txt
oss:                       # 開源參與（可選）：repo / 角色 / 一句話 / 連結
  - repo: owner/name
    role: contributor      # author | maintainer | contributor | docs | triage
    what: 修了流式輸出的超時 bug
    url: https://github.com/owner/name
    proof: https://github.com/owner/name/pull/123   # 可選，最硬的證據
links:                     # ≥1 個能核的 https 連結
  github: https://github.com/you
  portfolio: https://…     # 設計 / 創意：作品集
contacts:                  # 可選，0–12 條：只寫公開的網路聯絡方式（見 POLICY.md）
  - type: email
    value: you@example.com
  - type: xiaohongshu
    value: "@your_id"
updated_at: 2026-12-28
expires_at: 2027-03-28     # = updated_at + 90 天
---
```

正文四個固定小節（中英均可，寫成 `## What I do / 我在做什麼` 最清楚）：

1. **What I do / 我在做什麼**
2. **Work / 作品（可核）** —— 有連結、有數字
3. **Looking for / 我想找什麼**
4. **Not for me / 我不接什麼**

專案多的話，另加**專案卡** `resumes/<city>-<NNNN>/projects/<slug>.md`（有固定頭，`schema/project.schema.json`）：

```markdown
---
schema: 1
slug: my-project          # = 檔名
title: 專案名
kind: oss                 # oss | product | research | design | creative | writing | hackathon | study
role: author              # author | maintainer | contributor | designer | lead | member
year: 2025
summary: 一句話說清你幹了什麼
links:
  repo: https://github.com/you/project
  demo: https://…
---
## Problem / 問題
## What I did / 我做了什麼
## Evidence / 可核證據
## Result / 結果
```

不是開發也一樣：設計作品 `kind: design`、創意/動畫 `kind: creative`、文章 `kind: writing`、
校園作業或課設 `kind: study`。

所有人寫完後，CI 把它們匯進**同一個** `index.json`（`profiles` / `oss` / `projects` / `links` 四段），
人也看 `INDEX.md`。

## 不能寫的（CI 會直接打回）

- 手機號、身份證、護照、住址、銀行卡
- 郵箱 / 微信 / QQ 等只能寫在 `contacts:` 裡（其他位置出現會被打回）
- 前僱主機密、未公開客戶名、他人隱私
- PDF 簡歷附件（要放 PDF 就放你自己的站點，在 `links` 裡給連結）
- 歧視性表述（「限 35 歲以下」「限男性」…）

真需要留聯絡方式？寫進 `contacts:`，**只允許公開的網路聯絡方式**：郵箱 / 微信 / 小紅書 /
公眾號 / 微博 / X / Facebook / WhatsApp / Telegram / 知乎 / B站 / LinkedIn / 個人主頁 / 表單 —
白名單與例子見 [POLICY.md](POLICY.zh-TW.md) §2。什麼都不寫 = 預設「GitHub 私信我」（你的 `handle`）。
**手機號永遠不要寫**（WhatsApp 用 `https://wa.me/…` 連結，且建議只放工作號）。

## 提交前自查

```bash
python3 scripts/validate.py resumes/<city>-<NNNN>/README.md
python3 scripts/pii_scan.py resumes/<city>-<NNNN>/README.md
```

兩條都 OK 再提。

## 之後

- **90 天**後自動 `stale`（仍在庫裡，只是預設不返回）。想繼續被看到：改一下 `updated_at` / `expires_at`，提個 PR。
- 想撤下：提 PR 刪自己的檔案，或[開一條 revoke issue](https://github.com/tntie/maosui/issues/new?template=revoke.yml)，24 小時內辦。
  ⚠️ git 歷史與 fork 裡的副本**不能保證收回** —— 所以第一原則是：**只寫你願意永久公開的東西**（見 [PRIVACY.md](PRIVACY.zh-TW.md)）。
