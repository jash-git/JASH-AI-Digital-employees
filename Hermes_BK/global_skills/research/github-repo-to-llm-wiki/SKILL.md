---
name: github-repo-to-llm-wiki
description: Archive GitHub repos into llm-wiki with mirror+curation.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [wiki, github, archive, llm-wiki, agent]
    category: research
    related_skills: [llm-wiki]
---

# GitHub Repo → LLM-Wiki 歸檔流程

## When to Use

- 用戶給出 GitHub 教學／教程／框架倉庫 URL 並要整合進 llm-wiki（「歸檔到 wiki」「收進我的知識庫」）
- 用户说「又发现一个教学 repo，照上次模式整合」
- 需要更新已歸檔倉庫（fetch 上游新版本後重建鏡像層）
- 需要對鏡像層重新精選（調整收錄規則）

把教學／教程類 GitHub 倉庫完整歸檔進使用者的 llm-wiki（`~/llm-wiki-home/<wiki>/`）：原始資料落地＋一檔一頁鏡像層＋hub 導覽＋精選＋驗證。

## 授權（重要）

**用戶已預授權（2026-12-28）**：用戶給出 GitHub 教學／教程倉庫並要求整合進 llm-wiki 時，**直接執行全流程，不要問確認問題**（包含：放哪個 wiki、收不收、精選與否）。自行按下方規則決策，做完報告即可。只有「倉庫领域與所有现有 wiki 都不搭且新領域也說不通」時才問。

先載 `llm-wiki` skill 取得 wiki 通用慣例；本 skill 是它的 repos/ 鏡像層延伸（慣例源頭＝EE-lib，2026-12-15 建立；PG-lib 於 2026-12-28 跟進）。

## Step 0 — 選 wiki（領域比對，不問用戶）

讀 `~/llm-wiki-home/*/SCHEMA.md` 的 Domain 段比對：

| 領域 | wiki |
|---|---|
| 程式開發、函式庫語法/API、**AI/Agent/LLM 開發**、框架 | PG-lib |
| 電機、電子、嵌入式、ESP 系列 | EE-lib |
| 電腦視覺（OpenCV 專書） | opencv |
| 台灣法律 | tw-law |
| 佛教／淨土 | Amitabha |

都不搭 → 依 llm-wiki skill 建新 wiki（問用戶一次 wiki 名稱即可，之後不再問）。

## Step 1 — 原始資料落地（鐵律：先落地，再建頁）

**鐵律（用戶 2026-12-28 再次強調，適用於所有 llm-wiki 整合，不限于 repos）**：任何資料（倉庫/文章/PDF/影像）整合進 wiki 時，**必須先將原始資料完整複製到本地 `raw/`**，才開始建鏡像頁或提煉頁。網路資源不一定時時存在（刪倉、私有化、站台消失、斷網），只有本地副本會留下來。**絕不能用連結或轉錄代替原始檔**。建立與更新两条路徑都適用：更新時 raw/ 本身就是本地副本（git fetch 即更新它），上游只是來源。

**版權**：用戶已確認全部素材為**自用**，無須考慮版權——完整複製、大塊收錄均無妨，不必節制或稀釋。

```bash
WIKI=~/llm-wiki-home/<wiki>
mkdir -p $WIKI/raw/repos
git clone --depth 1 <url> $WIKI/raw/repos/<repo>   # 保留 .git，日後可 fetch 更新
git -C $WIKI/raw/repos/<repo> log -1 --format='%H|%ci|%s'  # 記錄錨定
du -sh $WIKI/raw/repos/<repo>
```

- **必須含 .git**（用戶要求：原始資料全部本地保存，避免資料流失）。
- 更新 `raw/repos/MANIFEST.md`（無則新建）：倉庫、分支、commit SHA、日期、大小、更新方式（fetch+reset 指令）。
- 臨時 clone 放 /tmp，確認落地後刪除。

## Step 2 — 精選判斷（教学倉庫=default 規則，規則必須確定性）

通讀倉庫內容（至少：全部 README＋目錄結構＋抽讀正文），區分「人寫的教材內容」vs「機器生成產物」。**判斷結果寫進生成腳本的規則函式**（如 PG-lib `gen_repo_md_wiki.py` 的 `co_create_include()`），不要手動逐頁揀——日後更新重跑腳本即可，無需重新人工判斷。

**Default 收錄**（教材核心）：
- 各章／各單位的正文文件、README（≥1KB；<1KB 视为空壳排除）
- 設計文件（docs/、architecture、ADR）
- 可复用教材組件：skills/、prompts/、templates/（教學用）、範例程式的說明檔
- 中英雙版都收（教學倉庫常見；非重複翻译则去重，如有主版不收 _EN）

**Default 排除**（非教材）：
- 機器生成產物：outputs/、output_*/、*_report、sample_*、demo_result*、feedback-*、note_*、chat/聊天記錄
- 執行痕跡：.helloagents/、.notes/、執行筆記
- 應用內部檔：src/ 執行時模板、data/ 資料檔、frontend/ stub README、子目錄 README（非 docs/skills 下）
- 模板與空殼：EXAMPLE/template 專案、根級 <1KB 的 README

