---
name: profile-sync
description: Sync generic Hermes skills across all 8 profiles on add.
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux]
metadata:
  hermes:
    tags: [profiles, skills, sync, cross-profile, hub]
    category: devops
---

## When to Use
Every time you install/create a skill in the default hub (`/home/vblinux/.hermes/skills/`) OR discover a reusable skill living only inside one profile, classify it as generic (sync outward) or family-specific (keep put). The user switches profiles often; a missing generic skill on the other side wastes time re-adding/re-fetching.

## The 8 profiles
default hub = `/home/vblinux/.hermes` (source of truth for generic skills).
Sub-profiles under `/home/vblinux/.hermes/profiles/`: jl_lead, jl_php, jl_qa, jl_ui (PHP/Layui family); vpos_core, vpos_lead, vpos_qa, vpos_ui (Avalonia family).

## Classification rule
- GENERIC / system-level → sync to ALL 8 sub-profiles. Generic examples (top-level categories or nested like devops/): creative, data-science, github, research, mlops, productivity, web, taiwan-stock-query, finance (+ its daytrade-next-day-open-scanner & market-data-apis), and the ops tools hermes-tool-lifecycle / terminal-long-download / web-tools-keyless-setup (all now live under devops/). Nested under category dirs (media/): view-comfyui-glb, 3d-print-mesh-repair, comfyui-image-to-3d — the user's fully-delegated 3D/comfyui workflow.
- FAMILY-SPECIFIC → stay in their family only, never cross:
  - jl-delegation-workflow → jl_* only
  - vpos-delegation-workflow → vpos_* only
  - project skills: layui-development, cdp-web-test, content-alignment, original-site-content-alignment, site-link-audit, deployment-iron-rules, month-select-regression-guard, project-finalization (jl_); concurrency-audit, hermes-backup, kanban, refactoring-qa-review, sqlite-connection-string-audit, subagent-delegation (vpos_).

## Propagating a BEHAVIORAL directive across isolated profiles
Skill-file sync (above) copies files. Making a profile actually PRIORITIZE something when solving problems is different: it needs three layers, because each alone has a gap and profiles are isolated.

1. **SOUL.md (identity)** — loaded at session start as "who you are / your norms." Highest-leverage for a standing rule; it frames how the profile approaches every problem. Edit `/home/vblinux/.hermes/profiles/<p>/SOUL.md` directly and add ONE focused section (e.g. `## 參考資料優先順序`) right after its `## Profile Overview`; never rewrite existing content. Idempotent: grep for the section title before inserting so re-runs don't duplicate.
2. **MEMORY.md (every-turn)** — injected into EVERY turn, but has a character budget and gets consolidated/pruned. Add ONE high-signal line as insurance so the rule survives even if pruned. Edit `/home/vblinux/.hermes/profiles/<p>/memories/MEMORY.md`.
3. **skill (procedure)** — relevance-loaded by description match (not guaranteed every turn) but durable on disk; holds the "how." Install into each target profile's skills dir via `profile-sync sync` (generic) or per-family cp.

**Leads are the cascade point.** jl_lead / vpos_lead are what the user directly commands; they spawn subagents with `hermes --profile <target> "..."`, and each subagent loads its OWN profile's SOUL/skill/memory. So editing a lead's SOUL to "prioritize X and make subordinates do too" propagates to all that lead dispatches — higher leverage than editing every worker. Confirm the cascade by reading the lead's SOUL for its mandatory `--profile` sub-agent invocation rule before assuming it holds.

**Backup gate.** Any edit to a profile's SOUL.md / MEMORY.md / skills must be followed by `sudo /home/vblinux/Hermes_BK/backup.sh` (confirm exit 0) — an iron rule embedded in jl_lead & vpos_lead SOUL.md. The `profile-sync` tool also auto-backs up before copying.

## Tool — `profile-sync` (installed at /home/vblinux/.hermes/bin/profile-sync, on PATH)
Run this instead of hand-writing cp loops. It classifies, copies to the right profiles, auto-backs up first, then verifies:
- `profile-sync report` — audit which generic skills each profile is missing (read-only). Run FIRST to find gaps.
- `profile-sync sync SKILL... | all` — copy skill(s) or every generic hub skill; auto-backs up unless --no-backup.
- `profile-sync backup [--tag NAME]` — snapshot all profiles' skills/ -> timestamped tarball in ~/.hermes/backups/profile-sync/; keeps newest 5 (prunes older).
- `profile-sync restore ARCHIVE` — restore a previous backup over the profiles.
- Global flags: `--no-backup`, `--all-families` (override family isolation; use sparingly).
The tool mirrors hub generic skills into every profile and skips cross-family delegation workflows automatically. Verified 2026-10-22 (report/sync-single/sync-multi/sync-all/backup/prune/restore all pass).

