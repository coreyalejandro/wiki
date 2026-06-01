---
title: C-RSP Build Contracts
created: 2026-05-10
updated: 2026-06-01
type: concept
tags: [crsp, governance, contract, tlc, evidence]
sources: []
confidence: high
---


## Definition

C-RSP is Corey Alejandro's build contract format. It binds an AI agent (or human developer)
to a single-pass execution of a defined scope with explicit evidence requirements, authority checks,
and V&T (Verification and Truth) statements at completion.

"Single pass" means: do it right the first time, within the scope stated, with no scope creep.

---

## Contract Structure

- `UNRESOLVED` fields: must be resolved from repo inspection before any code is written
- Operations (OP-001 through OP-NNN): atomic, numbered, auditable steps
- Evidence gates: each OP requires evidence of completion (file created, test pass, etc.)
- Baseline commit SHA: anchors the contract to a specific repo state
- `constitution_version`: locks the contract to the constitutional version active at open time
- V&T statement: every output ends with EXISTS / VERIFIED AGAINST / NOT CLAIMED / FUNCTIONAL STATUS

---

## Topology Variants

- **Single-topology**: one repo, one contract
- **Dual-topology**: product repo + TLC governance repo both updated

---

## Lifecycle States

Draft → Active → Closed

---

## Asymmetric Verification Gates

Gates within a C-RSP contract are typed as Critical or Non-Critical.
The [[asymmetric-circuit-breaker]] governs behavior on failure.

**Critical gates** — direct behavioral alignment checks:
- Failure triggers instant contract revocation
- Execution step is zeroed out
- Pre-compiled fallback message returned to client
- Top-level state abort

**Non-Critical gates** — metadata and structural checks:
- Failure logs a high-priority warning
- Execution continues in degraded safety mode
- Sub-agent's blast radius is isolated

Every gate execution — regardless of type or outcome — pipes its result into
the immutable audit log at execution time.

---

## Immutable Audit Log

Every verification gate execution produces an audit log entry. The log is
append-only and structurally tamper-evident via chained hashes:

```json
{
  "gate_id": "string",
  "gate_type": "CRITICAL | NON_CRITICAL",
  "status": "PASS | FAIL",
  "timestamp_utc": "ISO-8601",
  "contract_id": "string",
  "agent_id": "string",
  "evidence_hash": "string",
  "prior_entry_hash": "string"
}
```

`prior_entry_hash` chains each entry to the one before it. Any tampering with a
prior entry breaks the chain from that point forward.

---

## Partial Completion Routing

When not all gates pass:

- **All Critical gates pass, some Non-Critical fail:** Contract closes as `DEGRADED_PASS`.
  Flagged in V&T statement. Execution delivered.
- **Any Critical gate fails:** Contract closes as `CONSTITUTIONAL_VIOLATION`. Execution zeroed.
  Fallback message delivered.

There is no manual override of a Critical gate failure.

---

## Examples from History

- `CRSP-PROFESSIONAL-SKEPTIC-001` — built Professional Skeptic (2026-05-08)
- `CRSP-MENTAL-MODELS-FIRST-COURSE-SEQUENCE-001` — rebuilt Jinno course sequence (2026-05-07)
- `TLC-RDI-MVP-001` — added research infrastructure to TLC (2026-05-01)
- `uicare-hui` behavioral safety system (Series A/B/C, 2026-05-07)

---

## Why This Matters

Without a contract, an agent will:
- Scope creep (add features not asked for)
- Claim completion without verification
- Overwrite things it wasn't authorized to touch
- Leave no audit trail

C-RSP prevents all of these. It is a precision instrument for agentic work in high-stakes domains.

---

## Open Questions

- How should contracts handle multi-session builds? (Series A/B/C is one approach)
- What is the right granularity for an OP? Too coarse = untraceable. Too fine = noise.
- Should the immutable audit log live in TLC's repo, a separate append-only service, or both?

---

## Relationships

- [[the-living-constitution]] — TLC enforces C-RSP contracts
- [[contract-window]] — minimal trust surface, the per-task complement to the full contract
- [[professional-skeptic]] — built under CRSP-PROFESSIONAL-SKEPTIC-001; evaluates contract claims
- [[asymmetric-circuit-breaker]] — gate failure routing
- [[evidence-schema]] — the evidence standard every gate evaluates against
- [[multi-agent-trust-hierarchy]] — contracts define scope ceiling per agent
- [[corey-alejandro]] — developed C-RSP format
