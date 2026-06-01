# User Guide

**Complete reference for every tool, every field, and every convention in the wiki system.**

---

## MCP Server

The server runs at `http://localhost:7771/mcp` using the StreamableHTTP transport.

Start it:

```bash
bash ~/Projects/wiki/start.sh
```

Stop it: `Ctrl+C` in the terminal where it is running.

The server reads and writes files directly in `~/Projects/wiki`. There is no intermediate database. Every tool call is a file system operation.

---

## Tools

### wiki_list

List all wiki pages.

```
wiki_list()
wiki_list(type_filter="entity")
wiki_list(type_filter="concept")
```

Returns a JSON array. Each entry has:

| Field        | Type   | Description                              |
|--------------|--------|------------------------------------------|
| `slug`       | string | Filename without `.md`                   |
| `title`      | string | Human-readable title from frontmatter    |
| `type`       | string | `entity` or `concept`                    |
| `tags`       | array  | Tags from frontmatter                    |
| `confidence` | string | `high`, `medium`, or `low`               |
| `updated`    | string | ISO date of last update                  |

Searches: `entities/`, `concepts/`, `comparisons/`, `queries/`

---

### wiki_read

Read a single page by slug.

```
wiki_read(slug="constitutional-ai")
wiki_read(slug="corey-alejandro")
```

The slug is the filename without `.md`. Lowercase, hyphens only.

Returns JSON with:

| Field     | Type   | Description                          |
|-----------|--------|--------------------------------------|
| `slug`    | string | The slug you passed in               |
| `path`    | string | Absolute path to the file on disk    |
| `content` | string | Full markdown including frontmatter  |

Returns `{"error": "Page 'X' not found"}` if the slug does not match any file in the four section directories.

---

### wiki_search

Full-text search across all wiki pages and raw sources.

```
wiki_search(query="failure detection")
wiki_search(query="constitutional AI")
```

Case-insensitive. Searches page body text (not frontmatter).
Also searches `raw/` subdirectories for ingested source files.

Returns JSON array. Each entry has:

| Field     | Type   | Description                                   |
|-----------|--------|-----------------------------------------------|
| `slug`    | string | Page slug (raw results prefixed with `raw/`)  |
| `title`   | string | Page title                                    |
| `matches` | array  | Up to 5 matching lines from the page body     |

---

### wiki_write

Create or update a wiki page.

```
wiki_write(
  slug="rlhf",
  section="concepts",
  title="RLHF",
  type="concept",
  tags=["alignment", "research"],
  content="## Definition\n\nReinforcement Learning from Human Feedback...",
  confidence="high"
)
```

Parameters:

| Parameter    | Required | Values                                          | Description                                    |
|--------------|----------|-------------------------------------------------|------------------------------------------------|
| `slug`       | yes      | lowercase, hyphens                              | Filename (no `.md`)                            |
| `section`    | yes      | `entities` `concepts` `comparisons` `queries`   | Which directory the file goes in               |
| `title`      | yes      | any string                                      | Human-readable title for dashboard and index   |
| `type`       | yes      | `entity` `concept` `comparison` `query`         | Page type                                      |
| `tags`       | yes      | array from SCHEMA.md taxonomy                   | Tags for filtering and the tag cloud           |
| `content`    | yes      | markdown string (no frontmatter)                | The body — tool adds frontmatter automatically |
| `confidence` | no       | `high` `medium` `low`  (default: `medium`)      | How reliable the content is                    |

Behavior:
- If the file does not exist, it is created. `created` date is set to today.
- If the file exists, it is updated. `created` date is preserved. `updated` date is set to today.
- Appends to `log.md` in both cases.

The `sources` field in frontmatter is always set to `[]` by this tool. To record sources, include them in the `content` body with provenance markers (`^[raw/articles/source-slug.md]`) or update the file directly.

---

### wiki_ingest

Fetch a URL, save the raw content to `raw/articles/`, and return a preview.

```
wiki_ingest(url="https://arxiv.org/abs/2212.08073", topic_hint="Constitutional AI paper")
```

Parameters:

| Parameter    | Required | Description                                          |
|--------------|----------|------------------------------------------------------|
| `url`        | yes      | Any accessible HTTP/HTTPS URL                        |
| `topic_hint` | no       | Context about why this source matters                |

Returns:

| Field        | Type   | Description                                               |
|--------------|--------|-----------------------------------------------------------|
| `ok`         | bool   | `true` on success                                         |
| `raw_path`   | string | Absolute path to the saved file in `raw/articles/`       |
| `slug`       | string | Auto-generated slug for the raw file                     |
| `preview`    | string | First 3000 characters of the fetched content             |
| `char_count` | int    | Total character count of what was saved                   |

Important: `wiki_ingest` saves the source. It does not create a wiki page. After ingesting, call `wiki_write` to create a page from what was found. Pass the `raw_path` as a source reference in the page content.

HTML is lightly stripped (tags removed). Fetches up to 200,000 bytes. Saves up to 50,000 characters.

---

### wiki_get_index

Return the full contents of `index.md`.

```
wiki_get_index()
```

Returns `{"content": "..."}` with the raw markdown of `index.md`.

Use this before updating the index so you can read the current state, modify it, and write it back with `wiki_update_index`.

---

### wiki_update_index

Overwrite `index.md` with new content.

```
wiki_update_index(content="# Wiki Index\n\n...")
```

Read the index first with `wiki_get_index`. Modify. Write back.
This is the correct pattern — do not write the index blind.

---

### wiki_log

Append a manual entry to `log.md`.

