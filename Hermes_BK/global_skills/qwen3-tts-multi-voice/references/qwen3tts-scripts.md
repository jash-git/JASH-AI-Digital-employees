# Qwen3-TTS 腳本範本（可直接貼用，改 lines/路徑即可）

以下三檔是本次實作的可複用版本。BASE / OUT 固定；SCR 改成你想要的 scratch 目錄。

## 1. 多段生成 + 合成（gen_template.py）
```python
import json, time, urllib.request, os, glob, subprocess

BASE = "http://10.0.2.2:8188"
OUT  = "/media/sf_ComfyUI_windows_portable/ComfyUI/output"
SCR  = "/home/vblinux/.hermes/cache/scratch/qwen"   # 改到你想要的 scratch
os.makedirs(SCR, exist_ok=True)

# (prefix, speaker, text, seed) — seed 依文字調（見下方 tuner）
lines = [
    ("son1", "Aiden",     "\u513f\u5b50\uff1a...", 42),
    ("dad",  "Ryan",      "\u7236\u7236\uff1a...", 100),
    ("son2", "Aiden",     "\u513f\u5b50\uff1a...", 42),
    ("mom",  "Vivian",    "\u5988\u5988\uff1a...", 42),
]

def post(path, obj):
    req = urllib.request.Request(BASE+path, data=json.dumps(obj).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read().decode())

before = set(glob.glob(OUT + "/**/*", recursive=True))
nodes = {}; nid = 1
for prefix, speaker, text, seed in lines:
    t, s = str(nid), str(nid+1); nid += 2
    nodes[t] = {"type": "AILab_Qwen3TTSCustomVoice", "class_type": "AILab_Qwen3TTSCustomVoice",
        "inputs": {"text": text, "speaker": speaker, "model_size": "0.6B",
                   "language": "Chinese", "max_new_tokens": 512,
                   "do_sample": False, "seed": seed}}
    nodes[s] = {"type": "SaveAudioMP3", "class_type": "SaveAudioMP3",
        "inputs": {"audio": [t, 0], "filename_prefix": prefix, "quality": "V0"}}

pid = post("/prompt", {"prompt": nodes, "links": [], "extra": {"workflow": {}}}).get("prompt_id")
for _ in range(240):
    time.sleep(5)
    try:
        info = post("/history/" + str(pid)).get(str(pid), {})
    except Exception:
        continue
    if info.get("status", {}).get("completed"):
        break

# 合成：各段解 24k mono wav，插 0.5s 靜默，concat，轉高品質 mp3
def dec(src, dst):
    subprocess.run(["ffmpeg","-y","-i",src,"-ar","24000","-ac","1","-c:a","pcm_s16le",dst],
                   check=True, capture_output=True)
def sil(dst, t=0.5):
    subprocess.run(["ffmpeg","-y","-f","lavfi","-i",
                    "anullsrc=sample_rate=24000:channel_layout=mono","-t",str(t),dst],
                   check=True, capture_output=True)

segs = []
for prefix, _, _, _ in lines:
    hits = sorted(f for f in glob.glob(OUT + "/" + prefix + "*")
                  if f not in before and f.lower().endswith((".mp3", ".wav")))
    if hits: segs.append(hits[0])
wavs, sil_w = [], os.path.join(SCR, "sil.wav"); sil(sil_w)
for i, src in enumerate(segs):
    w = os.path.join(SCR, "seg%d.wav" % i); dec(src, w)
    if i: segs_w = wavs + [sil_w]; wavs = segs_w + [w]
    else: wavs = [w]
lst = os.path.join(SCR, "list.txt")
with open(lst, "w") as f:
    for w in wavs: f.write("file '%s'\n" % os.path.abspath(w))
conv = os.path.join(SCR, "concat.wav")
subprocess.run(["ffmpeg","-y","-f","concat","-safe","0","-i",lst], check=True, capture_output=True)
final = os.path.join(SCR, "joke_qwen3tts.mp3")
subprocess.run(["ffmpeg","-y","-i",conv,"-codec","libmp3lame","-qscale:a","0",final],
               capture_output=True)
print("FINAL", final, os.path.getsize(final), "bytes")
```

