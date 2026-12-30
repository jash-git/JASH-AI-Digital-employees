# VPOS 多執行緒崩潰修復模式庫（偶發無聲閃退類）

## 症狀類別
操作觸及「外卖訂單靜態資料源」（如點點食接單）時，程式偶發無聲死亡、無錯誤視窗。根因模式必為 = 多執行緒競態（同一組 static 被三方無鎖读写）+ 無全域例外保護（.NET：任何執行緒未捕捉例外 = process 終止）。

## 三存取方拓扑（本程式碼庫的固定模式）
1. **UI 執行緒計時器重建**：`System.Timers.Timer`(100ms) → timer_main → GetAllOrders2Var：兩腳式指派 `field = null; field = GetDataTable(...)` + 物件整體替換 `VTSTOREAPI.m_xxx = new ...; .data = new List<>()`。
2. **SyncThread 背景**：`AutoReceiveOrder()` async void 每 2 秒 — continuations 跑在 thread pool（無 SynchronizationContext），读写同一組 static，還呼叫 UI popup API。
3. **手動點擊**：`async void` 按鈕處理函數 — await  suspension（對話框）之後繼續使用可能已被替換的靜態狀態。

## 修復菜單（只加保護層、商業邏輯零變更；依序套用）
1. 兩腳式指派 → `var local = GetDataTable(...); Volatile.Write(ref field, local);`
2. 物件整體替換 → 先在局部變數組裝完整新物件（含 List 填滿），再一次性 `Volatile.Write(ref field, newObj)` 原子換入。前提：確認是 field 非 property（property 不能 ref → 改 Interlocked.CompareExchange）。
3. 非同步互斥（手動/背景雙路徑序列化）→ `SemaphoreSlim(1,1)` + `await WaitAsync()` + try/catch/finally Release。**async 方法嚴禁改用 lock**：monitor 不跨 await，互斥在 suspension 點無聲失效，製造虛假安全感。
4. 過期索引 → 本地哨兵 `int intLocalIndex = -1`，首次索引使用前強制驗證 `(idx < 0 || list == null || idx >= list.Count)`，失敗 → LogFile + 用户提示 + 安全 return。若仍保留對共用 `m_intIndex` 的寫入，所有背景讀端必須自行邊界驗證（不可信任寫端）。
5. 背景发起的 UI 呼叫 → 所有 `ExternalPopup.*` 包 `await Dispatcher.UIThread.InvokeAsync(async () => await ...)`。
6. async void 方法體 → 全方法 try/catch + LogFile.Write（否則例外 = process 死亡）。
7. 旗標 false→true 還原 → try/finally（否則一次例外就卡死旗標、功能永久失效）。
8. 全域例外緩衝（Program.cs）三層 + 最後防線，全部寫 LogFile：
   - `AppDomain.CurrentDomain.UnhandledException`（僅證據保全，無法阻止終止）
   - `TaskScheduler.UnobservedTaskException` → log + `e.SetObserved()`
   - Avalonia 11：`Avalonia.Threading.Dispatcher.UIThread.UnhandledException`（event args `DispatcherUnhandledExceptionEventArgs` 有 `.Exception`/`.Handled`；Handled=true 策略需使用者決定）
   - `StartWithClassicDesktopLifetime` 包 try-catch 作最後防線

## 驗證配方：Per-Method Raw Reference Audit
全檔 grep 計數會掩蓋「哪些方法還有 raw 靜態讀取」。正確做法：用 brace-bounded 抽取方法本體（Python `open(..., newline='')` 防陷阱50 的 universal newlines），逐方法計數 raw 存取模式（`VTSTOREAPI.m_xxx.data[`、`field.Select(`、`[m_intIndex]`）。範圍外方法仍有 raw 讀取 → 列為 QA 報告 follow-up，不擅自擴充範圍。本程式碼庫已知同構殘留：FinishOrder（被背景呼叫）、TakeawayOrderList/TakeawaysDetail（uber/foodpanda 路徑）、SetButtonText。

## 跳脫
DataTable.Select filter 表達式：單引號 → 兩個單引號（`s.Replace("'","''")`）。注意 `VP_Convert.ReplaceSQLChar` 是「刪除」字元（含 =、逗號、括號）而非跳脫，不適用 DataTable 表達式跳脫——复用前先確認實作。
