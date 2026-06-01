---
title: Asymmetric Circuit-Breaker
created: 2026-06-01
updated: 2026-06-01
type: concept
tags: [governance, crsp, contract, agent, failure-detection]
sources: []
confidence: high
---


## Definition

The Asymmetric Circuit-Breaker is the partial-completion routing model inside
[[crsp-build-contracts]]. Verification gates are explicitly typed as Critical or
Non-Critical. The behavior on failure differs by type — hence "asymmetric."

This resolves the core tension between the Delivery Hawk (tolerates partial success)
and the Guardian (demands hard stop on any failure). See [[stakeholder-personas]].

---

## Gate Types

### Critical Gates
Direct behavioral alignment checks. Failure here means the agent's output violates
a constitutional constraint or the contract's stated scope.

**On failure:**
1. Build contract is instantly revoked.
2. The execution step is zeroed out (not partially committed).
3. A pre-compiled fallback safety message is returned to the client endpoint.
4. The event is written to the immutable audit log with severity CRITICAL.
5. Top-level state is aborted — no downstream steps execute.

### Non-Critical Gates
Metadata and structural checks (format validation, completeness checkers, schema
conformance). Failure here indicates a quality issue, not a safety violation.

**On failure:**
1. A high-priority WARNING is logged to the system dashboard.
2. The sub-agent's blast radius is isolated (it cannot propagate state to siblings).
3. Execution continues in degraded safety mode.
4. The degraded mode is flagged in the V&T statement at contract close.

---

## Gate Execution

Every gate — Critical or Non-Critical — automatically pipes its result into the
immutable audit log at execution time. The log entry contains:

```json
{
  "gate_id": "string",
  "gate_type": "CRITICAL | NON_CRITICAL",
  "status": "PASS | FAIL",
  "timestamp_utc": "ISO-8601",
  "contract_id": "string",
  "agent_id": "string",
  "evidence_hash": "string"
}
```

---

## Interaction with Contract Window Exit States

A Non-Critical gate failure sets the contract's resolution to `DEGRADED_PASS`
(a sub-state of SUCCESS used for monitoring). A Critical gate failure forces
the resolution to `CONSTITUTIONAL_VIOLATION`. See [[contract-window]] for the
full exit state enumeration.

---

## Blast Radius Isolation

When a Non-Critical gate fails, the failing sub-agent is quarantined:
- It cannot write to shared state stores.
- It cannot trigger further tool calls.
- Its output is marked `[UNVERIFIED — DEGRADED MODE]` in the audit trail.

---

## Relationships

- [[crsp-build-contracts]] — the framework this circuit-breaker operates inside
- [[contract-window]] — exit states map to circuit-breaker outcomes
- [[professional-skeptic]] — the Skeptic engine that classifies gate types
- [[evidence-schema]] — defines what constitutes a passing gate
- [[stakeholder-personas]] — the tension this pattern resolves