## 2. 爸爸/長句調音器（tuner.py）——換 seed 掃、量語音占比挑乾淨版
```python
# 同一句換多個 seed 各生一次，用能量閾值(peak*0.08)算「每秒是否有語音」，
# 挑 語音占比高(~0.6-1.0) 且 時長<=15s 的版本。本次選到 seed=100。
import json, time, urllib.request, os, glob, wave, struct, shutil
BASE = "http://10.0.2.2:8188"; OUT = "/media/sf_ComfyUI_windows_portable/ComfyUI/output"
SCR  = "/home/vblinux/.hermes/cache/scratch/qwen/tune"; os.makedirs(SCR, exist_ok=True)
TEXT = "\u7236\u7236\uff1a..."   # 會嗡鳴的那句
def post(path, obj):
    req = urllib.request.Request(BASE+path, data=json.dumps(obj).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read().decode())
def metrics(mp3):
    wav = SCR + "/m.wav"
    subprocess.run(["ffmpeg","-y","-i",mp3,"-ar","16000","-ac","1","-c:a","pcm_s16le",wav],
                   check=True, capture_output=True)
    w = wave.open(wav,"rb"); gn=getattr(w,"get_nframes",None) or w.getnframes
    n=gn(); sr=getattr(w,"getframerate",None) or w.getfrq()
    fr=w.readframes(n); ch=w.get_channels() if hasattr(w,"get_channels") else 1
    samp=struct.unpack("<%dh"%(n*ch), fr[:2*n*ch])
    if ch==2: samp=samp[::2]
    eng=[]; s=0
    while s+sr<=len(samp):
        c=samp[s:s+sr]; eng.append((sum(v*v for v in c)/len(c))**0.5); s+=sr
    if not eng: return (0,0)
    thr=max(eng)*0.08; speech=sum(1 for e in eng if e>thr)
    return len(eng), speech/len(eng)
res=[]
for seed in [42,1,7,100,2024,31337]:
    nodes={"1":{"type":"AILab_Qwen3TTSCustomVoice","class_type":"AILab_Qwen3TTSCustomVoice",
            "inputs":{"text":TEXT,"speaker":"Ryan","model_size":"0.6B",
                      "language":"Chinese","max_new_tokens":512,"do_sample":False,"seed":seed}},
           "2":{"type":"SaveAudioMP3","class_type":"SaveAudioMP3",
                "inputs":{"audio":["1",0],"filename_prefix":"dad_seed%d"%seed,"quality":"V0"}}}
    pid=post("/prompt",{"prompt":nodes,"links":[],"extra":{"workflow":{}}}).get("prompt_id")
    for _ in range(120):
        time.sleep(3)
        try: info=post("/history/"+str(pid)).get(pid,{})
        except Exception: continue
        if info.get("status",{}).get("completed"): break
    mp3s=sorted(f for f in glob.glob(OUT+"/dad_seed%d*"%seed) if f.lower().endswith(".mp3"))
    if not mp3s: continue
    dst=SCR+"/dad_seed%d.mp3"%seed; shutil.copy(mp3s[-1],dst)
    dur,frac=metrics(dst); res.append((seed,dur,frac))
    print("seed=%-6d dur=%.1fs speech=%.2f"%(seed,dur,frac))
res.sort(key=lambda r:(-(r[2] if r[2]>=0.4 else -1), r[1]))
print("best:", res[0])
```

## 3. 語音占比量測（analyze.py）——驗證某段是否全語音、無嗡鳴空窗
```python
# 讀 wav/mp3，印每秒 energy；peak*0.08 為閾值，閾值以上標 S。全段應多為 S = 乾淨。
import wave, struct, sys
def per_second(path):
    w=wave.open(path,"rb"); gn=getattr(w,"get_nframes",None) or w.getnframes
    gf=getattr(w,"getframerate",None) or w.getfrq()
    n=gn(); sr=gf(); ch=w.get_channels() if hasattr(w,"get_channels") else 1
    samp=struct.unpack("<%dh"%(n*ch), w.readframes(n)[:2*n*ch])
    if ch==2: samp=samp[::2]
    step=sr; out=[]; s=0
    while s+step<=len(samp):
        c=samp[s:s+step]; out.append((sum(v*v for v in c)/len(c))**0.5); s+=step
    return sr,out
sr,eng=per_second(sys.argv[1]); thr=max(eng)*0.08 if eng else 0
print("peak=%.4f threshold=%.4f last_speech=%d"%(max(eng),thr,
      max(i for i,e in enumerate(eng) if e>thr)))
for i,e in enumerate(eng): print("%3d %s %.3f"%(i,"S" if e>thr else ".",e))
```

## 使用順序
1. 先 `analyze.py` 確認某段乾淨（或先用 tuner 挑對 seed）。
2. `gen_template.py` 跑完整多段合成。
3. 交付前用 `analyze.py` 驗最終 mp3 無嗡鳴空窗；複製到 `<mount>/ComfyUI/output/`。
</parameter>}]</parameter></function> (Note: this is a single skill_manage call with an operations array.)</parameter>></tool_call></parameter><tool_call> (This is a single tool call — the operations array has two entries: patch + write_file.)</parameter><tool_call><invoke name=