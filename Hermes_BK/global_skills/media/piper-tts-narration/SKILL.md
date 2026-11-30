---
name: piper-tts-narration
version: 1.0.0
author: hermes-agent
license: MIT
description: Offline local piper TTS narration and multi-voice dialogue.
category: media
metadata:
  hermes:
    tags: [tts, text-to-speech, narration, piper, chinese, offline, audio]
    related_skills: [phantom-wan-video-api]
---

## When to Use
用戶要「文字→語音旁白」或「多人對話旁白」，且希望**離線、不依賴外部服務**。piper 跑在本機 VM（`~/.venv/bin/piper`），中文用 `zh_CN` 音模。注意：zh_CN hifigan 音色偏生硬/機械，属固有限制；要台灣腔或自然聲需走 F5-TTS/Breeze 克隆（見 Quality）。

## Environment
- piper CLI: `/home/vblinux/.venv/bin/piper`（Python 3.12 venv）
- 模型目錄: `/home/vblinux/tts/models/zh/zh_CN/<voice>/<quality>/`（含 `<voice_code>.onnx` + `.onnx.json`）
- 必需相依（否則 zh 聲音會無音／拋 `wave.Error: # channels not specified`）:
  - `unicode_rbnf`（中文音標化）
  - `piper-tts[zh]`（含 g2pw 中文查表；缺它會拋 `Chinese lookup tables not found`）
  - 安裝：`/home/vblinux/.venv/bin/python -m pip install "piper-tts[zh]" unicode_rbnf`
- torch 未裝不影響（g2pw 警告 PyTorch not found 可忽略，tokenizers 可用即夠）

## Available Voices (zh_CN, 已驗證可用)
| voice_code | 音色 |
|---|---|
| `zh_CN-huayan-medium` | 柔和女聲 |
| `zh_CN-xiao_ya-medium` | 明亮女聲/少年感 |
| `zh_CN-chaowen-medium` | 中性男聲 |
（皆 medium quality；huayan 另有 x_low）

## Tools
- **tts.sh** — 單句 → mp3：`/home/vblinux/tts/tts.sh <voice_code> "文字" [--mp3] [輸出檔]`
- **dialogue.sh** — 多聲道對話 → 單一 mp3（句間 0.35s 靜默）：
  - 腳本每行格式：`角色|voice_code|台詞`
  - 用法：`/home/vblinux/tts/dialogue.sh <腳本檔> [輸出mp3]`
- 範例腳本：`/home/vblinux/tts/samples/joke.txt`

## Pitfalls（已踩過）
- **HF 上的 zh_TW piper 單音模 repo 已下架/轉私有**（401）。新 monorepo `rhasspy/piper-voices` 只有 `zh_CN`，沒有台灣腔。要台灣腔：①用戶提供 zh_TW `.onnx` 模型丟進 models；②用 F5-TTS 克隆（需一段台灣音源）。
- **piper 中文會自動從 HF 下 g2pW**（`rhasspy/piper-checkpoints`），此 VM 下載常失敗。裝好 `piper-tts[zh]` 後用本地查表，不再依賴該下載。
- **hf_hub_download(local_dir=...) 會把模型塞進 `<dir>/.cache/` 和 `<dir>/zh/...`**（piper-voices 原始樹狀），不是直接放 `<dir>/`。找模型用 `find <dir> -name '<voice>.onnx'`，不要手造路徑。
- **ffmpeg anullsrc 產生靜默**：用 `-f lavfi -i "anullsrc=sample_rate=24000:channel_layout=mono"`（選項是 `channel_layout`，不是 `ac`）；`apad=dur=` 語法不存在。
- **concat demuxer** 需所有輸入同格式（本流程統一 24k mono）。清單每行 `file '絕對路徑'`。
- piper `-m/-c` 要 `.onnx` 與配對 `.onnx.json` 同在；`.json` 是 piper config，非模型權重。

## 硬體閘門（選引擎前先判，完整比較見 references/tts-engine-comparison.md）
- **本 agent VM**：純 CPU、無 AVX/AVX2/FMA、僅 ~3.8GB。能跑 Piper（技能現用）、sherpa-onnx 小模型（Silero VAD、小型 ASR）。**跑不動** Bert-VITS2 / Higgs TTS 3 等需 GPU 大模型（VM 缺 AVX，paddleocr 即因 SIGILL 崩，同環境限制）。
- **用戶 Strix Halo 機**（AMD GPU + 大記憶體，ComfyUI 那台）：VITS2、Higgs TTS 3、sherpa-onnx 全功能都能跑。品質模型目標放這台；其 ComfyUI 目錄可經 VMware shared folder 直接讀寫。

## Quality & Upgrade Path
- zh_CN hifigan 音色生硬是設計限制。依需求選引擎（完整比較見 references/tts-engine-comparison.md）：
  - **sherpa-onnx**：離線語音全家桶（ASR+TTS+VAD+分辯），吃 Piper/Kokoro/VITS 音模。**補上本技能沒有離線 STT 的缺口**；中文用 SenseVoice/Paraformer。小模型 VM 跑得動，全功能需放 Strix。
  - **台灣腔**：Piper zh_CN 無台灣腔（HF 的 zh_TW piper 單音模已下架）。選項：① **Bert-VITS2 台灣腔模型**（如 `Jackellie/ellie-Bert-VITS2`，真人音色、品質佳，但**非 Piper 引擎/不是 .onnx**，需裝 Bert-VITS2 運行環境+GPU）；② **F5-TTS 克隆**（給一段台灣音源即可造台灣腔，唯一能「造」的路，需較多 VRAM）。
  - **Higgs TTS 3**（`bosonai/higgs-tts-3-4b`）：~4B 對話式頂規，100+語種含台灣腔、零樣本克隆、內嵌情緒/停頓/音效控制。**授權含 Creator Use Grant——創作者可免費用於變現內容，僅需標註「created with Boson AI's Higgs Audio」**（比 Breeze 友善）。4B 模型需強 GPU。
  - **Breeze TTS 2**：3B 多語言、品質佳，但授權**僅非商業**；ComfyUI 節點部署。
- 本技能（piper zh_CN）適合快速原型／個人玩；公開或商用影片優先考慮 Higgs（可變現）、F5-TTS/Bert-VITS2（台灣腔）或取得授權。