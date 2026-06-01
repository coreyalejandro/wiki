# Onboarding

**What this wiki is, how it works, and how to start using it — told plainly.**

---

## The Whole Thing in One Paragraph

You have a folder called `~/Projects/wiki`. Inside it are markdown files — pages about AI safety concepts, researchers, governance frameworks, and your own work. A Python server runs on your machine and exposes those pages to any AI agent through a protocol called MCP. There is also a browser dashboard you can open to read and navigate the wiki visually. That is the whole system.

---

## Before You Read Anything Else

Three facts that matter before anything else:

1. **The server must be running for agents to use the wiki.**
   Nothing in the dashboard or in Hermes works without `mcp_server.py` running. If an agent says it cannot find a wiki page, start here.

2. **The dashboard is read-only.**
   You cannot edit pages through the dashboard. You write pages by telling an agent to call `wiki_write`, or by editing the markdown files directly in `~/Projects/wiki/`.

3. **Every page is just a markdown file.**
   There is no database, no cloud service, no sync layer. If you delete a file, the page is gone. If you write a file with the right frontmatter, it appears in the wiki.

---

## First Session Walkthrough

### Step 1 — Start the server

Open a terminal. Run:

```bash
bash ~/Projects/wiki/start.sh
```

You will see:

```
Starting Wiki MCP server at http://localhost:7771/mcp
Wiki path: /Users/coreyalejandro/Projects/wiki
Press Ctrl+C to stop.
```

Leave that terminal open. The server runs until you stop it.

### Step 2 — Open the dashboard

In a second terminal or from Finder:

```bash
open ~/Projects/wiki/artifacts/dashboard.html
```

The dashboard opens in your browser. It shows:
- A count of pages, entities, concepts, tags, and open questions
- A tag cloud you can click to filter pages
- A recent activity log

### Step 3 — Read a page

In the dashboard, click "All Pages" in the left sidebar. Click any page title. The page content appears on the right.

Or, in Hermes, ask:

```
Read the wiki page on constitutional-ai
```

Hermes will call `wiki_read('constitutional-ai')` and show you the content.

### Step 4 — Search

In Hermes:

```
Search the wiki for "failure detection"
```

Or click "All Pages" in the dashboard and use the filter tags.

### Step 5 — Write a new page

Tell Hermes:

```
Create a wiki page for "RLHF" — it's a concept, tags: alignment, research, confidence: high
```

Hermes will call `wiki_write` with the right frontmatter. The file appears in `concepts/rlhf.md`. The dashboard reflects it on next reload.

### Step 6 — Add a source from the web

Tell Hermes:

```
Ingest this URL into the wiki: https://arxiv.org/abs/2212.08073
Topic: Constitutional AI paper
```

Hermes calls `wiki_ingest`. The raw text is saved to `raw/articles/`. Hermes then summarizes and calls `wiki_write` to create a concept or entity page from it.

---

## What Happens When You Write a Page

When Hermes (or any agent) calls `wiki_write`, it:

1. Creates or updates a file in the right section directory (`entities/`, `concepts/`, `comparisons/`, or `queries/`)
2. Adds YAML frontmatter with title, type, tags, dates, confidence level, and sources
3. Appends an entry to `log.md` recording what changed and when

That is the full write pipeline. No approval gate, no sync. The file exists immediately.

---

## What the Server Actually Does

The server translates MCP protocol calls into file system operations on `~/Projects/wiki`.

When an agent sends `wiki_read('constitutional-ai')`, the server:
- Looks in `entities/constitutional-ai.md`, then `concepts/constitutional-ai.md`
- Returns the file content as JSON

When an agent sends `wiki_write(...)`, the server:
- Builds a frontmatter block from the parameters
- Writes the file to the right directory
- Appends to `log.md`

The server does not make any network calls except when `wiki_ingest` is called with a URL.

---

## Understanding the Frontmatter

Every wiki page starts with a block like this:

```yaml
---
title: Constitutional AI
created: 2026-05-10
updated: 2026-05-10
type: concept
tags: [alignment, constitutional-ai, oversight]
sources: []
confidence: high
---
```

These fields are what the dashboard reads to build its stats, tag cloud, and type filters.

| Field        | What it means                                                         |
|--------------|-----------------------------------------------------------------------|
| `title`      | Human-readable name shown in the dashboard                            |
| `type`       | `entity` (person, org, project) or `concept` (idea, method, pattern) |
| `tags`       | From the taxonomy in `SCHEMA.md` — affects tag cloud counts           |
| `confidence` | How sure you are the content is accurate — `high`, `medium`, or `low` |
| `sources`    | Path to raw source files in `raw/` that back the claims              |
| `updated`    | When the page was last changed — used for "recently updated" in stats |

---

## Folder Map

```
wiki/
├── entities/        Pages about people, orgs, projects, tools
├── concepts/        Pages about ideas, methods, patterns, frameworks
├── comparisons/     Side-by-side analyses of two or more things
├── queries/         Persistent research questions and investigation notes
├── raw/             Sources fetched by wiki_ingest
│   ├── articles/    Web pages and blog posts
│   ├── papers/      Research papers
│   ├── transcripts/ Conversation and interview transcripts
│   └── assets/      Images and other media
├── _archive/        Pages that have been superseded or retired
├── artifacts/       Generated outputs (dashboard.html lives here)
├── SCHEMA.md        The schema, tag taxonomy, and page conventions
├── index.md         The catalog — every page listed with a one-line summary
├── log.md           Every write action, timestamped
├── mcp_server.py    The server
└── start.sh         The start script
```

---

## If Something Is Not Working

**The dashboard shows 0 pages**
Reload the page. The dashboard is static HTML — it loads page data at open time. If pages were added after you opened it, reload.

**An agent says it cannot find a page**
1. Check that the server is running: `ps aux | grep mcp_server | grep -v grep`
2. Check that the slug is correct — slugs are the filename without `.md`, lowercase, hyphens only
3. Check `entities/` and `concepts/` directly — the page must be in one of the four section directories

**The server fails to start**
Check that `mcp` and `uvicorn` are installed:

```bash
python3 -c "from mcp.server.fastmcp import FastMCP; import uvicorn; print('ok')"
```

If that fails:

```bash
pip3 install mcp uvicorn
```

**A page I wrote does not appear in the tag cloud**
The tag cloud reads tags from frontmatter. Check that the tags you used are in the taxonomy in `SCHEMA.md`. Tags outside the taxonomy will not break anything but will not be searchable by taxonomy filters.

---

## Cognitive Load Notes

This system was designed to reduce the cost of capturing and finding knowledge, not to add ceremony.

- You do not need to manage slugs manually — Hermes handles them
- You do not need to update `index.md` manually — ask Hermes to do it after adding pages
- You do not need to run lint or validation — the schema is advisory, not enforced
- The only required action is: tell Hermes what you want to know or save, and it writes the page

The one thing that will cause silent failure: writing a page outside the four section directories (`entities/`, `concepts/`, `comparisons/`, `queries/`). Pages in other locations will not appear in `wiki_list` or `wiki_search`.

---

V&T STATEMENT

EXISTS (Verified Present) — this document
VERIFIED AGAINST — mcp_server.py source read, all tool behaviors confirmed against implementation
NOT CLAIMED — no claim that onboarding covers all edge cases; agent summarize-on-ingest requires a follow-up wiki_write call
FUNCTIONAL STATUS — document complete; describes the live system as verified
