---
name: subagent-delegation
description: Managing subagent delegation, cron monitoring, definition of done verification, and manual progress checks in CLI environments.
---

# Subagent Delegation & Monitoring

派單給子代理後，必須建立 Cron 監控排程與執行 Definition of Done 實體寫入驗證，這是鐵律。

## 核心流程

1. **派遣子代理** → `delegate_task()` 取得 `delegation_id`（大任務請先執行微步拆分 Micro-Tasks）
2. **立即建立 Cron 監控** → `cronjob(action='create', schedule='every 3m')`
   - **repeat 動態調整**: 
     - 簡單修復（≤5 處修改，如本次 TASK-015）→ `repeat=3`（約 9 分鐘內完成）
     - 中等任務（5~20 處修改）→ `repeat=6`（約 18 分鐘）
     - 大型重構（>20 處或跨檔案 cascade）→ `repeat=10`（約 30 分鐘）
   - 監控內容：檢查子代理狀態、檔案修改痕跡、是否卡死
   - 連續 3 次（約 9 分鐘）無進度 → 終止並重新派遣或改用 execute_code
3. **完成驗證與 QA 閉環** → 審查子代理提交之 `ls -la` 與 `grep` 結果，確認實體寫入後轉 QA[cite: 5, 7]

## 手動檢查子代理進度的模式

當 Cron 回報無法自動送達時（CLI/TUI 環境限制），改用以下模式：

### 步驟 1：檢查檔案修改痕跡與時間戳記
```bash
ls -la <target_file>          # 比對修改時間是否為最新與檔案大小[cite: 5, 7]
git status <target_file>      # 確認是否有未提交修改
```

## 委派節奏鐵律 (P1~P6, 2026-12-29 借鏡 VPOS TASK-038 使用者反馈)
- **P1 零寫入告警線**：子代理 >10 分鐘未寫入目標檔（mtime 未變）→ 立即 steer 催落盤，不等三振門檻、不等使用者問。
- **P2 警報即行動**：異常訊號出現的當輪就 action（steer/stop+重派/接管），嚴禁「再觀察一輪」；正常回報不轉發使用者。
- **P3 工單粒度=檔案級**：一張單最多 1 檔（≤3 修改點），多檔拆 sequential 單。
- **P4 里程碑主動回報**：①派單 ②首次落盤 ③dev完成+lead驗證 ④QA verdict——四個里程碑主動報，附「下一步+預期時間」，不允許只回「等待中」。
- **P5 禁止探索條款**：大檔工單只讀指定行號範圍，patch 逐點套用，禁止自寫腳本整檔改寫。
- **P6 先導式 steer**：大單 T+15 分鐘未落盤即主動下「開始寫入」steer。
詳見 vpos-delegation-workflow / jl-delegation-workflow 的「委派節奏鐵律」 sections。