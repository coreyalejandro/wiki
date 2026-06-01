---
title: The Living Constitution (TLC)
created: 2026-05-10
updated: 2026-05-10
type: entity
tags: [tlc, governance, constitutional-ai, crsp, alignment]
sources: []
confidence: high
---

# The Living Constitution (TLC)

## Overview

TLC is Corey Alejandro's constitutional governance framework for AI-assisted software development.
It acts as the single source of truth for governance decisions, build authority, and project topology.
The repo lives at `github.com/coreyalejandro/the-living-constitution`.

## Core Purpose

TLC enforces that every meaningful build decision is traceable to a constitutional principle.
No code lands without a contract. No contract lands without an evidence chain.
This is not bureaucracy — it's a precision instrument for high-stakes, cognitively-demanding work
where an error compounds silently.

## Key Components

- `THE_LIVING_CONSTITUTION.md` — the constitutional document, defines all authority
- `MASTER_PROJECT_INVENTORY.json` — single source of truth for all registered projects
- `projects/` — per-project governance directories
- `CONTRACT_STATE.json` — tracks active C-RSP contracts (Series A/B/C)
- `scripts/` — governance verifiers (`verify_governance_chain.py`, `guardian.py`)

## Branch Protection

Main branch is protected. All changes must arrive via PR with the `fde-crsp-verify` CI check passing.
This means the constitution itself can only be amended through constitutional process.

## Active Projects (as of 2026-05)

- `professional-skeptic` — registered via PR #53
- `tlc-research-kernel` — Milestone 1 built 2026-05-01
- `uicare-hui` — behavioral safety system for neurodivergent users

## Relationships

- [[crsp-build-contracts]] — the contract format TLC enforces
- [[contract-window]] — the minimal trust surface TLC defines per task
- [[professional-skeptic]] — first externally-registered project
- [[corey-alejandro]] — author and constitutional authority

## Open Questions

- How do contracts scale when Corey is working on 4+ concurrent projects?
- What is the right trigger for a constitutional amendment vs. a new contract?
