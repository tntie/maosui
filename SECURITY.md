# 安全 / SECURITY

## 报告问题

- **漏洞、滥用、冒充、隐私泄露** → 优先用 GitHub 的
  [Security Advisory](https://github.com/tntie/maosui/security/advisories/new)（私密），
  或开一条 [report issue](https://github.com/tntie/maosui/issues/new?template=report.yml)。
  **不要在公开 issue 里贴任何人的隐私**（手机号、住址、证件号…）。
- 我们 **24 小时内**首次响应；涉人身安全的风险先隐藏、再核查。

## 我们的承诺 / 边界

- 只做信息展示：**不代办背调、不担保、不撮合、不收费**。
- 公开仓库**无法阻止抓取**；所以 `index.json` 与 `maosui.md` 快照**不含**联系方式，
  联系方式只在各自档案文件里，且仅允许公开的网络号。
- 本库**不会**主动私信你、不会要钱。凡自称「MAOSUI 官方」向你要钱 / 要验证码的，都是骗子。
- 详细风险表与对策：[THREAT-MODEL.md](THREAT-MODEL.md)

## 维护者自己的安全要求（自检）

- GitHub 账号（tntie）**必须开 2FA / passkey**
- main 分支：禁 force push、禁删除、必须过 `validate`（见仓库设置）
- 提交给仓库的 token：**细粒度**、只授权这一个仓库、90 天轮换、只存凭证中心
- CI 只在 **base 分分支** 的脚本上跑 PR（`.trusted/`），PR 内容只当数据
- 任何 PR 都不能直接改 `scripts/ .github/ schema/`（除非维护者本人）
