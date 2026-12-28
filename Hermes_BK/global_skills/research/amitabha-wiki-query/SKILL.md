---
name: amitabha-wiki-query
description: 淨土宗/佛教/阿彌陀相關問題：查 Amitabha wiki 再回答，附 CBETA 出處。
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [wiki, buddhism, pureland, query]
    category: research
---

# Amitabha 淨土Wiki查詢

## When to Use

## 觸發條件
用戶提到 佛教、淨土、淨土宗、阿彌陀、極樂世界、念佛法門 等主題並提出問題時，
即使用戶沒有明說「用 wiki」，也應先查本 wiki 再回答（wiki 沒有覆蓋的主題才用外部搜尋，並註明）。
用戶明確下令形式：「用 Amitabha wiki 查：…」「淨土wiki問：…」「查淨土wiki …」。

## Wiki 位置
`/home/vblinux/llm-wiki-home/Amitabha`
（注意：不是 llm-wiki 技能預設的 WIKI_PATH，以本路徑為準）

## 查詢流程（先 orient 再查）
1. 讀 `SCHEMA.md`（慣例）、`index.md`（目錄）、`log.md` 末 30 行（近期活動）。
2. 從 index.md 找相關頁；100+ 頁規模，再用 search_files 搜關鍵詞補漏。
3. 讀相關頁（concepts/ entities/ comparisons/ texts/ 書目卡）。
4. 綜合回答，標明引用自哪些 [[page]]。
5. 有價值的答案（比較、深度綜合）回存 `queries/`，登記 index.md，append `log.md`（action: query）。
6. 追問同一主題時：在原 queries/ 頁內新增章節（含日期補記），不另立新頁；同步更新 log.md。
7. 回存前自校：新寫內容逐句檢查簡體／異體殘字（用戶曾两次要求全繁體，如 争→爭、两→兩、几→幾、解説→解釋）。
8. 引用 wiki 頁以外的經文時：到 `raw/cbeta-xml/Txxxx.xml` 用 pb/lb 標記驗證頁欄行，方法見 `references/cbeta-xml-引用驗證.md`；不可憑記憶或轉述補行號（引文文字亦同——必逐字取自 XML/SAT 檔）。手寫頁沿用的頁欄行也要重驗（2026-12-27 實測約 40 處誤）；修正時同步改上游 concepts/ entities/ 頁。
9. 通用程序細節（回存、lint、frontmatter 規範）依 `llm-wiki` 技能。
10. lint 陷阱：`scripts/verify_links.py` 預設只解析 entities/concepts/comparisons/queries 四目錄的檔名，指向 texts/ 書目卡的連結會全數誤報 broken；须加 `--dirs entities,concepts,comparisons,queries,texts`。且**必傳明確 wiki 路徑**（`verify_links.py . --dirs ...`）——不傳時預設 root 會掃到 llm-wiki-home 下其他 wiki（實測掃出 11834 頁、全是法律 wiki 的既有斷鏈雜訊）（2026-12-27實測）。
11. D 段近代著述 PDF 自 2026-12-27 起本地保存於 `raw/modern-pdf/`（含 SHA256SUMS，限個人研讀）；卡片 status: pdf-local。CBETA XML 來源倉＝cbeta-org/xml-p5 GitHub（raw.githubusercontent.com 直連，檔頭 title/author/extent 為權威標題）。倉內各藏字母含義見倉根 canons.json（T大正/X卍續/J嘉興/K麗藏/L清藏/N南傳/TX太虛/Y印順/CC選集/ZW藏外…）。
12. 日本淨土典籍（大正藏83-85冊日本撰述部）不在 CBETA xml-p5 倉，來源＝SAT（東京大學 21dzk.l.u-tokyo.ac.jp/SAT）：文本層請求 `ddb-sat2.php?mode=detail&useid=Txxxx_`（結尾底線、無頁碼）單請求回全文；行標記 Txxxx_.卷.頁碼欄行。已入庫 raw/t83-sat/ 37部（cards 由 generate_texts.py 自動掃描生成，status: sat-text）。全索引＝SAT2018/master30.php（JSON，data-n="id_卷" 可 parse）。
13. 用戶 standing 指示（2026-12-27）：自學無商用、無版權疑慮——**凡可直接下載的原始檔（XML/PDF/DOC/全文）一律立即下載入庫**，不得只留外部連結；下載後驗證（XML檔頭標題、PDF sha256、頁碼連續性）並更新 manifest/卡片/index/log。

## 本 wiki 專屬規則（出自其 SCHEMA.md，回答時必須遵守）
- 引用格式：《經名》Txxxx，CBETA p.卷頁欄行（例：T0360 p.0268a26）。
- 四層隔離：經（佛說）／論／祖師注疏／近代著述分層標註，不得把白話導讀當原典。
- 宗派見解不同時並列（如五逆十惡之排除說 vs 攝受說），不合併成單一結論。
- 不可編造：查不到就說查不到；linked 失效以 ID 回查 CBETA。
- 題署標「傳」者＝傳統說法或有爭議；confidence: medium/low 的頁要轉述其不確定性。
- texts/ 為生成頁不手改；raw/ 唯讀。
- CBETA 資料限非營利學術使用；D 段近代著述限個人研讀。

## 用戶偏好
- 用繁體中文、白話解釋；用戶說「看不懂」時給具體例子而非堆積名相。
- 回答格式：先結論、再分層引證（經／論／注疏標出處）、最後白話總結＋「已存檔回 wiki」路徑。
