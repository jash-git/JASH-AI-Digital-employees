---
name: qwen3-tts-multi-voice
category: media
description: Produce multi-voice Mandarin TTS via Qwen3-TTS in ComfyUI.
version: 0.1.0
author: Zuma, Hermes Agent
license: MIT
platforms: [linux]
metadata:
  hermes:
    tags: [TTS, audio, Qwen3-TTS, ComfyUI, AMD, multi-voice]
    related_skills: [piper-tts-narration, phantom-wan-video-api, comfyui-video-generation]
---

# Qwen3-TTS 多角色華語合成（AMD Strix Halo ComfyUI）

用 ComfyUI 的 QwenTTS 節點（AILab_Qwen3TTSCustomVoice）透過 API 產出多角色華語語音，再拼成一段 mp3。目標是取代 piper zh_CN 生硬的 hifigan 音色。agent 在 Linux VM，只能靠共享資料夾寫入 + HTTP API 驅動，不能執行 Windows 的 python.exe、也不能直接探 GPU。

## When to Use（何時使用）
- 用戶要「更自然的華語 TTS」（「華語別這麼硬」），多角色對白 / 笑話 / 劇本合成。
- 需要父母 + 小孩等多音色對話並合成單一段 mp3 做比較。
- 不要用於：真台語（Qwen3-TTS 無可靠台語資料，需用 F5/SoVITS 克隆 + 人工校音）、批量高產量（AMD ROCm 生成慢）。

## 環境座標（這台機固定事實）
- ComfyUI Windows portable：`E:\ComfyUI_windows_portable` = VM `/media/sf_ComfyUI_windows_portable`（writable shared folder），用 run_amd_gpu.bat 啟動。
- API base：`http://10.0.2.2:8188`（portable console 不寫 log，執行細節在用戶黑色 console 視窗）。版本 **0.39**。
- Node：`ComfyUI/custom_nodes/ComfyUI-QwenTTS`，class_type `AILab_Qwen3TTSCustomVoice`。attention 選 **sdpa**（繞開 flash-attn/CUDA，AMD 必用）。
- 模型：`Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice`，首次會自動下到 `<mount>/ComfyUI/models/Qwen3-TTS/`。
- speaker 選項（SPEAKER_CHOICES）：Aiden, Dylan, Eric, Ono_Anna, Ryan, Serena, Sohee, Uncle_Fu, Vivian。language 用 `Chinese`。

## 前置必做：transformers 修復（不修就匯不入）
節點需要的 `qwen_tts` 要 `MimiConfig/MimiModel/masking_utils`，只有 transformers **4.57.x** 有；這台預裝 **5.17.0**（沒有）→ 匯入拋 `cannot import name 'Qwen3TTSTokenizerV1Config' from 'qwen_tts.core'`。
但直接降 4.57.3 會觸發它的 `dependency_versions_check` 強迫檢查 `scipy<1.13`、`tokenizers<=0.23.0`（PyPI 已無穩定 0.23.0）、`huggingface-hub<1.0`，跟現代版 stack（numpy 2.5 / scipy 1.18 / tokenizers 0.23 / hf_hub 1.x）衝突；硬降這些會弄壞 librosa/opencv/WanVideo。

**解法（已實作，勿再降套件）**：把守門檔案改成「版本不符就跳過」，保留現代 stack。用 `patch` 改 `<mount>/python_embeded/Lib/site-packages/transformers/dependency_versions_check.py` 第 57 行：
```
        require_version_core(deps[pkg])
```
改為：
```
        try:
            require_version_core(deps[pkg])
        except ImportError:
            pass
```
（此檔在可寫入資料夾，agent 可直接改。）之後用戶在 Windows 雙擊 `修復_transformers_4573.bat` 還原 numpy/scipy/tokenizers/timm 並驗證 `MIMI OK`。**節點 + transformers 變更需重啟 ComfyUI 才生效**——agent 無法從 VM 重啟 Windows 進程，要請用戶停掉 + 重跑 run_amd_gpu.bat。

## 生成流程（API）
1. POST `/prompt`（0.39 payload：頂層直接放節點，不用 `prompt.nodes`）。連結必須是陣列 `[「節點id(字串)」, slot(整數)〕`。
2. poll `/history/<prompt_id>` 直到 SaveAudioMP3 出檔。
3. 每段獨立 filename_prefix（才分得清音色），合成時再依序拼。

範例 payload（爸爸段，Ryan、seed 100）：
``json
{"prompt":{
  "1":{"type":"AILab_Qwen3TTSCustomVoice","class_type":"AILab_Qwen3TTSCustomVoice",
       "inputs":{"text":"爸：好——讀書要用心，交友要謹慎，還有一句最重要。",
                 "speaker":"Ryan","model_size":"0.6B","language":"Chinese",
                 "max_new_tokens":512,"do_sample":false,"seed":100}},
  "2":{"type":"SaveAudioMP3","class_type":"SaveAudioMP3",
       "inputs":{"audio":["1",0],"filename_prefix":"seg_dad","quality":"V0"}}
},"links":[],"extra":{"workflow":{}}}
```
參數預設：`model_size=0.6B`、`language=Chinese`、`max_new_tokens=512`、`do_sample=false`。

## 多角色合成
各段 mp3 解成 24k mono wav，中間插 0.5s 全靜默，用 ffmpeg concat demuxer 串接，再 `-codec libmp3lame -qscale:a 0` 轉高品質 mp3。

## 坑與排解
- **文字觸發過度生成（最坑）**：某些句子（尤其長句 / 破折號建議語氣）對兩種聲音都會嗡鳴到 max_new_tokens 上限，不是音色問題。例：爸爸建議句 Uncle_Fu=44s、Ryan=119s。**解法**：別信單次生成；換多個 seed 重測，用能量閾值（peak×0.08）算「語音占比」，挑占比高且短的。已驗證可用：兒子 / 媽媽 seed=42、爸爸建議句 seed=100（10s、全語音）。
- **連結格式**：`[str(節點id), int(slot)]`——字串 id + 整數 slot（ComfyUI 0.39）。`{"node":X,"slot":Y}` 字典會 KeyErr；整數 id 會 validation fail。
- **pip**：用 `python -m pip`，別用 `\.\python_embeded\pip.exe`（它在 Scripts/，根目錄沒有）。
- **重啟才生效**：新 node、transformers 改完都要重啟 ComfyUI。

## 驗證
- 每段用 ffmpeg astats / 能量分析確認「語音占比」高、無長段嗡鳴空窗（peak×0.08 閾值下每秒應多為語音）。
- 最終 mp3：ffmpeg 確認有 audio stream、總時長 ≈ 各段 + 靜默之和。
- 交付：複製到 `<mount>/ComfyUI/output/`（用戶 Windows 路徑 `E:\ComfyUI_windows_portable\ComfyUI\output\…`）讓用戶開啟。

## References
- references/qwen3tts-scripts.md — 生成器 + seed 掃碼 + 語音占比量測的可直接貼用腳本範本。