不確定某类檔案收不收 → 收（raw 永遠全收，鏡像層多收幾頁無害；漏收才是損失）。把最終規則＋決策依據寫進 hub 頁「精選規則」章節。

## Step 3 — 鏡像層生成（一檔一頁）

改编现成脚本（EE-lib `scripts/gen_repo_md_wiki.py` 或 PG-lib 同名，两者皆冪等：重跑前清空 `repos/<repo>/`）到新 wiki 的 `scripts/`。每个镜像页格式：

```markdown
---
title: <来源 title 或首個 # 標題，fallback 檔名>
created: <日期>
updated: <日期>
type: summary
tags: [<wiki taxonomy 內的 tags>]
sources: [raw/repos/<repo>/<原路徑>]
repo: <repo>
src_path: <原路徑>
commit: <短 SHA>
---

<原始 md 正文，剝離来源 frontmatter>

---

> 歸檔鏡像：`raw/repos/<repo>/<原路徑>`（<branch> @ <SHA>，<日期>）・[GitHub](<blob url>)
> 導覽：[[repo-<repo>]] ・ [[<主題總覽頁>]]
```

- 檔名保留原目錄結構（`repos/<repo>/<原路徑>.md`）。
- 頁尾導覽列確保每頁 ≥2 外向連結（hub＋總覽頁）。
- 剥 frontmatter 的正則小心：只剥「檔首」的 `---...---` 塊；用原始檔 head 對照驗證内容无损（詳見 Pitfalls）。

## Step 4 — hub 頁＋總覽頁＋schema

1. **hub**：`entities/repo-<repo>.md` — 歸檔資訊表（GitHub/本地路徑/分支/commit/生成脚本）、md 分佈表（各頂層目錄頁數）、章節大綱、精選規則（若有）、閱讀提示、≥2 外向連結。
2. **總覽頁**（领域是新的時）：`concepts/<domain>-overview.md` — 领域入口＋学习路径＋连回 hub。
3. **SCHEMA.md**：Domain 段加新領域條目；Tag Taxonomy 加新 tags（先加再用）；若無 repos/ 章节則新增（抄 PG-lib 版）。

## Step 5 — 导航登记

- `index.md`：Entities 加 hub 一筆；有總覽頁則 Concepts 加一筆；Repos/Archives 区块加镜像層條目（只記 hub，**鏡像頁不逐頁登記**）；bump 頁數與日期。
- `log.md`：append `## [日期] ingest | <repo> 倉庫歸檔` — 列原始資料位置、SHA、頁數、精選決策與依據、新頁面清單。

## Step 6 — 驗證（做不完不許回報完成）

1. `python3 scripts/verify_links.py`（content dirs）→ PASS。
2. 鏡像層脚本檢查：
   - 非精選區域：raw 與 mirror .md 集合 1:1（diff 為空）
   - 精選區域：kept 數正確、junk 片段 0 洩漏、**dropped 檔逐筆可解釋**（每个排除都對應到規則）
   - 每頁 frontmatter 合格、≥2 外向連結、連結目標存在
3. 抽查 1–2 頁：mirror body 與 raw 逐字節一致（`body_main.rstrip()==raw.rstrip()`）。

## 更新流程（日後重歸檔）

```bash
cd $WIKI/raw/repos/<repo>
git fetch --depth 1 origin <branch> && git reset --hard FETCH_HEAD
python3 $WIKI/scripts/gen_repo_md_wiki.py   # 冪等重建鏡像層
# 更新 MANIFEST.md 的 SHA、hub 頁 updated 日期、log.md 記 update
```

上游新增內容自動按規則收錄；只有出現新型態垃圾檔才需新增排除片段（把判斷補進腳本＋hub 規則章節）。

鐵律提醒：`git fetch` 更新的就是本地 raw/ 副本——raw/ 是真相來源，GitHub 只是上游。倉庫被刪、轉私有或網路不通時，本地副本不受影響；这也是保留 .git 的原因（可隨時 fetch 歷史更新）。

## Pitfalls（踩过的坑）

- **路徑組裝漏層**：精选规则函数内组合 raw 路徑時漏掉 repo 層級（`REPOS_DIR/<CO_DIR>/` 少 `<repo>/`）→ isfile 永远 False、去重静默失效。传绝对路径（co_root）并在验证脚本里断言「排除档逐笔可解释」才能抓到。
- **剥 frontmatter 誤判**：终端 head 輸出會被压缩显示，误以为镜像吃掉了内容；用 `execute_code` 逐字節比對 body==raw 才准。
- **index.md patch 带 `|-` 前缀**：patch 工具 context_aware 模式可能引入多余 `|`，改完必看 diff。
- **verify_links.py 不扫 repos/**：鏡像層要靠独立脚本验证（或传 --dirs，若脚本支持）。
- **孤兒頁誤報**：index.md 登记的页会被 verify_links 报 orphan（它不数 index 的内向链），是已知 false positive。
- **大倉库**：--depth 1 就夠；.git 保留是为了 fetch 更新，不是要完整历史。
