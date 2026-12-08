# Freshness Probes — check for new content before a heavy update

Gate (see SKILL.md "Probe Before Updating"): before running a full ingest/rebuild, read only
lightweight upstream metadata and compare it to the last recorded value in `log.md` / `_SOURCE.md`.
Rebuild only if the probe shows change. These are recipes for the source shapes that recur across
this user's wikis (tw-law, opencv, EE-lib, PG-lib).

## API snapshot feeds (e.g. MOJ 全國法規資料庫 -> tw-law)
- The feed exposes an `UpdateDate` (and a row count). Read **only** that and compare to the date
  already recorded. If unchanged, skip the rebuild entirely — every page's content is identical.
- The full download is large (tens of MB ZIP). Reuse the repo's fetch script (`scripts/fetch_moj_live.py`),
  which downloads via curl with retry; raw `urllib` can fail on cert/rate-limit. Expect the law endpoint
  to return a non-ZIP error page on the **first** attempt and succeed on retry — one failure is "retry",
  not "no data".
- After a rebuild, the corpus generator (`generate_corpus.py`) **overwrites `_SOURCE.md` with a generic
  template**, dropping the rich source notes, sha256, and change log. Re-read the whole file and restore
  the rich version with the new sha256 values + a one-line change summary; append `## [YYYY-MM-DD] update | ...`
  to `log.md`.

## Release-asset feeds (e.g. OpenCV docs)
- New content = a release **tag newer than the wiki's highest recorded version**. Check the releases list
  for such tags, then confirm that tag actually ships tutorial/docs assets — look for `*-docs.zip` or a
  docs tree in the release assets, not just binaries. A new tag with no docs is not ingestable content.
- Tutorials may live in release assets **or** a separate docs repo/branch. A 404 on one path (e.g. the
  main repo's `docs/tutorials` at that ref) does not mean "no tutorials" — check the sibling location before
  concluding there is nothing to ingest.

## Blog / tutorial-index feeds (e.g. Arduino teaching sites)
- Probe the index/collection page and read its **newest post date** and item count; compare to the capture
  date already archived in `raw/`. If the newest item's date <= last captured date, nothing grew since -> maintain.
- A static index page dated before the capture date is strong evidence the collection has not grown.

## Change-log diffing (for the `update` log entry)
- Compare backup vs current by **URL + modified_date/text** to list add/remove/modify rows.
- Caveat: counting **unique URLs undercounts** when rows share a `None` or duplicate URL — the dict size can
  be smaller than the line count. Use **line counts for totals**; treat the URL-diff as approximate and report
  net change from line counts (e.g. "命令淨增 4（10454->10458）、約 39 部修正").
</parameter>}] </tool_call></parameter></function>V</tool_call><tool_call> <tool_call>&#x27;{"success":true,"name":"llm-wiki","patched_paths":["SKILL.md"],"linked_files":{"references":["references/topic-navigation-pages.md","references/bulk-ingest.md","references/backup-completeness-audit.md","references/docs-site-crawl.md","references/taiwan-law-moj-dataset.md","references/api-docs-wiki.md","references/freshness-probes.md"],"scripts":["scripts/verify_links.py"]}}</tool_call><tool_call><invoke name=