```
wiki_log(action="query", subject="searched for RLHF across 3 sources")
wiki_log(action="archive", subject="superseded page: old-alignment-overview")
```

Valid `action` values: `ingest` `update` `query` `lint` `create` `archive`

`wiki_write` and `wiki_ingest` log automatically. Use this tool for manual actions that do not go through the write pipeline.

---

### wiki_open_questions

Extract all open questions from all wiki pages.

```
wiki_open_questions()
```

Returns a JSON array. Each entry has:

| Field      | Type   | Description                             |
|------------|--------|-----------------------------------------|
| `slug`     | string | Page the question came from             |
| `title`    | string | Page title                              |
| `question` | string | The question text                       |

Questions are extracted from sections titled `## Open Questions` in any page body. List items under that heading become individual question entries.

To add a question to a page, include a section like:

```markdown
## Open Questions

- Does RLHF scale to constitutional critique tasks?
- What happens when the reward model and the constitution conflict?
```

---

### wiki_stats

Return aggregate statistics about the wiki.

```
wiki_stats()
```

Returns:

| Field              | Type   | Description                              |
|--------------------|--------|------------------------------------------|
| `total`            | int    | Total page count                         |
| `by_type`          | dict   | Count per page type                      |
| `tag_frequencies`  | dict   | Count of pages per tag, sorted           |
| `recently_updated` | array  | 5 most recently updated pages            |

---

## Schema Conventions

Every wiki page follows these rules. They are advisory — the server does not reject non-conforming pages — but conforming pages work correctly in the dashboard, search, and stats.

### Required Frontmatter Fields

```yaml
---
title: Page Title
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: entity | concept | comparison | query
tags: [tag1, tag2]
sources: []
confidence: high | medium | low
---
```

### Page Types

| Type         | When to use                                                        |
|--------------|--------------------------------------------------------------------|
| `entity`     | A person, organization, project, or tool that has its own identity |
| `concept`    | An idea, method, pattern, or framework                             |
| `comparison` | A side-by-side analysis of two or more entities or concepts        |
| `query`      | An open investigation — a research question you are working on     |

### Tag Taxonomy

Tags are grouped by domain. Only tags in this taxonomy count toward the dashboard tag cloud.

**AI Safety**
`alignment` `constitutional-ai` `failure-detection` `oversight` `red-teaming`

**Governance**
`governance` `crsp` `tlc` `contract` `evidence`

**Research**
`research` `benchmark` `interpretability` `emergent`

**People and Orgs**
`person` `lab` `company` `community`

**Architecture**
`agent` `tool-use` `memory` `multi-agent`

**Meta**
`comparison` `timeline` `controversy` `prediction`

### Wikilinks

Link between pages using `[[slug]]` syntax. Every page should have at least two outbound wikilinks. The dashboard does not currently render wikilinks as hyperlinks, but they are used for orphan detection.

### Provenance Markers

When a claim in a page body comes from a specific ingested source, append:

```
This model uses RLHF with a human preference dataset.^[raw/articles/anthropic-rlhf-2022-ab1c2d3e.md]
```

This links the claim to the raw source file saved by `wiki_ingest`.

---

## Confidence Levels

| Level    | Meaning                                                                   |
|----------|---------------------------------------------------------------------------|
| `high`   | Well-sourced, directly from primary materials, no contested claims        |
| `medium` | Partially sourced, inferred, or drawn from secondary sources              |
| `low`    | Speculative, from memory, unverified, or known to be incomplete           |

When a page mixes high and low confidence claims, set the overall level to the lowest present and note the uncertainty in the body.

---

## Page Lifecycle

```
Create → Update → Archive
```

**Create** — when an entity or concept appears in two or more sources, or is central to one.
**Update** — when new information refines or extends an existing page. Bump `updated` date.
**Archive** — when a page is fully superseded. Move the file to `_archive/`. Append to `log.md`.

Do not delete pages. Move them to `_archive/` so the change is traceable in git history.

---

## Log Format

Every entry in `log.md` follows this pattern:

```
## [YYYY-MM-DD] action | subject
```

The `action` is one of: `ingest` `update` `query` `lint` `create` `archive`

The `subject` is a short description of what was affected.

---

## Dashboard

The dashboard at `artifacts/dashboard.html` is a standalone static HTML file. It reads wiki data by fetching the MCP server at startup — if the server is not running, it shows stale or empty data.

Views:
- **Overview** — stats cards, tag cloud, recent activity
- **All Pages** — full page list with type and tag filters
- **Graph** — link graph (renders wikilinks as edges)
- **Open Questions** — extracted questions across all pages
- **Log** — the full `log.md` activity feed

The dashboard is read-only. Use Hermes or direct file editing to write.

---

## Governance

This wiki is a module within the TLC 2.0 governance system.

Truth status labels used in this wiki:

| Label          | Meaning                                                          |
|----------------|------------------------------------------------------------------|
| [WORKING]      | Verified, runs, does what it claims                              |
| [PARTIAL]      | Some components verified; scope is broader than what is proven  |
| [DRAFT]        | Written but not yet exercised                                    |
| [UNVERIFIED]   | Exists but not tested                                            |
| [PLANNED]      | Not yet built                                                    |

Claims in wiki pages that use `confidence: low` map to [UNVERIFIED] in TLC terms.

---

V&T STATEMENT

EXISTS (Verified Present) — this document
VERIFIED AGAINST — every tool description derived from direct read of mcp_server.py lines 86–316
NOT CLAIMED — dashboard data-fetch behavior not directly tested; graph view rendering not verified
FUNCTIONAL STATUS — reference document complete; describes the live system as implemented
