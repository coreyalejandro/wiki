# Wiki

**A personal knowledge system and MCP server for AI safety research, constitutional governance, and neurodivergent-aware thinking.**

This is Corey Alejandro's working wiki. It stores what he knows, what he's read, and what questions remain open — organized as structured markdown pages, queryable by agents over MCP, and browsable through a dark-themed dashboard.

---

## What This Is

A local wiki exposed as a live MCP server.

Every page is a markdown file with YAML frontmatter. Every agent — Hermes, Claude, or any MCP client — can read, write, search, and log entries through eight tools on port 7771.

The dashboard at `artifacts/dashboard.html` is a read-only browser view. The MCP server is the write surface.

---

## Current Status

| Component          | Status      | Verified Scope                              |
|--------------------|-------------|---------------------------------------------|
| MCP server         | [WORKING]   | 8 tools, HTTP StreamableHTTP on :7771       |
| Wiki pages         | [WORKING]   | 10 pages — 4 entities, 6 concepts           |
| Dashboard UI       | [WORKING]   | Renders from static HTML, no build required |
| Ingest pipeline    | [PARTIAL]   | URL fetch + raw save verified; auto-summarize requires agent call |
| Open questions     | [WORKING]   | 12 questions extracted across 5 pages       |

---

## System Topology

```mermaid
flowchart TD
    A[Wiki — ~/Projects/wiki] --> B[MCP Server<br/>mcp_server.py :7771]
    A --> C[Dashboard<br/>artifacts/dashboard.html]
    A --> D[Wiki Pages<br/>entities/ concepts/ comparisons/ queries/]
    A --> E[Raw Sources<br/>raw/articles/ raw/papers/ raw/transcripts/]
    A --> F[Schema & Index<br/>SCHEMA.md · index.md · log.md]

    B --> G[wiki_list]
    B --> H[wiki_read]
    B --> I[wiki_search]
    B --> J[wiki_write]
    B --> K[wiki_ingest]
    B --> L[wiki_get_index]
    B --> M[wiki_log]
    B --> N[wiki_open_questions]

    G & H & I --> O[Hermes / Any MCP Client]
    J & K & M --> O
```

---

## Start the Server

```bash
bash ~/Projects/wiki/start.sh
```

Server runs at `http://localhost:7771/mcp`.

The dashboard opens directly in any browser — no server needed:

```
open ~/Projects/wiki/artifacts/dashboard.html
```

---

## Reviewer Start Points

| Need                          | File                              |
|-------------------------------|-----------------------------------|
| What pages exist              | `index.md`                        |
| Schema and tag taxonomy       | `SCHEMA.md`                       |
| Change history                | `log.md`                          |
| All open research questions   | Call `wiki_open_questions` via MCP |
| Dashboard                     | `artifacts/dashboard.html`        |
| MCP server source             | `mcp_server.py`                   |
| Onboarding                    | `docs/ONBOARDING.md`              |
| Full tool reference           | `docs/USER_GUIDE.md`              |

---

## Domain

AI Safety · Constitutional Governance · Neurodivergent-Aware Systems

Pages track: alignment concepts, constitutional AI methods, agent architecture patterns, governance frameworks (TLC, C-RSP), failure-detection tooling, and the researchers and labs working in this space.

---

## What This Repository Does Not Claim

- The wiki is not a deployed web app — it runs locally
- The dashboard does not write to the wiki — it reads only
- The ingest tool fetches and saves raw content; it does not auto-create wiki pages
- Pages are hand-governed by schema rules — no auto-classification
- This is not a public knowledge base — it is a personal research tool

---

## Governed By

This wiki is part of the TLC 2.0 governance system.
See: `~/Projects/the-living-constitution-2.0/`

---

V&T STATEMENT

EXISTS (Verified Present) — mcp_server.py running on :7771, 10 pages on disk, dashboard.html renders
VERIFIED AGAINST — MCP initialize handshake confirmed, wiki_list returns 10 pages, dashboard loads in browser
NOT CLAIMED — auto-summarize on ingest, any cloud deployment, public access
FUNCTIONAL STATUS — local working scope; MCP server live; dashboard live
