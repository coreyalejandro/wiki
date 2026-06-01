---
title: Professional Skeptic
created: 2026-05-10
updated: 2026-05-10
type: entity
tags: [failure-detection, governance, crsp, agent, tool-use]
sources: []
confidence: high
---

# Professional Skeptic

## Overview

Professional Skeptic is a standalone public product and a registered TLC project.
It is a failure-detection agent that audits AI repositories, research claims, and
build plans by identifying: unsupported claims, missing evidence, build-readiness failures,
and governance risks.

Repo: `github.com/coreyalejandro/professional-skeptic`

## Stack

- Next.js App Router + TypeScript + ShadCN v4 + Tailwind v4
- LLM: Gemini 2.0 Flash (`gemini-2.0-flash-001`) via `GEMINI_API_KEY`
- GitHub ingestion via public REST API (metadata + README — partial)
- Stateless MVP (no persistence by design)

## Core Capabilities

1. Paste raw text (claim, plan, build contract) → get findings with severity ratings
2. GitHub repo URL → ingest metadata + README → audit for unsupported claims
3. Export findings as Markdown

## Finding Types

- Unsupported claims (stated without evidence)
- Build-readiness failures (claims of completeness without verification)
- Governance risks (missing contracts, unresolved authority questions)
- Evidence gaps (referenced artifacts that don't exist)

## Governance

- Contract: `CRSP-PROFESSIONAL-SKEPTIC-001`
- TLC registration: PR #53 (opened 2026-05-08)
- Lifecycle state: Draft (not yet Active)
- Baseline commit: `47c5bc3d4bf76b82004b4b175f5c74cd6464f977`

## Relationships

- [[the-living-constitution]] — governing authority, registered project
- [[crsp-build-contracts]] — the contract that authorized its build
- [[corey-alejandro]] — author

## Open Questions

- When does GitHub ingestion expand to full source file fetching?
- What's the trigger for flipping lifecycle to Active?
- Does the audit engine need a `contested:` flag output for genuinely ambiguous claims?
