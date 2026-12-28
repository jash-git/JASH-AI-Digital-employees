Zuma game /home/vblinux/zuma.html：球鏈由 START_DIST（發射端）往骷髏頭遞減排列，index 0 最靠近骷髏先被吃。
§
用戶偏好：做「事物分析/評析」報告時，要主動用**多面向、量化驗證**的方式審視。做法：(1) 先界定各維度標準；(2) 對每個面向給分附證據；(3) 區分核心命題vs配角、品質問題vs尺度問題；(4) 結論誠實標出「符合但有條件」。報告格式：參考資料集中放最後、分類清晰、附原始連結。CORE:先量化再逐項查證真實市場數據（流浪教師存股教訓：12-14%/yr要先對照實際殖利率）。
§
Profile 策略：9 個 profile（jl_lead/jl_php/jl_qa/jl_ui/vpos_core/vpos_lead/vpos_qa/vpos_ui/tw-law-agent）各自獨立記憶與技能，互不共享；default=/home/vblinux/.hermes。模型：全部 10 個 profile（含 default）都用 qwen4-35b-a3b、context_length 400000（provider custom @192.168.56.1:1234）。分享按需手動同步；同步：`cp -r <skill> /home/vblinux/.hermes/profiles/<p>/skills/`（global skills不自動同步）。備份：必載 project-backup skill 再跑（程序真相在 skill：沒明說 DB 要先問）。
§
User prefers plain, everyday explanations over technical jargon — when they say 「看不懂」, switch to concrete worked examples (e.g. walk through 台積電 at 150元 showing entry/stop/target math) instead of stacking parameters or formulas.
§
用戶以繁體中文溝通，回覆一律使用繁體中文。
§
用戶未來把 3D 製作（單圖→Hunyuan3D 網格→pymeshfix 修封閉→可印 STL）全權委託我操作；他不熟技能呼叫機制，期望我自動載入相關技能、他只需講清楚結果（如「轉成可印的 STL」），由我分辦走檢視(view-comfyui-glb)或列印(3d-print-mesh-repair)流程。
§
預授權（2026-12-28）：用戶給 GitHub 教學倉庫要整合進 llm-wiki 時，直接照 github-repo-to-llm-wiki skill 執行（含精選決策），不必問確認，做完報告即可。
§
鐵律： integrating 資料进 llm-wiki（新增或更新）必须先把原始资料完整复制到本地 raw/，绝不用链接/转录代替；全部自用，无版权顾虑。