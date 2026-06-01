---
title: LLM Wiki Pattern
created: 2026-05-10
updated: 2026-05-10
type: concept
tags: [memory, research, agent, tool-use]
sources: [raw/articles/karpathy-llm-wiki.md]
confidence: high
---

# LLM Wiki Pattern

## Definition

The LLM Wiki pattern (from Andrej Karpathy) treats persistent knowledge as a
compounding asset: instead of re-discovering knowledge from scratch per query (RAG),
the wiki compiles knowledge once, keeps it current, and cross-references it.

The human curates sources and directs analysis. The agent summarizes, cross-references,
files, and maintains consistency.

## Three Layers

1. **Raw sources** (`raw/`) — immutable source material, never modified
2. **Wiki pages** (`entities/`, `concepts/`, etc.) — agent-maintained, interlinked
3. **Schema** (`SCHEMA.md`) — constraints, conventions, tag taxonomy

## Why Better Than RAG for This Use Case

| | RAG | LLM Wiki |
|---|---|---|
| Knowledge accumulation | Re-derived each query | Compounds over time |
| Cross-references | Found at query time | Pre-built by agent |
| Contradiction handling | Silent | Flagged explicitly |
| Human curation | Minimal | High (human curates sources) |
| Best for | Large static corpora | Evolving personal/domain KB |

## HTML Artifacts Integration

The key insight from omar's tweet (2026-05-08): the wiki is the knowledge backbone,
HTML artifacts are the presentation surface. The wiki stores structured, cross-referenced
knowledge. An HTML artifact queries that knowledge and renders it interactively.

This wiki's dashboard (`artifacts/dashboard.html`) demonstrates this:
- Reads wiki page counts, tags, entity lists
- Renders as an interactive knowledge graph + table
- Regenerated on demand from the wiki's actual content

## Relationships

- [[agent-architecture]] — wiki is a memory layer for agents
- [[corey-alejandro]] — this wiki's author
- [[the-living-constitution]] — primary domain this wiki covers

## Source

Based on: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
Also see: omar's tweet 2026-05-08 (LLM Wikis + HTML Artifacts)
