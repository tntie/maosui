# 治理 / GOVERNANCE

简体中文版：[GOVERNANCE.md](GOVERNANCE.md)


## 誰在管

- **維護者**：`tntie` 賬號下的倉庫維護者（名單見 `MAINTAINERS` 提交者歷史）。
- **終審**：倉庫所有者。
- 衝突或封禁類決定需要 **2 位維護者** 同意。

## 稽核規則（每條都公開）

| 規則 | 值 |
|:---|:---|
| 首次響應 | 48 小時內（合入或說明差什麼） |
| CI 必過 | schema 校驗 + PII 掃描 + index dry-run |
| 信任分級 | **T0** 新提交者：每次人工複核 → 被合 1 次且 14 天無違規 = **T1**：自動合，事後抽查 |
| 不收費 | 全流程不收任何費用；不接受付費置頂 / 付費上榜 |
| 不撮合 | 不代聯絡、不做居間、不出推薦報告賣錢 |
| 過期 | `updated_at` 起 90 天 → `stale`（不刪檔，預設不進 index） |

## 會拒 / 會下架的情況

1. 含 PII 或他人隱私；2. 造假（身份、作品、數字）；3. 騷擾 / 灌水；
4. 轉賣本庫（含在付費群/收費名單裡分發）；5. 歧視性表述；6. 冒用他人身份。

舉報走 [report issue](https://github.com/tntie/maosui/issues/new?template=report.yml)：
**24 小時內**，涉安全風險先隱藏再查。決定記在下面「治理臺賬」裡（只寫 handle + 日期 + 原因程式碼）。

## 治理臺賬

| 日期 | handle | 動作 | 原因程式碼 |
|:---|:---|:---|:---|
| — | — | — | — |

原因程式碼：`PII`（含個人資料）· `fake`（造假）· `spam`（騷擾灌水）· `resale`（轉賣）· `discrim`（歧視）· `req`（本人申請）

## 免責

- 本庫只做**資訊展示**：不核驗能力、不擔保人品、不做背景調查。
- 本庫不是職業中介：**不收費、不居間、不代聯絡**。
- 任何聯絡與交易由雙方自行負責。發現可疑請先舉報，再決定是否繼續。

## 每月播報（公開）

新增檔案 N · 透過率 X% · 過期 N · 攔截 PII N · 稽核中位時長 H

---

## English summary

Maintainers review every first-time submission within 48h; CI (schema + PII) always runs. A
contributor who has one merged profile and 14 clean days is auto-merged afterwards, with spot
checks. No fees, no paid placement, no matchmaking. Reports are acted on within 24h; safety first,
review later. The pool is an information display, not a recruitment agency, and does not verify
claims.
