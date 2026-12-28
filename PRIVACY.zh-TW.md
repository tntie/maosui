# 隱私 / PRIVACY

简体中文版：[PRIVACY.md](PRIVACY.md)


**這個倉庫的設計前提只有一句：即使永遠刪不掉，也不該造成損害。**

## 我們收什麼

只收**你願意公開**的自我介紹：`handle`、一句話定位、合作意向、城市、技能、可核的作品連結、
以及你自己寫的四段正文。**建議用暱稱**（`name` 可以不填，別寫本名）。

## 絕不收什麼（CI 硬攔）

手機號 / 身份證 / 護照 / 住址或門牌 / 銀行卡 / 前僱主機密 / 未公開客戶名 / 他人隱私 / PDF 簡歷原件。

**可以收、但只許寫在 `contacts:` 裡的**：郵箱、微信、小紅書、公眾號、微博、X、Facebook、WhatsApp …
——這些屬「公開的網路聯絡方式」，見 [POLICY.md](POLICY.zh-TW.md) §2 白名單。

要留聯絡方式：寫進 `contacts:` 欄位，**只允許公開的網路聯絡方式**（郵箱、微信、小紅書、公眾號、微博、X、Facebook、WhatsApp …）——
白名單與寫法見 [POLICY.md](POLICY.zh-TW.md)。不寫 `contacts:` 就等於預設「GitHub 私信我本人」。
**手機號、身份證、住址、銀行卡永遠不收**（[POLICY.md](POLICY.zh-TW.md) §3）。

## 公開發布意味著什麼

1. 本倉庫是 **public**，任何人（含爬蟲、AI 代理、fork）都能讀。
2. GitHub 在境外 —— 提交即表示你知道資訊會被**跨境傳輸與公開**。
3. **git 歷史不可撤銷**：刪檔案只能從當前版本移除，歷史提交與別人的 fork 副本不保證能收回。

所以我們只收「公開了也不後悔」的資訊。**不要交簡歷原件**；要放 PDF，放到你自己的站點，在 `links` 裡給連結。

## 撤回

- 提 PR 刪自己的檔案，或[開一條 revoke issue](https://github.com/tntie/maosui/issues/new?template=revoke.yml)；
  **24 小時內**從當前樹移除，並在 `GOVERNANCE.md` 記一行（只記 handle 與日期）。
- 想先下架不需要刪：把 `status` 改成 `closed` 或刪掉 `expires_at` 前的確認，90 天后進 `stale`。
- 我們會請維護者儘量清理 fork（**不承諾**）。

## 資料控制者

維護者是 `tntie` 賬號下的倉庫維護者。任何隱私請求走 GitHub issue；不要在公開 issue 裡貼任何私人資訊。

---

## English summary

This repo is public by design. We accept only **public-by-design** self-profiles: no phone, email,
ID, address, bank card, employer secrets, or PDF resumes (CI blocks them). Contact must be one of
`github-dm` / `issue` / `form:https://…`. Deleting a file removes it from the current tree, **not
from git history or forks** — so only submit what you are comfortable being permanently public.
Removal requests are handled within 24h via the revoke issue form.
