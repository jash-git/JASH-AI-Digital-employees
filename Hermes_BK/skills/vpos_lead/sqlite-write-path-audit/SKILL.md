---
name: sqlite-write-path-audit
description: Audit FIFO vs direct DB write paths; risk verdicts + tables.
tags: [vpos-avalonia, sqlite, audit, dblib]
---

# SQLite Write-Path Audit — FIFO vs 直接寫入風險評估

Trigger: 使用者要求整理「哪些函數走 FIFO、哪些是直接操作」、或要求評估「本質上應該直接寫入 DB 卻用 FIFO」的邏輯流程風險、或委派任何非同步寫入層/資料存取正確性審計。純分析任務：嚴禁改 .cs；修復一律經 `vpos-delegation-workflow` 派 vpos_core。

## 六個審計維度（每次全覆蓋，缺一即報告不完整）
1. **執行緒生命週期歸屬**：追每個 writer 執行緒的 Start()/Stop() 全部呼叫點。任何「可能觸發 Stop() 而無對應保證之 Start()」的路徑（登出/重登/關燈共用 static 欄位時最常見）＝該 session 所有佇列寫入無聲永久遺失——時序相依、間歇性、極難重現，屬最高優先。
2. **佇列順序保證**：多佇列層中排空順序 ≠ 入列順序。逐業務流程比對「入列順序 vs 排空順序」；標出消費者執行緒（上傳/同步緒）可能讀到「較晚排空的佇列所生產的资料列」的流程。
3. **Transaction 邊界**：N 條入列逐條執行＝N 個獨立交易；批次中途失敗時前面已 Commit 不回滾。找出需要原子性的多 SQL 邏輯單元——表重建序列（RENAME→CREATE→INSERT SELECT→DROP→INDEX）是經典最壞案例。
4. **寫後讀 race**：FIFO 寫入後呼叫端或消費者立即回讀 DB。若實際讀的是記憶體變數而非 DB，標記為「被掩護（latent）」而非「安全」。
5. **關機排空上限**：Stop() 通常只等固定小視窗（如 30×10ms）；積壓超過上限＝關機/重登時丟寫入。
6. **鎖一致性**：哪些路徑持共用 DB 鎖、哪些依賴 WAL+BusyTimeout；把安全前提寫進報告，而非假設讀者知道。

## 判定分類（每個發現必標）
- 🔴 **LIVE** — 目前會造成資料遺失/損毀。P0。
- 🟠 **DORMANT** — 已定義但 **0 呼叫端**（grep 實測確認）。現無害、修復成本極低（[Obsolete]/刪除），但是未來呼叫端的陷阱。
- 🟡 **LATENT** — 現在正確，未來維護者改動即爆。
- ⚠️ **可議** — 設計取捨（如非原子批次已被 ON CONFLICT 冪等緩解）；文件化取捨，不未經使用者同意就「修」。
- ✅ **正確** — 寫明正確原因，防止未來審計過度修正。

## 交付格式（使用者偏好 — 強制）
- 交付物是 **markdown 文件（表格）**，不是只在chat回覆：lead 分析 → `docs/TASK-XXX-*.md`；QA 審計 → `review-reports/review-TASK-XXX-*.md`。chat 回覆＝精簡摘要＋絕對路徑。使用者會中斷冗長过程敘述直接索取文件——早點產出檔案。
- 主表欄位：`# | SQL存取情境 | 檔案:行號 | 使用函數 | 操作路徑(FIFO/直接-有鎖/直接-無鎖) | 判定 | 問題說明 | 建議`。
- 必含：TL;DR 風險表、逐維度結論、優先級表（P0-P3）、grep 計數驗證段，以及「應該直接寫入卻走 FIFO」清單 **與**「FIFO 是用對的、別動」清單（雙向，防過度修正）。

## 方法
- 派單前預掃描：Python os.walk + regex 算每檔命中數（vboxsf 全樹操作慢/不可靠——見 vpos-delegation-workflow 陷阱47）；計數放進派單 context 當「約數」，子代理會自行實測修正（以子代理實測為準）。
- 交付物獨立驗證（陷阱37）：`ls -la` + 自己 grep 計數 + 對每個 ❌ 判定用 sed/grep 抽查其引用行號屬實。
- 每個 ❌/⚠️ 判定必附檔案:行號證據；純靜態分析結論標「待 runtime 確認」並附重現步驟給使用者。
