# TTS / 語音引擎比較（選型決策表）

本技能預設用 **Piper zh_CN**（離線、VM 跑得動、音色偏硬）。需要更好品質或更多能力時，依下表選引擎。**先判硬體閘門：VM 只能跑 Piper + sherpa-onnx 小模型；GPU 大模型要放用戶的 Strix Halo 機。**

## 決策表

| 引擎 | 角色 | GPU 需求 | 授權 / 商用 | 台灣腔 | VM 跑得動？ | 備註 |
|---|---|---|---|---|---|---|
| **Piper**（技能現用） | TTS | 否（CPU 快） | MIT，開源 | ❌ 只有 zh_CN | ✅ | CLI 合成 mp3；音色生硬是設計限制 |
| **sherpa-onnx** | ASR+TTS+VAD+分辯 | 小模型否、全功能建議是 | Apache-2.0 | ✅（ASR 多語含中） | ✅ 小模型 / ❌ 大模型 | 離線語音全家桶；吃 Piper/Kokoro/VITS 音模；補本技能無離線 STT 的缺口 |
| **Bert-VITS2**（如 `Jackellie/ellie-Bert-VITS2`） | TTS | 是 | CC-BY-4.0（需署名） | ✅ 真人音色 | ❌ | 不同引擎，**非 Piper .onnx**；需裝 Bert-VITS2 運行環境 |
| **F5-TTS** | TTS + 克隆 | 較多 VRAM | — | ✅ 克隆 | ❌ | 給一段台灣音源即可造台灣腔，唯一能「造」的路 |
| **Higgs TTS 3**（`bosonai/higgs-tts-3-4b`） | TTS（對話式） | 強 GPU（~4B） | Creator Use Grant：變現內容免費，僅需標註 Higgs Audio | ✅ 100+語種 | ❌ | 零樣本克隆、內嵌情緒/停頓/音效控制；頂規 |
| **Breeze TTS 2** | TTS | 是（ComfyUI 節點） | **僅非商業** | ✅ 多語言 | ❌ | 品質佳但商用受限 |

## 各引擎要點

### sherpa-onnx（k2-fsa）
- 離線、ONNX + onnxruntime，跨平台（含 Android/iOS/NPU）、12 種 API。
- **ASR**：中文用 SenseVoice（中/粵/日/韓）、Paraformer-zh、Zipformer；是本技能目前沒有的離線語音轉文字能力。
- **TTS**：直接吃 Piper / Kokoro / VITS 音模——與本技能的 Piper 音庫相容，還多 Kokoro、VITS 兩個引擎選項。
- VM 限制：onnxruntime 在，小模型（Silero VAD、小型 ASR）能跑；4B 級或需 AVX 的大模型不行。

### Bert-VITS2 / 台灣腔真人模型
- `Jackellie/ellie-Bert-VITS2` 是「艾粒」的中文台灣腔 VITS2 模型（CC-BY-4.0）。打包含所有模型 + 啟動 `.bat`，Windows Strix 機可直接跑。
- **關鍵區分**：它是 Bert-VITS2 引擎的獨立權重檔，**不是 Piper `.onnx`**，不能丟進本技能的 models 目錄；要跑得裝 Bert-VITS2 專案本身（Python + Gradio）。

### Higgs TTS 3（Boson AI）
- ~4B 自迴歸 decoder、8 codebooks × 25fps、24kHz、8192 token 上下文。
- **授權重點**：研究/非商用免費；另含 Creator Use Grant，創作者可免費做**變現內容**（影片/播客/貼文），唯一要求是標註「This audio was created with Boson AI's Higgs Audio」。
- 服務方式：官方推 SGLang-Omni 或 vLLM-Omni 起 API；需 HF token 下載權重。4B 模型需強 GPU，VM 不可行。

### Breeze TTS 2
- 3B 多語言、品質佳，但授權**僅非商業**（商用要另行取得）。ComfyUI 節點形式部署，適合已在 ComfyUI 工作流的用戶。

## 台灣腔路徑總結
Piper zh_CN 無台灣腔（HF 的 zh_TW piper 單音模已下架/轉私有）。四條路：
1. 用戶提供 zh_TW `.onnx` → 直接丟進本技能 models（Piper 引擎）。
2. Bert-VITS2 台灣腔模型（如 ellie）→ 不同引擎，需獨立運行環境 + GPU。
3. F5-TTS 克隆 → 給台灣音源即造，唯一能「造」的路，VRAM 需求高。
4. Higgs TTS 3 → 原生多語含台灣腔、零樣本克隆，頂規但需強 GPU。
