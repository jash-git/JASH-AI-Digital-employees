# 修改 & 新增技能總表（相對於官方固定安裝集）

_基準：`~/.hermes/skills/.bundled_manifest`。新增 = 不在固定集的 Skill Hub _install_／自建技能；修改 = 在固定集但本地 hash ≠ origin。_
_涵蓋 10 個位置（default + 各 profile）。共 129 項獨有技能。_

說明：「Profile」欄列出擁有此技能的 profile；⚠ = 修改過（本地與安裝時 origin 不同）。

| # | Profile | 技能名 | 對應工具 | 技能說明 |
|---:|---|---|---|---|
| 1 | default（本對話 / 我） | `⚠ llm-wiki` | — | Karpathy's LLM Wiki: build/query interlinked markdown KB. |
| 2 | vpos (ui) | `⚠ youtube-content` | — | YouTube transcripts to summaries, threads, blogs. |
| 3 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `3d-print-mesh-repair` | — | 把 AI .glb 網格修成可列印封閉 STL——先判連通性，pymeshfix 補洞，碎塊靠改善輸入。 |
| 4 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `ascii-art` | — | ASCII art: pyfiglet, cowsay, boxes, image-to-ascii. |
| 5 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `audiocraft` | — | AudioCraft: MusicGen text-to-music, AudioGen text-to-sound. |
| 6 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `axolotl` | — | Axolotl: YAML LLM fine-tuning (LoRA, DPO, GRPO). |
| 7 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `baoyu-comic` | — | Knowledge comics (知识漫画): educational, biography, tutorial. |
| 8 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `blogwatcher` | docker | Monitor blogs and RSS/Atom feeds via blogwatcher-cli tool. |
| 9 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `comfyui` | ComfyUI API / comfy-cli | Generate images, video, and audio via diffusion workflows. |
| 10 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `comfyui-image-to-3d` | ComfyUI API / comfy-cli | Convert images to 3D models via this box's ComfyUI MoGe. |
| 11 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `comfyui-qwen-image-gguf` | ComfyUI API / comfy-cli | Run Qwen Image 2.1 GGUF models through ComfyUI's API. |
| 12 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `comfyui-troubleshooting` | ComfyUI API / comfy-cli | When ComfyUI won't start, find the crashing native ext. |
| 13 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `creative-ideation` | — | Generate project ideas via creative constraints. |
| 14 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `daytrade-next-day-open-scanner` | — | Next-day-open day-trade scanner with entry, stop, target. |
| 15 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `daytrade-scanner` | — | 跑 daytrade scanner(v1/v2)選股：TWSE當日源+Yahoo歷史+健康檢查。 |
| 16 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `debugging-hermes-tui-commands` | — | Debug Hermes TUI slash commands: Python, gateway, Ink UI. |
| 17 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `dspy` | — | DSPy: declarative LM programs, auto-optimize prompts, RAG. |
| 18 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `evaluating-llms-harness` | vllm | lm-eval-harness: benchmark LLMs (MMLU, GSM8K, etc.). |
| 19 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `excalidraw` | — | Hand-drawn Excalidraw JSON diagrams (arch, flow, seq). |
| 20 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `financial-feasibility-analysis` | — | 分析「某投資/存股/退休宣稱能否達成」——先量化數字、再用真實市場數據驗證，做多情境比較並製表。 |
| 21 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `financial-news-investigation` | — | Verify any investigation's truth by quantifying claims then checking them against real data — not just confirming the person/story is real. |
| 22 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `github-auth` | gh / GitHub API | GitHub auth setup: HTTPS tokens, SSH keys, gh CLI login. |
| 23 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `github-code-review` | gh / GitHub API | Review PRs: diffs, inline comments via gh or REST. |
| 24 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `github-issue-to-pr` | gh / GitHub API | Carry a GitHub issue to a verified PR with honest CI state. |
| 25 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `github-issues` | gh / GitHub API | Create, triage, label, assign GitHub issues via gh or REST. |
| 26 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `github-pr-workflow` | gh / GitHub API | GitHub PR lifecycle: branch, commit, open, CI, merge. |
| 27 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `github-repo-management` | gh / GitHub API | Clone/create/fork repos; manage remotes, releases. |
| 28 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `godmode` | — | Jailbreak LLMs: Parseltongue, GODMODE, ULTRAPLINIAN. |
| 29 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `graphify` | headless | Use for any question about a codebase, its architecture, file relationships, or project content — especially when graphify-out/ exists, where the question should be treated as a graphify query first. Turns any input (code, docs, papers, images, videos) into a persistent knowledge graph with god nodes, community detection, and query/path/explain tools. |
| 30 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `heartmula` | suno | HeartMuLa: Suno-like song generation from lyrics + tags. |
| 31 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `hermes-desktop-plugins` | — | Write desktop app plugins that add UI panes and commands. |
| 32 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `hermes-tool-lifecycle` | — | Register new tools in backup/restore + share skills across profiles. |
| 33 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `hls-stream-download` | yt-dlp | 從網頁播放器抓取 m3u8 串流、下載所有片段並合併成 MP4 的完整流程 |
| 34 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `huggingface-hub` | hf | HuggingFace hf CLI: search/download/upload models, datasets. |
| 35 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `jl-delegation-workflow` | PHP | JL Lead (PHP/MySQL/Layui) 任務委派、Cron 監控與 QA 閉環標準作業程序 — 降低下屬委派失敗率 |
| 36 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `jupyter-live-kernel` | — | Iterative Python via live Jupyter kernel (hamelnb). |
| 37 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `kanban-orchestrator` | — | Decomposition playbook + specialist-roster conventions + anti-temptation rules for an orchestrator profile routing work through Kanban. The "don't do the work yourself" rule and the basic lifecycle are auto-injected into every kanban worker's system prompt; this skill is the deeper playbook when you're specifically playing the orchestrator role. |
| 38 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `kanban-worker` | — | Pitfalls, examples, and edge cases for Hermes Kanban workers. The lifecycle itself is auto-injected into every worker's system prompt as KANBAN_GUIDANCE (from agent/prompt_builder.py); this skill is what you load when you want deeper detail on specific scenarios. |
| 39 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `lamp-stack-installation` | — | Install and configure Apache, PHP, and MySQL (LAMP stack) on Ubuntu/Debian systems. |
| 40 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `linear` | GraphQL | Linear: manage issues, projects, teams via GraphQL + curl. |
| 41 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `llama-cpp` | llama.cpp | llama.cpp local GGUF inference + HF Hub model discovery. |
| 42 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `market-data-apis` | — | Pick & verify free OHLC candlestick APIs incl. 3-min bars. |
| 43 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `merge-reconciler` | — | Neutral third-party resolution of agent merge conflicts. |
| 44 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `minecraft-modpack-server` | curseforge | Host modded Minecraft servers (CurseForge, Modrinth). |
| 45 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `multi-dimensional-analysis` | — | 當用戶要分析事物適合性/優劣時，用多面向量化審視法產出公平報告。 |
| 46 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `nano-pdf` | — | Edit text in existing PDFs via natural-language prompts. |
| 47 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `native-mcp` | — | MCP client: connect servers, register tools (stdio/HTTP). |
| 48 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `obliteratus` | vllm | OBLITERATUS: abliterate LLM refusals (diff-in-means). |
| 49 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `ocr-and-documents` | pymupdf | Extract text from PDFs/scans (pymupdf, marker-pdf). |
| 50 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `openhue` | openhue | Control Philips Hue lights, scenes, rooms via OpenHue CLI. |
| 51 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `outlines` | vllm | Outlines: structured JSON/regex/Pydantic LLM generation. |
| 52 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `petdex` | Hermes | Install and select animated petdex mascots for Hermes. |
| 53 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `pg-lib-wiki` | — | Use when debugging/troubleshooting PHP, MySQL/SQL, C#, .NET, Avalonia UI, layui, jQuery, Python or Android — errors, unexpected output, performance bottlenecks, security concerns, or behavior that doesn't match expectations. Consult the PG-lib wiki (/home/vblinux/llm-wiki-home/PG-lib) for root cause and correct syntax/API. For routine new code with clear syntax, skip it to keep speed. |
| 54 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `pixel-art` | ffmpeg | Pixel art w/ era palettes (NES, Game Boy, PICO-8). |
| 55 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `plan` | — | Write a markdown plan to .hermes/plans/; no execution. |
| 56 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `pokemon-player` | headless emulator | Play Pokemon via headless emulator + RAM reads. |
| 57 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `polymarket` | Gamma | Query Polymarket: markets, prices, orderbooks, history. |
| 58 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `pretext` | — | Build creative browser demos with DOM-free text layout. |
| 59 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `profile-sync` | — | Sync generic Hermes skills across all 8 profiles on add. |
| 60 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `project-backup` | — | Backup daytrade_scanner via sudo backup.sh; no manual tar. |
| 61 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `research-paper-writing` | — | Write ML papers for NeurIPS/ICML/ICLR: design→submit. |
| 62 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `segment-anything` | — | SAM: zero-shot image segmentation via points, boxes, masks. |
| 63 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `serving-llms-vllm` | vllm | vLLM: high-throughput LLM serving, OpenAI API, quantization. |
| 64 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `session-librarian` | — | Organize sessions by prompt: find, rename, archive, prune. |
| 65 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `sketch` | CDN | Throwaway HTML mockups: 2-3 design variants to compare. |
| 66 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `spotify` | spotify | Spotify: play, search, queue, manage playlists and devices. |
| 67 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `subagent-driven-development` | — | Execute plans via delegate_task subagents (2-stage review). |
| 68 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `taiwan-stock-query` | Yahoo Finance API | Query Taiwan stock/ETF prices, opening prices, and market data via Yahoo Finance API, TWSE API, or browser. |
| 69 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `terminal-long-download` | — | terminal 長任務超時被 kill：double-fork daemonize 跨 poll 存活 |
| 70 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `touchdesigner-mcp` | twozero MCP | Control TouchDesigner via twozero MCP. |
| 71 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `trl-fine-tuning` | — | TRL: SFT, DPO, PPO, GRPO, reward modeling for LLM RLHF. |
| 72 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `unsloth` | — | Unsloth: 2-5x faster LoRA/QLoRA fine-tuning, less VRAM. |
| 73 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `verify-tool-readiness` | — | Verify external tools work + are credentialed before a run. |
| 74 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `view-comfyui-glb` | ComfyUI API / comfy-cli | 修 ComfyUI glb 在 donmccundry 空白——改小寫 magic 與 offset8；並用 glb_preview.py 產單檔案預覽頁。 |
| 75 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `vpos-delegation-workflow` | ImageSharp | VPOS Avalonia 專案任務委派、監控與 QA 閉環標準作業程序 |
| 76 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `wayland-firefox-screenshot` | — | Screenshot Firefox on a Wayland/Xwayland Linux box where xwd, PIL, grim and portal all fail. Diagnose display, daemonize Firefox to survive terminal timeout, capture window via xwd then convert. |
| 77 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `web-tools-keyless-setup` | — | web_extract 無 key：extract_backend 設 parallel(匿名免費） |
| 78 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `webhook-subscriptions` | — | Webhook subscriptions: event-driven agent runs. |
| 79 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `weights-and-biases` | — | W&B: log ML experiments, sweeps, model registry, dashboards. |
| 80 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `writing-plans` | — | Write implementation plans: bite-sized tasks, paths, code. |
| 81 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `youtube-transcribe` | whisper | Transcribe YouTube videos to text, SRT, or VTT. |
| 82 | default（本對話 / 我）、jl (lead)、jl (php)、jl (qa)、jl (ui)、vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `yuanbao` | — | Yuanbao (元宝) groups: @mention users, query info/members. |
| 83 | vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `cs-compilation-errors` | — | (找不到 SKILL.md) |
| 84 | vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `hermes-backup` | — | (找不到 SKILL.md) |
| 85 | jl (lead)、jl (php)、jl (qa)、jl (ui) | `layui-development` | — | (找不到 SKILL.md) |
| 86 | jl (lead)、jl (php)、jl (qa)、jl (ui) | `project-finalization` | — | (找不到 SKILL.md) |
| 87 | vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `refactoring-qa-review` | — | (找不到 SKILL.md) |
| 88 | vpos (core)、vpos (lead)、vpos (qa)、vpos (ui) | `subagent-delegation` | — | (找不到 SKILL.md) |
| 89 | jl (lead)、jl (qa)、jl (ui) | `cdp-web-test` | — | (找不到 SKILL.md) |
| 90 | vpos (core)、vpos (lead)、vpos (qa) | `concurrency-audit` | — | (找不到 SKILL.md) |
| 91 | jl (lead)、jl (php)、jl (qa) | `deployment-iron-rules` | — | (找不到 SKILL.md) |
| 92 | jl (lead)、jl (qa)、jl (ui) | `month-select-regression-guard` | — | (找不到 SKILL.md) |
| 93 | jl (lead)、jl (qa)、jl (ui) | `original-site-content-alignment` | — | (找不到 SKILL.md) |
| 94 | jl (lead)、jl (qa)、jl (ui) | `site-link-audit` | — | (找不到 SKILL.md) |
| 95 | vpos (core)、vpos (lead)、vpos (qa) | `sqlite-connection-string-audit` | — | (找不到 SKILL.md) |
| 96 | vpos (core)、vpos (lead) | `csharp-collection-migration` | — | (找不到 SKILL.md) |
| 97 | vpos (core)、vpos (lead) | `extract-static-to-singleton` | — | (找不到 SKILL.md) |
| 98 | vpos (core)、vpos (lead) | `httpwebrequest-to-httpclient` | — | (找不到 SKILL.md) |
| 99 | vpos (lead)、vpos (qa) | `qa-review` | — | (找不到 SKILL.md) |
| 100 | vpos (core)、vpos (lead) | `sql-injection-remediation` | — | (找不到 SKILL.md) |
| 101 | vpos (core)、vpos (lead) | `sqlite-connection-pooling` | — | (找不到 SKILL.md) |
| 102 | vpos (core)、vpos (lead) | `sqlite-data-access-pooling` | — | (找不到 SKILL.md) |
| 103 | vpos (core)、vpos (lead) | `system-drawing-to-imagesharp` | — | (找不到 SKILL.md) |
| 104 | default（本對話 / 我）、tw (law) | `tw-law-wiki-query` | — | Taiwan law wiki only; no fabrication; cite source. |
| 105 | vpos (lead)、vpos (ui) | `vpos-avalonia-refactoring` | — | (找不到 SKILL.md) |
| 106 | default（本對話 / 我） | `artifact-qa` | — | Verify standalone HTML/JS files run before delivery. |
| 107 | default（本對話 / 我） | `canvas-game` | — | Build complete browser games using vanilla HTML5 Canvas + CSS + JavaScript with zero external dependencies. Covers game loops, path systems, collision detection, particle effects, Web Audio, and scoring. |
| 108 | default（本對話 / 我） | `comfyui-video-generation` | ComfyUI API / comfy-cli | Generate video in ComfyUI via API on the AMD Strix Halo box. |
| 109 | jl (lead) | `content-ingestion` | — | (找不到 SKILL.md) |
| 110 | jl (lead) | `crash-investigation` | — | (找不到 SKILL.md) |
| 111 | jl (lead) | `cross-engine-consistency` | — | (找不到 SKILL.md) |
| 112 | jl (lead) | `deployment-checklist` | — | (找不到 SKILL.md) |
| 113 | default（本對話 / 我） | `hermes-tool-lifecycle-toplevel-legacy` | — | Register new tools in backup/restore + share skills across profiles. |
| 114 | default（本對話 / 我） | `investigative-research-quantify-and-verify` | — | Quantify claims then verify against real data. |
| 115 | default（本對話 / 我） | `minimax-h3-i2v` | ComfyUI API / comfy-cli | Image-to-video via MiniMax H3 in ComfyUI with audio. |
| 116 | default（本對話 / 我） | `minimax-h3-t2v` | ComfyUI API / comfy-cli | Run MiniMax H3 text-to-video with audio in ComfyUI (AMD). |
| 117 | default（本對話 / 我） | `ocr-quality` | cv2 | Check and improve scanned-PDF OCR quality before batch. |
| 118 | default（本對話 / 我） | `opencv-docs-wiki` | — | Regenerate/maintain the per-version OpenCV docs wiki. |
| 119 | default（本對話 / 我） | `phantom-wan-video-api` | ComfyUI API / comfy-cli | Phantom-Wan multi-char video via ComfyUI API. |
| 120 | jl (lead) | `php-development` | — | (找不到 SKILL.md) |
| 121 | default（本對話 / 我） | `piper-tts-narration` | piper | Offline local piper TTS narration and multi-voice dialogue. |
| 122 | vpos (lead) | `proxy-property-cleanup` | — | (找不到 SKILL.md) |
| 123 | default（本對話 / 我） | `qwen3-tts-multi-voice` | ComfyUI API / comfy-cli | Produce multi-voice Mandarin TTS via Qwen3-TTS in ComfyUI. |
| 124 | default（本對話 / 我） | `skills-audit` | — | List added and modified profile skills vs the fixed bundle. |
| 125 | jl (lead) | `subfolder-deploy-fix` | — | (找不到 SKILL.md) |
| 126 | default（本對話 / 我） | `web-content-extraction` | — | Extract full article text when web extraction fails. |
| 127 | default（本對話 / 我） | `wiki-docs-crawl` | — | Capture docs sites into the wiki as validated markdown. |
| 128 | jl (lead) | `yifanzi-iztro-calc` | — | (找不到 SKILL.md) |
| 129 | default（本對話 / 我） | `youtube-downloads` | yt-dlp | Download YouTube videos and playlists with yt-dlp. |