## Steps (manual fallback only if the tool is unavailable)
1. Enumerate ALL skill dirs recursively under the hub, including category subdirs (media/, mlops/, ...): `find /home/vblinux/.hermes/skills -name SKILL.md` (skip .archive/). Do NOT rely on a top-level listing only (use search_files target='files') — nested skills get missed.
2. Classify each as generic vs family-specific per rules above.
3. For generic: `cp -r <hub>/skills/<relpath> /home/vblinux/.hermes/profiles/<p>/skills/<relpath>` (preserve category relpath; mkdir -p parent dir) for each of the 8 profiles (skip if already present).
4. If a reusable skill exists only in sub-profiles and is byte-identical across them, promote it into the hub first so future syncs cover it.
5. Verify for a given skill relpath: `for p in /home/vblinux/.hermes/profiles/*/; do [ -d "$p/skills/<relpath>" ] || echo "MISSING $(basename $p): <relpath>"; done` — should print nothing.

## Auditing cross-profile skill divergence
`profile-sync report` only surfaces *missing generic* skills. To find what each profile ADDED on top of the hub, or which shared skills have DIVERGED (edited / added / removed files vs the hub), run `scripts/skill-divergence-audit.sh` — it diffs every sub-profile's `skills/` against the hub and classifies each skill as ADDED (profile-only) or MODIFIED (contents differ from hub), including nested category skills. Baseline is always the hub (`/home/vblinux/.hermes/skills`).

## Auditing vs the fixed installed set (.bundled_manifest)
Cross-profile divergence (above) compares profiles against the *hub*. To find skills added or modified relative to the **fixed Hermes install** — what shipped at setup vs on-disk now — use `~/.hermes/skills/.bundled_manifest` as the baseline, NOT the hub/default profile. The manifest records each bundled skill's origin content hash from install/`hermes update`; it is the authoritative "how many skills ship by default" list.

Why not the hub: comparing against default/hub misses anything added *to* default itself — you cannot detect a change on the reference by using the reference as the yardstick. Diff every location (default + all profiles) against the manifest.

Procedure:
1. Read `.bundled_manifest` -> `{skill_name: origin_hash}` (format `name:hash`, one per line; skip blanks).
2. Enumerate skills at each location by finding every dir that directly contains `SKILL.md` (recurse category subdirs — never a top-level listing only). Skill name = basename of that dir.
3. Compute each skill's hash with the manifest's own algorithm (`dir_hash`, see references/dir-hash.md) and compare to origin:
   - name not in manifest -> **ADDED** (a Skills Hub official/community install, or a self-built skill — expected; the manifest only tracks bundled skills).
   - name in manifest but hash differs -> **MODIFIED** (edited after install).
4. Aggregate per location and cross-location (shared added skills vs profile-unique).

Pitfalls:
- Do NOT guess the hash format. Reproduce `dir_hash` exactly from `tools/skills_sync.py` — a wrong scheme (e.g. md5 of SKILL.md alone) false-flags or misses edits. See references/dir-hash.md.
- `hermes skills list-modified` can return [] for a skill that genuinely differs from origin: it only iterates skills still present in the upstream bundled source (`_discover_bundled_skills`). A bundled skill removed from upstream but kept + edited locally (e.g. llm-wiki) is real divergence the CLI hides — manifest hash-diff catches it.
- "MODIFIED" means local != install-time origin; it does not say WHAT changed. Pull the actual diff with `hermes skills diff <name>` or against `github.com/NousResearch/hermes-agent` `skills/` when you need content.

**Pitfall — do not use file mtimes to detect  (references/ only, no SKILL.md, 0 files) — do NOT propagate it; ask the user to fill or delete it.
- Before promoting a cross-family skill, confirm copies are identical (md5sum each profile's SKILL.md); only then copy into hub.
- Do not edit another profile's memories/skills unless the user directs it. Backup after bulk changes: `sudo /home/vblinux/Hermes_BK/backup.sh`.
- Skills can live under category subdirs (media/, mlops/...). Always recurse (`find ... -name SKILL.md`, or search_files target='files'), never only a top-level listing — that is exactly how view-comfyui-glb / 3d-print-mesh-repair / comfyui-image-to-3d were missed.
- image-to-3d shows in the available-skills list but has NO files under .hermes (stub/plugin-provided) — nothing to sync.
- ONE canonical copy per skill. Hermes resolves skills by NAME, so two same-named skills (e.g. a top-level + a devops/ copy) mean only ONE loads and the other is shadowed — you can't "use both". As of 2026-10-22 we consolidated hermes-tool-lifecycle / terminal-long-download / web-tools-keyless-setup to single copies under devops/. If a duplicate ever reappears: keep the COMPLETE/better version, archive or delete the other (never leave two same-named skills). hermes-tool-lifecycle's complete version kept its devops/ copy because it held the state.db backup warning the top-level one lacked.