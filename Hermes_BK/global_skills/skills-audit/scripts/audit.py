#!/usr/bin/env python3
"""Audit skills across all Hermes profiles vs the FIXED bundled install set.

Baseline = ~/.hermes/skills/.bundled_manifest (origin content hashes recorded at
install / `hermes update`). For each location (default + every profile/<name>/skills)
we compute dir_hash() of every skill and classify it:

  ADDED     -> skill exists on disk but is NOT in the manifest
               (Skill Hub official/community install, or user-created).
  MODIFIED  -> skill IS in the manifest but local dir_hash != origin hash
               (edited after install). dir_hash matches if EITHER the normal
               hash OR the runtime-cache-inclusive hash equals origin.

dir_hash reproduces tools/skills_sync.py::dir_hash exactly so results agree with
`hermes skills list-modified`. Output is JSON to --out (default: a timestamped file
in the same dir as this script, or stdout with --print).
"""
import argparse, hashlib, json, os
from pathlib import Path

RUNTIME_DIRS = {"__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache"}


def _is_runtime_cache(path: Path, skill_dir: Path) -> bool:
    rel = path.relative_to(skill_dir)
    if any(part in RUNTIME_DIRS for part in rel.parts[:-1]):
        return True
    if path.name in RUNTIME_DIRS and path.is_dir():
        return True
    return path.suffix in (".pyc", ".pyo") and path.with_suffix(".py").is_file()


def dir_hash(directory, include_cache: bool = False) -> str:
    """MD5 over sorted files of (relative-path bytes + content bytes), excluding runtime cache."""
    d = Path(directory)
    h = hashlib.md5()
    files = [p for p in d.rglob("*")
             if p.is_file() and (include_cache or not _is_runtime_cache(p, d))]
    for p in sorted(files):
        h.update(str(p.relative_to(d)).encode("utf-8"))
        h.update(p.read_bytes())
    return h.hexdigest()


def read_manifest(path: Path) -> dict:
    m = {}
    if not path.is_file():
        return m
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = line.rstrip("\n")
        if not line.strip():
            continue
        name, _, hv = line.partition(":")
        m[name.strip()] = hv.strip()
    return m


def skill_dirs(root: Path) -> dict:
    """Map abs skill-dir -> skill name (basename of the leaf dir holding SKILL.md)."""
    res = {}
    if not root.exists():
        return res
    for md in root.rglob("SKILL.md"):
        d = md.parent
        # skip category dirs that themselves contain sub-skills
        if any((d / c / "SKILL.md").is_file() for c in os.listdir(d) if (d / c).is_dir()):
            continue
        res[str(d)] = d.name
    return res


def locations() -> dict:
    home = Path.home() / ".hermes"
    locs = {"default": home / "skills"}
    prof = home / "profiles"
    if prof.is_dir():
        for p in sorted(prof.iterdir()):
            if p.is_dir():
                locs[p.name] = p / "skills"
    return locs


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", help="write JSON here (default: ./skill_audit_<ts>.json)")
    ap.add_argument("--print", action="store_true", help="also echo JSON to stdout")
    args = ap.parse_args()

    manifest = read_manifest(Path.home() / ".hermes" / "skills" / ".bundled_manifest")

    results = {}
    for loc, root in locations().items():
        added, modified, unchanged = [], [], 0
        for dpath, name in skill_dirs(root).items():
            h = dir_hash(dpath)
            if name not in manifest:
                added.append(name)
            elif h == manifest[name] or dir_hash(dpath, include_cache=True) == manifest[name]:
                unchanged += 1
            else:
                modified.append({"name": name, "local": h, "origin": manifest[name]})
        results[loc] = {"added": sorted(added), "modified": modified,
                        "unchanged": unchanged, "total": len(added) + len(modified) + unchanged}

    ts = __import__("time").strftime("%Y%m%d_%H%M%S")
    out_path = Path(args.out) if args.out else Path.cwd() / f"skill_audit_{ts}.json"
    out_path.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"WROTE {out_path}")
    if args.print:
        print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
