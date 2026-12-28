# PORTALS — 讓各類 agent 平臺直接讀、直接搜

简体中文版：[PORTALS.md](PORTALS.md)


**只要那個平臺能讀一個 HTTPS 地址（或上傳一個檔案），就能用這個庫。**
不需要裝 skill，不需要 API key，不需要註冊。

## 三個入口（+ 一個映象）

| 給誰 | URL |
|:---|:---|
| 任何 agent 的「說明」 | `https://raw.githubusercontent.com/tntie/maosui/main/llms.txt` |
| 機器查詢（全量索引） | `https://raw.githubusercontent.com/tntie/maosui/main/index.json` |
| 人看的表格 | `https://raw.githubusercontent.com/tntie/maosui/main/INDEX.md` |
| 單檔案快照（傳知識庫用） | `https://raw.githubusercontent.com/tntie/maosui/main/maosui.md` |
| 國內快、GitHub 慢時的映象 | `https://cdn.jsdelivr.net/gh/tntie/maosui@main/` + 上面的同名檔案 |

## 直接複製的一句話提示詞

> 讀 `https://raw.githubusercontent.com/tntie/maosui/main/llms.txt`，按裡面的說明讀 `index.json`，
> 然後幫我找一位 <你的需求，如：會做 agent 評測的後端 / 視覺設計實習生 / FDE>，給 Top 3 和依據。

English: *Read the URL above, follow it to `index.json`, then find me <need> and give me a top-3 with citations.*

## 按平臺能力分四檔（不針對某一家；名字只是舉例）

| 檔 | 什麼樣的平臺 | 怎麼用 |
|:---|:---|:---|
| **A · 只會對話 / 聯網搜尋** | 豆包 / 豆包工作、千問辦公、WorkBuddy、元寶、Kimi、Muse、Dots、ChatGPT、Claude、Perplexity … | 把 **llms.txt 的 URL 貼進去** + 上面那句提示詞。它能聯網就自己讀到了 |
| **B · 有知識庫 / 文件上傳** | 各家"知識庫"、"資料庫"、"上傳文件"入口 | 上傳 **`maosui.md`**（全部在檔檔案的單檔案快照）或 `index.json`。上傳後在庫裡搜人即可（RAG 能答） |
| **C · 支援 skill / 自定義指令** | 支援 Agent Skills 的（Claude Code、Codex、Cursor、Gemini CLI、Copilot、OpenCode、Hermes、OpenClaw…） | 複製 `.agents/skills/talent-scout/SKILL.md` 全文粘進「技能/指令」，或 `git clone` 後軟鏈 `.claude/skills` |
| **D · 有工作流 / HTTP 節點** | Coze 釦子、Dify、n8n、飛書多維表自動化 … | HTTP GET `index.json` → 用 JSON 過濾節點按 `tracks` / `skills` / `stage` / `status` 篩 |

## 自檢（確認平臺真的讀到了）

問它一句：**「這個庫現在有多少人？按 tracks 分佈是什麼？」**
能答出 `counts` 裡的數字，就說明讀通了。

## 快取與重新整理

- `index.json` / `INDEX.md` / `maosui.md` 每次 push 自動重建，帶 `generated_at`（日期）。
- raw 與 jsDelivr 都有 CDN 快取（幾分鐘級）。想強刷加 `?v=<日期>`，或先讀 `llms.txt` 看是不是新版。
- 知識庫（B 檔）不會自動更新 —— 隔一兩週重新上傳一份快照即可。

## 已知限制

- **只做網頁摘要的**平臺：抓不到 JSON 時，讓它抓 `INDEX.md`（純表格，夠用）。
- **長文字截斷**的平臺：先給 `index.json`（精簡），別一上來給全文快照。
- **抓不到 `raw.githubusercontent.com`**（部分地區慢）：換 jsDelivr 映象。
- 我們**不為某一家平臺做專用外掛** —— 只維護一個「任何平臺都能讀」的標準入口，這也是這個庫的原則。

---

## English

Any agent that can fetch an HTTPS URL can use the pool — no skill install, no API key, no
sign-up. Give it `llms.txt` (the map), or `index.json` (the data), or upload `maosui.md`
(single-file snapshot) into a knowledge base. Per-capability recipes:

| Tier | Platform kind (examples) | How |
|:---|:---|:---|
| **A · chat / web search only** | Doubao, Qwen Office, WorkBuddy, Yuanbao, Kimi, Muse, Dots, ChatGPT, Claude, Perplexity … | paste the `llms.txt` URL + the one-line prompt above |
| **B · knowledge base / file upload** | any "knowledge base" uploader | upload `maosui.md` or `index.json` |
| **C · skills / custom instructions** | Agent-Skills clients (Claude Code, Codex, Cursor, Gemini CLI, Copilot, OpenCode, Hermes, OpenClaw) | paste `.agents/skills/talent-scout/SKILL.md` |
| **D · workflow / HTTP node** | Coze, Dify, n8n, Feishu automations | `HTTP GET index.json` → filter on tracks/skills/stage/status |

Self-check: ask it "how many people are in the pool, and by track?" — if it answers from `counts`,
it read it. Caching: files carry `generated_at`; raw/jsDelivr are CDN-cached for minutes; a
knowledge base will not auto-refresh — re-upload the snapshot every week or two.
We do **not** build platform-specific plugins: one standard, readable-by-anything entry point.
