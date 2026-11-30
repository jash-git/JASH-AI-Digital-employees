# Reproducing the bundled-manifest hash (dir_hash)

`.bundled_manifest` stores, per skill, the content hash Hermes computed at sync time. To detect whether a local skill is UNCHANGED / MODIFIED against that origin, recompute the same hash — do not guess the scheme (md5 of SKILL.md alone is wrong and false-flags everything).

## Source of truth
`tools/skills_sync.py::dir_hash(directory)` in the Hermes Agent package. Reproduce it rather than reverse-engineering from sample hashes.

## Algorithm
MD5 over every file in the skill directory, processed in `sorted()` order (Python path sort), feeding for each file:
  `hasher.update(relpath_as_posix_bytes) + hasher.update(file_content_bytes)`
where `relpath` is relative to the skill dir. Generated runtime state is EXCLUDED:
- directories named `__pycache__`, `.pytest_cache`, `.mypy_cache`, `.ruff_cache` (and anything beneath them),
- sibling bytecode files `.pyc` / `.pyo` whose source `.py` exists next to them.

A skill matches origin if EITHER the normal hash OR the runtime-cache-inclusive hash equals the origin hash (the latter covers a manifest recorded when caches were present).

## Gotchas
- Walk with `sorted(directory.rglob("*"))`, keep only `is_file()`, apply the exclusions above — order and exclusion matter for an exact match.
- The manifest key is the skill's NAME (frontmatter `name:` / dir basename), not its path; skills live under category dirs (creative/manim-video, media/...).
- A hash mismatch = edited after install. If the skill no longer exists in upstream `skills/` but is kept locally with edits, it still shows as MODIFIED here even though `hermes skills list-modified` omits it (that CLI only scans skills present in the current bundled source).

## Quick check
Run a small Python snippet via execute_code that walks one skill dir and prints the md5 — compare to the manifest line. Reuse across all locations for a full added/modified audit.