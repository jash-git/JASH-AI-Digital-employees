#!/usr/bin/env python3
"""Build the "added & modified skills" master table from an audit JSON.

Reads the output of audit.py (one entry per profile incl. default) and emits:
  - a Markdown table : profile | skill-name | corresponding-tool | description
  - a CSV            : seq, profiles, skill, type(新增/修改), tool, description

"Corresponding tool" is best-effort derived from each skill's own SKILL.md
(frontmatter description / dependencies / compatibility + body text). Values are
validated (no stopwords, no multi-word phrases except a small product allowlist,
never an echo of the skill name); anything genuinely unclear becomes "—".

Usage:  python3 matrix.py <audit.json> --md out.md --csv out.csv
"""
import argparse, csv, re
from pathlib import Path


# ---- tool extraction (validated) -------------------------------------------
KNOWN_TOOLS = ["comfy-cli","llama.cpp","vllm","yt-dlp","himalaya","subliminal",
               "curseforge","modrinth","pymupdf","playwright","whisper","tesseract",
               "gh","hf","ntn","xurl","spotify","docker","kubectl","terraform",
               "memo","remindctl","imsg","ollama","openhue","piper","suno",
               "gradio","fastapi","wget"]
STOP_WORDS={"the","a","an","in","on","of","to","no","is","are","and","for","with",
        "this","that","without","run","open","tools","web","url","using","based",
        "requires","it","its","we","you","via","from","by","as","at","be","or","but",
        "how","what","when","where","make","create","build","manage","generate",
        "terminal","bridge","points","point","creates","plain","local",
        "using","based","through","then","than","write","design","log",
        "hand","drawn","standalone","markdown","implementation",
        "subagent-driven","driven","agentic","agent-driven","python"}


def valid_tool(t, name=""):
    if not t: return None
    t = t.strip().rstrip(" ,.-")
    if len(t) < 3 or len(t.split()) > 4: return None
    low = t.lower()
    if any(w in STOP_WORDS for w in low.split()): return None
    if name:
        nw = {w for w in name.lower().split("-") if w}
        if low in nw or any(w in low for w in nw if len(w) >= 6): return None
    if " " in low:
        MULTIWORD_OK={"chrome devtools protocol","twozero mcp","live jupyter kernel",
          "yahoo finance api","comfyui api","gh / github api","sudo backup.sh",
          "headless emulator"}
        if low not in MULTIWORD_OK: return None
    if re.fullmatch(r"[A-Z]{3,}", t): return t if t != "API" else None
    if not re.search(r"[0-9]", t) and not re.search(r"[-./]", t):
        if not re.search(r"[A-Z]", t[1:]) and len(t) < 5: return None
    return t


def tool_of(fm, txt):
    desc = fm.get("description", "") or ""
    compat = fm.get("compatibility", "") or ""
    deps = re.split(r"[,\[\]]", fm.get("dependencies", "") or "")
    body = re.sub(r"^---.*?^---", "", txt, flags=re.S)
    full = (desc + "\n" + compat + "\n" + body).lower()

    if "comfyui" in fm.get("name", "").lower() or "comfy" in desc.lower():
        return "ComfyUI API / comfy-cli"
    if fm.get("name", "").startswith("github"):
        return "gh / GitHub API"

    GENERIC = {"openai","anthropic","python","node","npm","yarn","torch",
               "tensorflow","pandas","numpy","requests","flask"}
    for d in deps:
        d = d.strip()
        if d and " " not in d and re.fullmatch(r"[A-Za-z0-9_.\-]+", d):
            low = d.lower()
            if low in KNOWN_TOOLS or (len(d) <= 22 and low not in GENERIC
                                      and any(k in low for k in ("gh","hf","ntn",
                                              "xurl","vllm","llama","dspy","outlines",
                                              "unsloth","axolotl"))):
                t = valid_tool(d, fm.get("name", ""))
                if t: return t

    best, bi = None, 999
    for tok in KNOWN_TOOLS:
        m = re.search(r"\b" + re.escape(tok) + r"\b", full)
        if m and m.start() < bi: best, bi = tok, m.start()
    if best: return best

    m = re.search(r"via\s+([A-Za-z0-9][A-Za-z0-9&.\-]{0,20}(?:\s+[A-Za-z0-9&.\-]{0,12}){0,2})\b",
                  desc + " " + body, re.I)
    if m:
        t = valid_tool(re.sub(r"\s+", " ", m.group(1)).strip(), fm.get("name", ""))
        if t: return t
    for pat in (r"([A-Za-z][A-Za-z0-9\-]{1,20})\s*CLI\b", r"\b([a-z][a-z0-9\-]{1,20})\.cli\b"):
        m = re.search(pat, desc + " " + body, re.I)
        if m:
            addon = "" if "CLI" in pat else ".cli"
            t = valid_tool(m.group(1) + addon, fm.get("name", ""))
            if t: return t
    m = re.search(r"([A-Za-z][A-Za-z0-9& ]{1,25}?)\s+API\b", desc + " " + body, re.I)
    if m:
        t = valid_tool(m.group(1).strip(), fm.get("name", ""))
        if t: return t
    return "—"


