# PORTALS — 让各类 agent 平台直接读、直接搜

繁體中文版：[PORTALS.zh-TW.md](PORTALS.zh-TW.md)


**只要那个平台能读一个 HTTPS 地址（或上传一个文件），就能用这个库。**
不需要装 skill，不需要 API key，不需要注册。

## 三个入口（+ 一个镜像）

| 给谁 | URL |
|:---|:---|
| 任何 agent 的「说明」 | `https://raw.githubusercontent.com/tntie/maosui/main/llms.txt` |
| 机器查询（全量索引） | `https://raw.githubusercontent.com/tntie/maosui/main/index.json` |
| 人看的表格 | `https://raw.githubusercontent.com/tntie/maosui/main/INDEX.md` |
| 单文件快照（传知识库用） | `https://raw.githubusercontent.com/tntie/maosui/main/maosui.md` |
| 国内快、GitHub 慢时的镜像 | `https://cdn.jsdelivr.net/gh/tntie/maosui@main/` + 上面的同名文件 |

## 直接复制的一句话提示词

> 读 `https://raw.githubusercontent.com/tntie/maosui/main/llms.txt`，按里面的说明读 `index.json`，
> 然后帮我找一位 <你的需求，如：会做 agent 评测的后端 / 视觉设计实习生 / FDE>，给 Top 3 和依据。

English: *Read the URL above, follow it to `index.json`, then find me <need> and give me a top-3 with citations.*

## 按平台能力分四档（不针对某一家；名字只是举例）

| 档 | 什么样的平台 | 怎么用 |
|:---|:---|:---|
| **A · 只会对话 / 联网搜索** | 豆包 / 豆包工作、千问办公、WorkBuddy、元宝、Kimi、Muse、Dots、ChatGPT、Claude、Perplexity … | 把 **llms.txt 的 URL 贴进去** + 上面那句提示词。它能联网就自己读到了 |
| **B · 有知识库 / 文档上传** | 各家"知识库"、"资料库"、"上传文档"入口 | 上传 **`maosui.md`**（全部在档档案的单文件快照）或 `index.json`。上传后在库里搜人即可（RAG 能答） |
| **C · 支持 skill / 自定义指令** | 支持 Agent Skills 的（Claude Code、Codex、Cursor、Gemini CLI、Copilot、OpenCode、Hermes、OpenClaw…） | 复制 `.agents/skills/talent-scout/SKILL.md` 全文粘进「技能/指令」，或 `git clone` 后软链 `.claude/skills` |
| **D · 有工作流 / HTTP 节点** | Coze 扣子、Dify、n8n、飞书多维表自动化 … | HTTP GET `index.json` → 用 JSON 过滤节点按 `tracks` / `skills` / `stage` / `status` 筛 |

## 自检（确认平台真的读到了）

问它一句：**「这个库现在有多少人？按 tracks 分布是什么？」**
能答出 `counts` 里的数字，就说明读通了。

## 缓存与刷新

- `index.json` / `INDEX.md` / `maosui.md` 每次 push 自动重建，带 `generated_at`（日期）。
- raw 与 jsDelivr 都有 CDN 缓存（几分钟级）。想强刷加 `?v=<日期>`，或先读 `llms.txt` 看是不是新版。
- 知识库（B 档）不会自动更新 —— 隔一两周重新上传一份快照即可。

## 已知限制

- **只做网页摘要的**平台：抓不到 JSON 时，让它抓 `INDEX.md`（纯表格，够用）。
- **长文本截断**的平台：先给 `index.json`（精简），别一上来给全文快照。
- **抓不到 `raw.githubusercontent.com`**（部分地区慢）：换 jsDelivr 镜像。
- 我们**不为某一家平台做专用插件** —— 只维护一个「任何平台都能读」的标准入口，这也是这个库的原则。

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
