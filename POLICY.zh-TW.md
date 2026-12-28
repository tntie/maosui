# 資訊維護制度 / Information Policy

简体中文版：[POLICY.md](POLICY.md)


> 一句話：**只寫你願意永遠公開的；公開的網路聯絡方式可以寫，手機號不行。**

本檔案是這個庫的規矩來源。`PRIVACY.md` 講為什麼（風險），這裡講**怎麼做**（欄位、白名單、稽核、維護）。

---

## 1. 三條原則

1. **公開原則** —— 本倉庫是 public，且 git 歷史不可撤銷。寫下的每一條，都當它會被永久檢索到。
2. **網路身份優先** —— 留**公開的網路賬號**（郵箱、微信、小紅書、公眾號、微博、X、Facebook、WhatsApp…），
   不留**私人的強身份資訊**（手機號、身份證、住址、銀行卡）。
3. **能少不多** —— 不填也能用（預設渠道是 GitHub 私信你的 `handle` 那個賬號）。`contacts` 最多 12 條。
4. **暱稱優先** —— `name` 建議寫暱稱（如「鱼爷」），**不用寫本名**；不要寫別人沒同意公開的真名。

## 2. 可以寫的聯絡方式（白名單，`schema/contacts.txt`）

| `type` | 值寫成什麼 | 例子 | 備註 |
|:---|:---|:---|:---|
| `email` | 郵箱 | `you@example.com` | **建議公開郵箱或工作郵箱**；可考慮一次性/別名郵箱 |
| `wechat` | 微訊號 | `your_wechat_id` | 建議用**工作號**；別寫「手機號即微信」 |
| `wechat_mp` | 公眾號名或連結 | `某某實驗室` | 公眾號是公開的，最安全 |
| `xiaohongshu` | 小紅書號 | `@your_xhs` | |
| `weibo` | 微博名 | `@your_weibo` | |
| `x` | X / Twitter | `@your_x` | |
| `facebook` | 名字或主頁連結 | `https://facebook.com/you` | |
| `whatsapp` | `https://wa.me/…` 連結 | `https://wa.me/8613800000000` | ⚠️ **等於公開手機號**，只用工作號 / 只給國際客戶 |
| `telegram` | `@handle` | `@your_tg` | |
| `douyin` `bilibili` `zhihu` `instagram` | 賬號名或連結 | `@your_id` | |
| `linkedin` `github` | 名字或 URL | `https://github.com/you` | |
| `website` | 個人主頁 | `https://you.dev` | 最推薦：自己的站點 |
| `form` | 自己的聯絡表單 | `https://…` | 想過濾陌生來信時用 |

> 白名單可擴充套件：加新型別 = 改 `schema/contacts.txt` 一行 + 提 PR。**手機號不在白名單，也永遠不進白名單。**

## 3. 絕對不允許（CI 硬攔，人工複核再看一遍）

| 型別 | 說明 |
|:---|:---|
| **手機號** | 任何形式的 11 位號碼；`wa.me` 連結是唯一例外（且必須寫在 `contacts:` 裡） |
| 身份證 / 護照 / 簽證號 | |
| 住址 / 門牌 / 小區樓棟 | 只寫 `location`（城市/區域） |
| 銀行卡 / 支付賬號 | |
| 密碼 / 驗證碼 / 金鑰 | |
| 他人的資訊 | 前同事、客戶、導師的聯絡方式都不許寫 |
| 前僱主機密 / 未公開客戶名 | |

## 4. 怎麼寫（`contacts:` 欄位）

```yaml
contacts:                  # 一個渠道一行；不寫 = 預設 GitHub 私信（github-dm）
  email: you@example.com
  xiaohongshu: "@your_xhs"
  wechat_mp: 某某實驗室
  xiaohongshu_2: ...       # ← 同一渠道多個賬號：寫列表，不要造新 type
  e.g. xiaohongshu: ["@acc1", "@acc2"]
```

- 聯絡方式以 `contacts:` 為準。卡片**正文可以放一張 `## Contacts / 聯絡方式` 豎表**給人看（必須與 `contacts:` 一致，CI 認不出的郵箱 / WhatsApp 會被攔）；其餘地方不要再寫。
  （GitHub 會把 frontmatter 渲染成橫表，所以豎表放正文裡更好讀 —— 同一份內容，兩處。）
- 想讓平臺**不要**拿你的號去匹配（例如不想被國內平臺搜到），就只填 `github` 或 `website`。

## 5. 釋出前的自檢（也寫在 CONTRIBUTING）

1. `python3 scripts/validate.py resumes/<city>-<NNNN>/README.md` —— 欄位與聯絡方式格式
2. `python3 scripts/pii_scan.py resumes/<city>-<NNNN>/README.md` —— 手機號 / 身份證 / 住址 / 銀行卡是否還有
3. 問自己一句：**「這條三年後被任何人看到，我 OK 嗎？」**

## 6. 維護規則（這個庫怎麼被"維護"）

| 事項 | 規則 |
|:---|:---|
| 更新 | 本人改 `resumes/<city>-<NNNN>/README.md` 提 PR；改完 `updated_at` 寫當天、`expires_at` = +90 天 |
| 過期 | 90 天未確認 → `stale`（不刪檔，預設不進 `index.json`） |
| 下架 | `status: closed`（仍可被直鏈看到） |
| 撤回 | PR 刪檔案 或 [revoke issue](https://github.com/tntie/maosui/issues/new?template=revoke.yml)，24h 內處理 |
| 換聯絡方式 | 直接改 `contacts:`，舊的沒了就是沒了（但舊歷史仍在 git 裡 —— 見原則 1） |
| 稽核 | 維護者逐 PR 過一遍本檔案 §2–§3；新提交者每次人審，老作者自動合 |
| 違規 | 按 `GOVERNANCE.md` 處置，記臺賬（只記 handle + 原因程式碼） |

## 7. 給維護者的核對清單

- [ ] 有沒有 11 位數字、`@xx.com`、門牌、16–19 位數字
- [ ] `contacts:` 裡的 type 是否在白名單、有沒有把手機號塞進 `wechat` 的 value
- [ ] 正文裡是否還留著聯絡方式（應該只在 `contacts:`）
- [ ] 是否寫了他人聯絡方式 / 未公開客戶名
- [ ] `location` 是否只到城市一級
- [ ] 是本人提交嗎（`verified: github` / PR 作者 = handle）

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
