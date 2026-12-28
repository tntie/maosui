# 治理 / GOVERNANCE

繁體中文版：[GOVERNANCE.zh-TW.md](GOVERNANCE.zh-TW.md)


## 谁在管

- **维护者**：`tntie` 账号下的仓库维护者（名单见 `MAINTAINERS` 提交者历史）。
- **终审**：仓库所有者。
- 冲突或封禁类决定需要 **2 位维护者** 同意。

## 审核规则（每条都公开）

| 规则 | 值 |
|:---|:---|
| 首次响应 | 48 小时内（合入或说明差什么） |
| CI 必过 | schema 校验 + PII 扫描 + index dry-run |
| 信任分级 | **T0** 新提交者：每次人工复核 → 被合 1 次且 14 天无违规 = **T1**：自动合，事后抽查 |
| 不收费 | 全流程不收任何费用；不接受付费置顶 / 付费上榜 |
| 不撮合 | 不代联系、不做居间、不出推荐报告卖钱 |
| 过期 | `updated_at` 起 90 天 → `stale`（不删档，默认不进 index） |

## 会拒 / 会下架的情况

1. 含 PII 或他人隐私；2. 造假（身份、作品、数字）；3. 骚扰 / 灌水；
4. 转卖本库（含在付费群/收费名单里分发）；5. 歧视性表述；6. 冒用他人身份。

举报走 [report issue](https://github.com/tntie/maosui/issues/new?template=report.yml)：
**24 小时内**，涉安全风险先隐藏再查。决定记在下面「治理台账」里（只写 handle + 日期 + 原因代码）。

## 治理台账

| 日期 | handle | 动作 | 原因代码 |
|:---|:---|:---|:---|
| — | — | — | — |

原因代码：`PII`（含个人数据）· `fake`（造假）· `spam`（骚扰灌水）· `resale`（转卖）· `discrim`（歧视）· `req`（本人申请）

## 免责

- 本库只做**信息展示**：不核验能力、不担保人品、不做背景调查。
- 本库不是职业中介：**不收费、不居间、不代联系**。
- 任何联系与交易由双方自行负责。发现可疑请先举报，再决定是否继续。

## 每月播报（公开）

新增档案 N · 通过率 X% · 过期 N · 拦截 PII N · 审核中位时长 H

---

## English summary

Maintainers review every first-time submission within 48h; CI (schema + PII) always runs. A
contributor who has one merged profile and 14 clean days is auto-merged afterwards, with spot
checks. No fees, no paid placement, no matchmaking. Reports are acted on within 24h; safety first,
review later. The pool is an information display, not a recruitment agency, and does not verify
claims.
