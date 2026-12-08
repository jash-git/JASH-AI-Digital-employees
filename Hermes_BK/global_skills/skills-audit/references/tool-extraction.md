# 對應工具（corresponding-tool）抽取規則

`matrix.py` 為每個技能推斷「對應工具」——它驅動的外部 CLI / API / 框架。值是 **best-effort**：能明確判定就給工具名，無法單一外部 CLI 的就給 `—`（誠實標記，不是漏抓）。

## 資料來源（依序檢查）
從該技能的 SKILL.md 取文字，順序與優先權：
1. frontmatter `description`、`compatibility`、`dependencies`
2. body 前若干行（`description` 沒提到工具時）
3. 家族特例（見下）

## 家族 shortcuts（直接給定值，不靠正規式）
- 名稱含 `comfyui`／描述含 `comfy` → `ComfyUI API / comfy-cli`
- 名稱以 `github` 開頭 → `gh / GitHub API`

## 偵測管道（由強到弱）
1. **dependencies**：取第一個像命令/框架的 dep（排除 `openai`、`python`、`torch` 等泛用函式庫）。
2. **已知 token 掃描**：在全文找 KNOWN_TOOLS 清單中的命令／服務名（如 `gh`、`hf`、`vllm`、`yt-dlp`、`spotify`、`curseforge`、`pymupdf`…）。
3. **`via X`**：抓 via 後的名詞片語，但限 ≤3 字、不含動詞/停用詞。
4. **`X CLI`／`x.cli`**。
5. **`X API`**（避免所有格 `'s`）。
任一管道回傳通過 `valid_tool()` 驗證的值即止。

## valid_tool() 驗證規則（保持值乾淨的關鍵）
- 長度 <3 字或 >4 字 → 拒。
- 含 STOP_WORDS（the/a/in/to/no/is/and/run/open/tools/web/url/make/build…）→ 拒。
- **永不回響技能名**：若取值等於或含技能名的長片段（≥6 字），拒。（例：`subagent-driven` 來自 `plan`／`writing-plans` 正文 → 拒。）
- **多字詞限白名單**：含空格的取值只接受已知產品名（`chrome devtools protocol`、`twozero mcp`、`yahoo finance api`、`comfyui api`、`headless emulator`…），其餘多字詞片語一律拒。（這擋掉 `creative constraints`、`natural-language prompts`、`gateway RPC` 等描述性片語。）
- 全大寫縮寫（≥3 字）保留，但單字 `API` 太泛 → 拒。
- 純小寫單字：有大小寫混合／連字號／數字／長度≥5 才保留；短普通名詞（`the`、`in`、`points`、`plain`、`bridge`）→ 拒。

## 已知盲點（`—` 是正確的）
方法論／分析／自建流程類技能通常沒有單一外部 CLI，給 `—` 而非硬塞：如 `kanban-orchestrator`、`merge-reconciler`、`multi-dimensional-analysis`、`project-backup`、`writing-plans`、`profile-sync`、`webhook-subscriptions`。

## 要改的時候
若某個值明顯錯誤，先 `read_file` 該技能的 SKILL.md 確認它實際驅動什麼，再決定：
- 是漏偵測 → 把正確 token 加進 `matrix.py::KNOWN_TOOLS`（或 dependencies 管道）。
- 是誤抓描述詞 → 把該片語/動詞加進 `STOP_WORDS` 或多字詞拒絕條件。
改完重跑 `matrix.py`，並用本檔的驗證規則檢查沒有引入新垃圾值。
