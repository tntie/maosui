# 信息维护制度 / Information Policy

繁體中文版：[POLICY.zh-TW.md](POLICY.zh-TW.md)


> 一句话：**只写你愿意永远公开的；公开的网络联系方式可以写，手机号不行。**

本文件是这个库的规矩来源。`PRIVACY.md` 讲为什么（风险），这里讲**怎么做**（字段、白名单、审核、维护）。

---

## 1. 三条原则

1. **公开原则** —— 本仓库是 public，且 git 历史不可撤销。写下的每一条，都当它会被永久检索到。
2. **网络身份优先** —— 留**公开的网络账号**（邮箱、微信、小红书、公众号、微博、X、Facebook、WhatsApp…），
   不留**私人的强身份信息**（手机号、身份证、住址、银行卡）。
3. **能少不多** —— 不填也能用（默认渠道是 GitHub 私信你的 `handle` 那个账号）。`contacts` 最多 12 条。
4. **昵称优先** —— `name` 建议写昵称（如「鱼爷」），**不用写本名**；不要写别人没同意公开的真名。

## 2. 可以写的联系方式（白名单，`schema/contacts.txt`）

| `type` | 值写成什么 | 例子 | 备注 |
|:---|:---|:---|:---|
| `email` | 邮箱 | `you@example.com` | **建议公开邮箱或工作邮箱**；可考虑一次性/别名邮箱 |
| `wechat` | 微信号 | `your_wechat_id` | 建议用**工作号**；别写「手机号即微信」 |
| `wechat_mp` | 公众号名或链接 | `某某实验室` | 公众号是公开的，最安全 |
| `xiaohongshu` | 小红书号 | `@your_xhs` | |
| `weibo` | 微博名 | `@your_weibo` | |
| `x` | X / Twitter | `@your_x` | |
| `facebook` | 名字或主页链接 | `https://facebook.com/you` | |
| `whatsapp` | `https://wa.me/…` 链接 | `https://wa.me/8613800000000` | ⚠️ **等于公开手机号**，只用工作号 / 只给国际客户 |
| `telegram` | `@handle` | `@your_tg` | |
| `douyin` `bilibili` `zhihu` `instagram` | 账号名或链接 | `@your_id` | |
| `linkedin` `github` | 名字或 URL | `https://github.com/you` | |
| `website` | 个人主页 | `https://you.dev` | 最推荐：自己的站点 |
| `form` | 自己的联系表单 | `https://…` | 想过滤陌生来信时用 |

> 白名单可扩展：加新类型 = 改 `schema/contacts.txt` 一行 + 提 PR。**手机号不在白名单，也永远不进白名单。**

## 3. 绝对不允许（CI 硬拦，人工复核再看一遍）

| 类型 | 说明 |
|:---|:---|
| **手机号** | 任何形式的 11 位号码；`wa.me` 链接是唯一例外（且必须写在 `contacts:` 里） |
| 身份证 / 护照 / 签证号 | |
| 住址 / 门牌 / 小区楼栋 | 只写 `location`（城市/区域） |
| 银行卡 / 支付账号 | |
| 密码 / 验证码 / 密钥 | |
| 他人的信息 | 前同事、客户、导师的联系方式都不许写 |
| 前雇主机密 / 未公开客户名 | |

## 4. 怎么写（`contacts:` 字段）

```yaml
contacts:                  # 一个渠道一行；不写 = 默认 GitHub 私信（github-dm）
  email: you@example.com
  xiaohongshu: "@your_xhs"
  wechat_mp: 某某实验室
  xiaohongshu_2: ...       # ← 同一渠道多个账号：写列表，不要造新 type
  e.g. xiaohongshu: ["@acc1", "@acc2"]
```

- 联系方式以 `contacts:` 为准。卡片**正文可以放一张 `## Contacts / 联系方式` 竖表**给人看（必须与 `contacts:` 一致，CI 认不出的邮箱 / WhatsApp 会被拦）；其余地方不要再写。
  （GitHub 会把 frontmatter 渲染成横表，所以竖表放正文里更好读 —— 同一份内容，两处。）
- 想让平台**不要**拿你的号去匹配（例如不想被国内平台搜到），就只填 `github` 或 `website`。

## 5. 发布前的自检（也写在 CONTRIBUTING）

1. `python3 scripts/validate.py resumes/<city>-<NNNN>/README.md` —— 字段与联系方式格式
2. `python3 scripts/pii_scan.py resumes/<city>-<NNNN>/README.md` —— 手机号 / 身份证 / 住址 / 银行卡是否还有
3. 问自己一句：**「这条三年后被任何人看到，我 OK 吗？」**

## 6. 维护规则（这个库怎么被"维护"）

| 事项 | 规则 |
|:---|:---|
| 更新 | 本人改 `resumes/<city>-<NNNN>/README.md` 提 PR；改完 `updated_at` 写当天、`expires_at` = +90 天 |
| 过期 | 90 天未确认 → `stale`（不删档，默认不进 `index.json`） |
| 下架 | `status: closed`（仍可被直链看到） |
| 撤回 | PR 删文件 或 [revoke issue](https://github.com/tntie/maosui/issues/new?template=revoke.yml)，24h 内处理 |
| 换联系方式 | 直接改 `contacts:`，旧的没了就是没了（但旧历史仍在 git 里 —— 见原则 1） |
| 审核 | 维护者逐 PR 过一遍本文件 §2–§3；新提交者每次人审，老作者自动合 |
| 违规 | 按 `GOVERNANCE.md` 处置，记台账（只记 handle + 原因代码） |

## 7. 给维护者的核对清单

- [ ] 有没有 11 位数字、`@xx.com`、门牌、16–19 位数字
- [ ] `contacts:` 里的 type 是否在白名单、有没有把手机号塞进 `wechat` 的 value
- [ ] 正文里是否还留着联系方式（应该只在 `contacts:`）
- [ ] 是否写了他人联系方式 / 未公开客户名
- [ ] `location` 是否只到城市一级
- [ ] 是本人提交吗（`verified: github` / PR 作者 = handle）

---

## English summary

Only **public, public-by-design** contact handles go into `contacts[]` (max 12): `email`,
`wechat`, `wechat_mp`, `xiaohongshu`, `weibo`, `x`, `facebook`, `whatsapp` (wa.me link — it is a
public phone number, use a work one), `telegram`, `instagram`, `douyin`, `bilibili`, `zhihu`,
`linkedin`, `github`, `website`, `form`. **Never** a phone number, ID/passport number, street
address, bank card, password, someone else's data, or former-employer secrets. Leave `contacts`
out entirely to default to a GitHub DM. The whitelist lives in `schema/contacts.txt` and can only
grow by PR — a phone number never enters it. CI blocks the rest (`scripts/pii_scan.py`), and a
maintainer checks §2–§3 on every PR. Removal: PR or revoke issue, handled within 24h.
