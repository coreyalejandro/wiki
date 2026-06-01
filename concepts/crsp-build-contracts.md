---
title: C-RSP Build Contracts
created: 2026-05-10
updated: 2026-05-10
type: concept
tags: [crsp, governance, contract, tlc, evidence]
sources: []
confidence: high
---

# C-RSP Build Contracts (Constitutionally-Regulated Single Pass)

## Definition

C-RSP is Corey Alejandro's build contract format. It binds an AI agent (or human developer)
to a single-pass execution of a defined scope with explicit evidence requirements, authority checks,
and V&T (Verification and Truth) statements at completion.

"Single pass" means: do it right the first time, within the scope stated, with no scope creep.

## Contract Structure

- `UNRESOLVED` fields: must be resolved from repo inspection before any code is written
- Operations (OP-001 through OP-NNN): atomic, numbered, auditable steps
- Evidence gates: each OP requires evidence of completion (file created, test pass, etc.)
- Baseline commit SHA: anchors the contract to a specific repo state
- V&T statement: every output ends with EXISTS / VERIFIED AGAINST / NOT CLAIMED / FUNCTIONAL STATUS

## Topology Variants

- **Single-topology**: one repo, one contract
- **Dual-topology**: product repo + TLC governance repo both updated

## Lifecycle States

Draft → Active → Closed

## Examples from History

- `CRSP-PROFESSIONAL-SKEPTIC-001` — built Professional Skeptic (2026-05-08)
- `CRSP-MENTAL-MODELS-FIRST-COURSE-SEQUENCE-001` — rebuilt Jinno course sequence (2026-05-07)
- `TLC-RDI-MVP-001` — added research infrastructure to TLC (2026-05-01)
- `uicare-hui` behavioral safety system (Series A/B/C, 2026-05-07)

## Why This Matters

Without a contract, an agent will:
- Scope creep (add features not asked for)
- Claim completion without verification
- Overwrite things it wasn't authorized to touch
- Leave no audit trail

C-RSP prevents all of these. It is a precision instrument for agentic work in high-stakes domains.

## Relationships

- [[the-living-constitution]] — TLC enforces C-RSP contracts
- [[contract-window]] — minimal trust surface, the per-task complement to the full contract
- [[professional-skeptic]] — built under CRSP-PROFESSIONAL-SKEPTIC-001
- [[corey-alejandro]] — developed C-RSP format

## Open Questions

- How should contracts handle multi-session builds? (Series A/B/C is one approach)
- What is the right granularity for an OP? Too coarse = untraceable. Too fine = noise.
