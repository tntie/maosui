# 隐私 / PRIVACY

繁體中文版：[PRIVACY.zh-TW.md](PRIVACY.zh-TW.md)


**这个仓库的设计前提只有一句：即使永远删不掉，也不该造成损害。**

## 我们收什么

只收**你愿意公开**的自我介绍：`handle`、一句话定位、合作意向、城市、技能、可核的作品链接、
以及你自己写的四段正文。**默认不要求真实姓名**，`name` 字段可以不填。

## 绝不收什么（CI 硬拦）

手机号 / 身份证 / 护照 / 住址或门牌 / 银行卡 / 前雇主机密 / 未公开客户名 / 他人隐私 / PDF 简历原件。

**可以收、但只许写在 `contacts:` 里的**：邮箱、微信、小红书、公众号、微博、X、Facebook、WhatsApp …
——这些属「公开的网络联系方式」，见 [POLICY.md](POLICY.md) §2 白名单。

要留联系方式：写进 `contacts:` 字段，**只允许公开的网络联系方式**（邮箱、微信、小红书、公众号、微博、X、Facebook、WhatsApp …）——
白名单与写法见 [POLICY.md](POLICY.md)。不写 `contacts:` 就等于默认「GitHub 私信我本人」。
**手机号、身份证、住址、银行卡永远不收**（[POLICY.md](POLICY.md) §3）。

## 公开发布意味着什么

1. 本仓库是 **public**，任何人（含爬虫、AI 代理、fork）都能读。
2. GitHub 在境外 —— 提交即表示你知道信息会被**跨境传输与公开**。
3. **git 历史不可撤销**：删文件只能从当前版本移除，历史提交与别人的 fork 副本不保证能收回。

所以我们只收「公开了也不后悔」的信息。**不要交简历原件**；要放 PDF，放到你自己的站点，在 `links` 里给链接。

## 撤回

- 提 PR 删自己的文件，或[开一条 revoke issue](https://github.com/tntie/maosui/issues/new?template=revoke.yml)；
  **24 小时内**从当前树移除，并在 `GOVERNANCE.md` 记一行（只记 handle 与日期）。
- 想先下架不需要删：把 `status` 改成 `closed` 或删掉 `expires_at` 前的确认，90 天后进 `stale`。
- 我们会请维护者尽量清理 fork（**不承诺**）。

## 数据控制者

维护者是 `tntie` 账号下的仓库维护者。任何隐私请求走 GitHub issue；不要在公开 issue 里贴任何私人信息。

---

## English summary

This repo is public by design. We accept only **public-by-design** self-profiles: no phone, email,
ID, address, bank card, employer secrets, or PDF resumes (CI blocks them). Contact must be one of
`github-dm` / `issue` / `form:https://…`. Deleting a file removes it from the current tree, **not
from git history or forks** — so only submit what you are comfortable being permanently public.
Removal requests are handled within 24h via the revoke issue form.
