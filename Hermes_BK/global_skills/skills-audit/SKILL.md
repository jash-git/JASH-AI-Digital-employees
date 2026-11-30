---
name: skills-audit
description: "List added and modified profile skills vs the fixed bundle."
version: 0.1.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [skills, audit, profiles, inventory]
    related_skills: [project-backup, profile-sync]
---

# Skills Audit Skill

Audit every Hermes profile (including `default`) against the **fixed bundled install set** and report which skills were **added** (installed via Skills Hub or created locally — absent from the manifest) or **modified** (in the manifest but edited after install). It reproduces Hermes' own `dir_hash` so results agree with `hermes skills list-modified`, then renders a master table: profile | skill-name | corresponding-tool | description.

## When to Use
- User asks which skills across all profiles were added, removed, or changed vs the stock install (e.g. 「哪些技能是新增/改過的」, 「compare my skills to the fixed set」).
- Auditing drift before a backup (`project-backup`) or profile sync (`profile-sync`).
- Don't use for: listing installed hub skills (`hermes skills list`), editing one skill in place, or comparing against a *remote* GitHub tree (use `hermes skills check` / `hermes skills diff` instead).

## Prerequisites
- Hermes installed under `~/.hermes` with a `.bundled_manifest` in `~/.hermes/skills/`.
- Python 3.10+ (stdlib only — no third-party deps).
- The two scripts in this skill's `scripts/` dir: `audit.py`, `matrix.py`.

## How to Run
Run from any work directory; outputs land in the current dir by default (override with `--out`/`--md`/`--csv`). Reference the scripts relatively:

```bash
# 1) compute added/modified per location -> JSON
python3 skills-audit/scripts/audit.py --out /tmp/skill_audit.json

# 2) render master table -> Markdown + CSV
python3 skills-audit/scripts/matrix.py /tmp/skill_audit.json --md skills_matrix.md --csv skills_matrix.csv
```

Read the Markdown with `read_file`; open the CSV in a spreadsheet. The skill's **corresponding tool** is the Hermes skill manager itself — `.bundled_manifest` origin hashes plus `dir_hash` from `tools/skills_sync.py` — driven by these two scripts.

## Quick Reference
- Re-audit and echo JSON: `python3 scripts/audit.py --out <file>.json --print`
- Regenerate a table from an existing audit: `python3 scripts/matrix.py <audit>.json --md out.md --csv out.csv`
- Cross-check the modified set (default profile): `hermes skills list-modified` and `hermes skills diff <name>`.

## Procedure
1. Run `audit.py`. Completion criterion: JSON has one entry per location under `~/.hermes/` (`default` + each `profiles/<name>/skills`).
2. Verify the MODIFIED set against `hermes skills list-modified` for default — they must match (except skills already removed from upstream bundled source, which this tool still flags).
3. Run `matrix.py` on the JSON. Completion criterion: one row per unique added/modified skill; every 對應工具 is a real tool name or `—` (never a stray word).
4. Read the Markdown with `read_file`. If any 對應工具 looks wrong, inspect that skill's SKILL.md via `read_file`; corrections live in `scripts/matrix.py::valid_tool`.

## Pitfalls
- **Baseline is local, not GitHub.** `.bundled_manifest` records hashes at *this host's* install — it is the fixed installed set for this machine. Hub-installed and user skills correctly show as ADDED.
- **Modified ≠ edited-in-upstream.** A MODIFIED skill may simply no longer exist in current upstream bundled source yet remain locally with edits (e.g. `llm-wiki`); `hermes skills list-modified` hides those, this tool does not.
- **dir_hash matches on the cache-inclusive hash too.** If a skill's origin hash was recorded with runtime cache present (`__pycache__`, `.pytest_cache`, …), it still counts as unchanged — same rule as upstream.
- **No machine-local paths in the scripts.** They use `Path.home()/.hermes`; never hardcode `/home/<user>`.

## Verification
- MODIFIED set for default equals `hermes skills list-modified` (modulo upstream-removed skills).
- Every ADDED skill name is absent from `.bundled_manifest`; every MODIFIED skill's local hash ≠ its origin hash.
- Table row count == (#unique added) + (#unique modified); CSV has exactly 6 columns per row.
