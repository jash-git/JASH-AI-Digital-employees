---
name: phantom-wan-video-api
category: media
description: Phantom-Wan multi-char video via ComfyUI API.
---

Phantom-Wan 多角色短影音，跑在 AMD Strix Halo（gfx1151、ROCm 7.2、torch 2.9.1+rocm）的 Windows portable ComfyUI。agent 在 Linux VM，只能透過共享資料夾寫入 + HTTP API 驅動。

## 環境座標
- ComfyUI: `E:\ComfyUI_windows_portable` = VM `/media/sf_ComfyUI_windows_portable`（writable shared folder）
- API base: `http://10.0.2.2:8188`（portable console 不寫 log，執行細節在用戶黑色 console 視窗）
- Version: **0.39**（API payload 格式與舊版不同，見下）
- Wrapper: `ComfyUI-WanVideoWrapper`（Kijai/WanVideo_comfy），含 WanVideoPhantomEmbeds（吃 phantom_latent_1~4 + vace_embeds，最多 4 張參考圖）
- 模型在 `<mount>/ComfyUI/models/{diffusion_models,text_encoders,vae}`：`Phantom-Wan-1_3B_fp16.safetensors`、`Phantom-Wan-14B_fp8_e4m3fn.safetensors`、`umt5-xxl-enc-fp8_e4m3fn.safetensors`、`Wan2_1_VAE_bf16.safetensors`

## 工具与工作流档案
- 转换+执行工具: `/home/vblinux/phantom_video/run_workflow.py <editor_workflow.json> [api_base]`
  抓 bulk `/object_info`、转 editor->API、POST `/prompt`、回 prompt_id。
- 已修正版工作流: `<mount>/phantom_wf_manual.json`（editor format；绕过缺 LoRA 的 SetLoRAs/BlockSwap、关 torch.compile、VHS 直接接 Decode#28 绕过 ImageConcatMulti 显示链、prompt=派大星+鹰、cfg7、16 steps）
- 跑完影片在 `output/WanVideo21_Phantom_00001.mp4`（原本会写 temp/，监控脚本会自动移过去）

## API payload 格式（0.39，最易踩）
- Top level: `{"prompt": {节点直接放这}, "links": [], "client_id": "agent-vm-01"}`。不是 `prompt.nodes`（会报 `node_id='nodes'`）。
- 连结必须是**阵列** `[「节点id(字串)」, slot(整数)〕`。slot 必须 **int**——execution.py:945 `received_type = r[val[1]]` 用 slot 当清单索引，字串会抛 `TypeError: tuple indices must be integers or slices, not str`。
- VHS_VideoCombine 的 widgets_values 是 dict（filename_prefix 等栏位），但 `images` 是连结——转换时先处理 inputs 的 link，再用 setdefault 补 dict widget，否则 images 会漏设 → `required_input_missing: images`。

## Custom node widget 顺序陷阱（converter 已硬修，重跑时别忘）
- `ImageResizeKJv2`（KJNodes）：前端 widget 顺序 ≠ INPUT_TYPES 顺序。直接强制设：upscale_method=lanczos, keep_proportion=pad(注意它是列举非布林), pad_color=255,255,255, crop_position=center, divisible_by=16, device=cpu。
- `WanVideoSampler`：widget 顺序也不同（中间夹一个非标准 'fixed' 栏位、samples 是连结非 widget）。硬修：steps/cfg/shift/seed/force_offload/scheduler=dpm++_sde/riflex_freq_index=0/denoise_strength=1/batched_cfg=False/rope_function=comfy/start_step=0/end_step=-1/add_noise_to_samples=False。预设 cfg≈6，别用 1（会糊）。

## 必装相依（否则节点汇入失败／载入挂掉）
- `wcwidth`（ftfy 相依；没装 → WanVideoWrapper IMPORT FAILED、旧版节点消失）
- attention_mode 设 **sdpa**（不要 sageattn：sageattention 是 CUDA 套件，AMD 没有 → loadmodel 抛 `ValueError: Can't import SageAttention`，模型载入不进去）
- 不影响 Phantom 主流程但会警告：triton(KJNodes PatchTritonVAE)、onnx(FantasyPortrait)、sageattention

## 速度现实（AMD Strix Halo，单 GPU）
- 1.3B / 16 steps / 832x480 / 29 帧 ≈ **47 分钟**（采样 ~170s/step）。14B fp8 更慢。
- 先小模型(1.3B)跑通流程再评估上 14B。num_frames 大（如 121）会更久，解码可能因 drop_last 变少（如 29）。

## 除错秘诀
- portable console 不写 log；要执行段得请用户贴黑色视窗（`[INFO] got prompt` 到 `!!! Exception during processing !!!`）。
- POST 后若 /queue 看不到：key 是 `queue_running`/`queue`（不是 running/queued）。history 只在完成后才进条目。
- 多角色辨识靠参考图（phantom embeds）大于文字提示；prompt 要跟参考图同一组角色，否则成杂讯。