def frontmatter(path):
    txt = path.read_text(encoding="utf-8", errors="replace")
    m = re.match(r"^---\s*\n(.*?)\n---", txt, re.S)
    fm = {}
    if m:
        for line in m.group(1).splitlines():
            k, _, v = line.partition(":")
            fm[k.strip()] = v.strip().strip('"').strip("'")
    return fm, txt


def find_skill(name):
    root = Path.home() / ".hermes" / "skills"
    cands = [root / name / "SKILL.md"]
    prof = root / "profiles"
    if prof.is_dir():
        for p in prof.iterdir():
            cands.append(p / "skills" / name / "SKILL.md")
    for c in cands:
        if c.is_file(): return c
    hits = list(root.rglob(f"*/{name}/SKILL.md"))
    return hits[0] if hits else None


def desc_of(fm, txt):
    d = fm.get("description", "").strip()
    if d: return d
    body = re.sub(r"^---.*?^---", "", txt, flags=re.S)
    first = next((l.strip() for l in body.splitlines() if l.strip()), "")
    return re.sub(r"^#\s+", "", first)[:150]


# ---- report assembly --------------------------------------------------------
def build(audit_path, md_out, csv_out):
    import json
    R = json.loads(Path(audit_path).read_text(encoding="utf-8"))
    prof_root = Path.home() / ".hermes" / "profiles"
    PROFILES = sorted(p.name for p in prof_root.iterdir() if (prof_root / p.name / "skills").is_dir())
    LABEL = {"default": "default（本對話 / 我）"}
    kind = lambda p: re.split(r"[_-]", p)[1]
    for p in PROFILES:
        LABEL[p] = (re.split(r"[_-]", p)[0] + " (" + kind(p) + ")")

    added_mem, mod_mem = {}, {}
    for loc, d in R.items():
        for s in d["added"]: added_mem.setdefault(s, set()).add(loc)
        for m in d["modified"]: mod_mem.setdefault(m["name"], set()).add(loc)

    def freq(n): return len(added_mem.get(n, set()))
    rows = []
    for name in (set(mod_mem) | set(added_mem)):
        is_mod = name in mod_mem
        profs = sorted((mod_mem.get(name, set()) | added_mem.get(name, set())),
                       key=lambda s: (0 if s.startswith("default") else 1, s))
        prof_list = [LABEL[p] for p in profs]
        path = find_skill(name)
        if path:
            fm, txt = frontmatter(path)
            tool, desc = tool_of(fm, txt), desc_of(fm, txt)
        else:
            tool, desc = "—", "(找不到 SKILL.md)"
        rows.append((is_mod, name, prof_list, tool, desc))

    rows.sort(key=lambda r: (0 if r[0] else 1, -(freq(r[1]) if not r[0] else 0), r[1]))

    L = []
    L.append("# 修改 & 新增技能總表（相對於官方固定安裝集）")
    L.append("")
    L.append("_基準：`~/.hermes/skills/.bundled_manifest`。新增 = 不在固定集的 Skill Hub _install_／自建技能；修改 = 在固定集但本地 hash ≠ origin。_")
    L.append(f"_涵蓋 10 個位置（default + 各 profile）。共 {len(rows)} 項獨有技能。_")
    L.append("")
    L.append("說明：「Profile」欄列出擁有此技能的 profile；⚠ = 修改過（本地與安裝時 origin 不同）。")
    L.append("")
    L.append("| # | Profile | 技能名 | 對應工具 | 技能說明 |")
    L.append("|---:|---|---|---|---|")
    for i, (is_mod, name, prof_list, tool, desc) in enumerate(rows, 1):
        cell = ("⚠ " + name) if is_mod else name
        d = desc.replace("|", "\\|")
        L.append(f"| {i} | {'、'.join(prof_list)} | `{cell}` | {tool} | {d} |")

    Path(md_out).write_text("\n".join(L) + "\n", encoding="utf-8")

    with open(csv_out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["序", "Profile(逗號分隔)", "技能名", "類型", "對應工具", "技能說明"])
        for i, (is_mod, name, prof_list, tool, desc) in enumerate(rows, 1):
            w.writerow([i, "、".join(prof_list), name, "修改" if is_mod else "新增", tool, desc])

    print(f"WROTE {md_out} and {csv_out}  ({len(rows)} rows)")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("audit", help="path to audit JSON (output of audit.py)")
    ap.add_argument("--md", default="skills_matrix.md", help="Markdown output (default: ./skills_matrix.md)")
    ap.add_argument("--csv", default="skills_matrix.csv", help="CSV output (default: ./skills_matrix.csv)")
    args = ap.parse_args()
    build(args.audit, args.md, args.csv)


if __name__ == "__main__":
    main()
