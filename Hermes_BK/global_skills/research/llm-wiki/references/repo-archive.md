# Archiving a Git Repo into the Wiki (repos/ mirror layer)

When to use: the user wants an entire code repo (tutorial, framework, docs repo) archived into a wiki — not a single article or doc site.

## Standing user rules (always-on)

- **The complete raw repo must live locally under `raw/repos/<repo>/` — full clone INCLUDING `.git`, not just the .md extracts.** Upstream repos can vanish at any time; a curated extract is not a backup. This is a standing user requirement, stated as a correction when missed.
- **Pin the commit in `raw/repos/MANIFEST.md`:** repo URL, branch, full commit SHA, commit date, size, and the refresh commands (`git fetch --depth 1 origin <branch> && git reset --hard FETCH_HEAD`, then regenerate).
- **One wiki page per .md file in the repo**, at `repos/<repo>/<original-path>.md`, preserving the original directory structure. Never stop at a repo-level navigation page.
- **Each mirror page:** strip any source YAML frontmatter (keep its title), add wiki frontmatter (`title`/`created`/`updated`/`type: summary`/`tags`/`sources: [raw/repos/<repo>/<rel>]`/`repo`/`src_path`/`commit`), and a footer nav line with ≥2 links: `[[repo-<name>]]` (hub) + the topic overview page.
- **Hand-author two entry pages:** `entities/repo-<name>.md` (hub: archive info table, .md distribution by top-level dir, structure/chapter outline, reading tips) and `concepts/<domain>-overview.md` (the wiki's entry point for that domain).
- **Register only the hub + overview in `index.md`** (mirror pages would explode the index); navigation = index → hub → mirror pages.
- **Extend `SCHEMA.md` when the repo's field is new to the wiki:** domain bullet, new tag-taxonomy group, and a short "repos/ mirror layer" conventions section.
- Append an `ingest` entry to `log.md` listing raw location, commit SHA, page counts, and files touched.

## Procedure

1. **Orient** — read the target wiki's SCHEMA/index/log. Check whether a sibling wiki already has a repos/ mirror convention (e.g. another wiki under the same llm-wiki-home root): reuse its generator script shape and page format rather than inventing a new one.
2. **Pick the wiki** — if domain fit is ambiguous across existing wikis, ask the user before ingesting; they may choose to extend an existing wiki's scope instead of creating a new wiki.
3. **Clone** — `git clone --depth 1 <url>` into `raw/repos/<repo>/` (keep `.git`). Record SHA/branch/date/size in MANIFEST.md.
4. **Generate mirrors** — a re-runnable `scripts/gen_repo_md_wiki.py`: wipe `repos/` first (idempotent), walk the raw clone excluding `.git`, skip non-.md, strip source frontmatter, extract title (frontmatter title → first `#` heading → filename stem), emit page with frontmatter + body + footer nav. Print per-top-level-dir counts for the hub.
5. **Hand-write** hub + overview pages (they need real curation: outline, distribution table, reading tips).
6. **Update** SCHEMA.md (if scope extended), index.md (header counts + new entries), log.md.
7. **Verify** with the checklist below before reporting done.

## Verification checklist

- `verify_links.py` on content pages (hub + overview included): 0 broken links, 0 pages <2 outbound, index-complete.
- Mirror check as a separate script (verify_links does not scan `repos/`): raw↔mirror .md count parity (no missing, no extra); every mirror page has frontmatter containing the `repo` field; every page has ≥2 distinct outbound links; hub + overview link targets exist.
- **Fidelity spot-check must be programmatic:** mirror body (frontmatter and footer stripped) == raw file content after `.rstrip()`; code-fence counts equal. Compare in code (execute_code), never by eye.

## Pitfalls

- **Terminal display compression fakes corruption:** `head`/`tail` of a large file through the terminal tool can render misleadingly (long middle sections elided, lines appear merged or stripped). An intact mirror can look mangled. When output looks wrong, verify with string equality + fence counts in code before "fixing" anything — the file is probably fine.
- **patch fuzzy-match stray prefixes:** when editing markdown lists, confirm the exact prefix characters of the target lines first. If `old_string` doesn't match literally, context-aware matching can land the edit shifted and introduce stray prefixes (e.g. `|-` instead of `-`). Always read the returned diff and re-patch if needed.
- **verify_links.py scans content dirs only** (`entities`, `concepts`, `comparisons`, `queries`); the `repos/` mirror layer goes unaudited by default — run the mirror checklist separately.
- **Refresh flow:** after `git fetch --depth 1` + `reset --hard FETCH_HEAD`, re-run the generator, update the MANIFEST SHA, and bump the hub page's `updated` date.
