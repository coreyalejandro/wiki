---
title: Constitutional Amendment Engine
created: 2026-06-01
updated: 2026-06-01
type: concept
tags: [tlc, governance, constitutional-ai, alignment, evidence]
sources: []
confidence: high
---


## Definition

The Constitutional Amendment Engine handles the lifecycle of updates to [[the-living-constitution]]
when core organizational values evolve. Amendments are treated as schema migrations: version-controlled,
regression-tested offline before promotion, and applied atomically to active agents.

Addresses the Guardian's requirement for real-time compliance tracking and the Orchestrator's
requirement for system migrations without deadlocks. See [[stakeholder-personas]].

---

## Analogy: Database Schema Migration

Constitutional amendments work like database migrations:

| Database Migrations | Constitutional Amendments |
|---|---|
| Schema version file | Constitutional version tag |
| Migration script (`.sql`) | Amendment delta file (`.md`) |
| Regression test suite | Offline golden dataset evaluation |
| Staging environment | Shadow evaluation against active contracts |
| Production promotion | PR merge with CI gate passing |

---

## Amendment Lifecycle

```
DRAFT → OFFLINE_EVAL → SHADOW_EVAL → ACTIVE
```

### DRAFT
Amendment written as a version-controlled text delta file. Format:

```
AMENDMENT-{version}-{YYYY-MM-DD}.md

---
amends: THE_LIVING_CONSTITUTION.md
version: x.y.z
type: ADDITIVE | RESTRICTIVE | DEFINITIONAL
replaces_clause: "..."
new_clause: "..."
rationale: "..."
---
```

### OFFLINE_EVAL
The amendment is evaluated asynchronously against offline golden datasets.
Golden datasets are frozen snapshots of prior C-RSP contracts and their
verified outcomes. If the amendment changes how any prior outcome would be
classified, it is flagged for human review before proceeding.

### SHADOW_EVAL
The amendment runs in parallel with the current constitution against active
agent workloads. Divergences between old and new constitutional evaluations
are logged but not acted on. This surfaces emergent behavioral changes before
promotion.

### ACTIVE
The amendment is promoted to production via PR merge on the TLC repo.
TLC's `fde-crsp-verify` CI check must pass. All active agents receive
updated token-isolated context headers with the new constitutional version.
In-flight contracts complete under the prior version; new contracts open
under the new version.

---

## Backward Compatibility

Contracts hold a `constitution_version` field in their header. The amendment
engine maintains a version resolution table so the Skeptic engine can evaluate
a contract under the constitutional version it was opened with.

```json
{
  "contract_id": "...",
  "constitution_version": "1.2.0",
  "opened_at": "ISO-8601"
}
```

---

## Conflict Detection

If a new amendment conflicts with a currently ACTIVE contract:
1. The conflict is logged to the audit trail.
2. The in-flight contract completes under its locked version.
3. The amendment's promotion is blocked until the conflicting contract closes.

---

## Open Questions

- How many amendment cycles before a full constitutional rewrite is warranted?
- Who has authority to draft an amendment when Corey is not available?
- Should golden datasets be public (auditable by external parties)?

---

## Relationships

- [[the-living-constitution]] — the document this engine amends
- [[crsp-build-contracts]] — contracts hold a constitution_version lock
- [[multi-agent-trust-hierarchy]] — all agents receive updated headers on promotion
- [[professional-skeptic]] — must stay version-aware to evaluate historic contracts
- [[stakeholder-personas]] — Guardian drives this, Orchestrator implements it, Hawk defers post-launch
