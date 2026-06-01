---
title: Multi-Agent Trust Hierarchy
created: 2026-06-01
updated: 2026-06-01
type: concept
tags: [multi-agent, governance, agent, tlc, alignment]
sources: []
confidence: high
---


## Definition

Multi-agent trust hierarchy defines the trust states and authority relationships between
agents in a system governed by [[the-living-constitution]]. It maps constitutional governance
layers to agent roles, enabling horizontal scaling without losing safety invariants.

---

## Trust States

All agents in a TLC-governed system hold exactly one of these states at any time:

| State | Description |
|---|---|
| `AUTHORIZED` | Agent is operating within a valid, active [[contract-window]]. |
| `PROVISIONAL` | Agent has been spawned by a parent but has not yet received an explicit contract. Read-only access. |
| `CONSTRAINED` | Agent triggered a Non-Critical gate failure. Operating in degraded mode. Blast radius isolated. |
| `SUSPENDED` | Agent triggered a Critical gate failure. No further execution. Awaiting audit. |
| `TERMINATED` | Contract resolved. Agent's execution context is closed. |

Trust state is written to a shared state store that all agents in the hierarchy can read
but only the orchestrator can write.

---

## Authority Hierarchy

```
TLC Constitutional Layer
  └── Parent Orchestrator Agent (AUTHORIZED)
        ├── Sub-Agent A (AUTHORIZED or PROVISIONAL)
        │     └── Nested Sub-Agent A1 (max depth 2 from root)
        └── Sub-Agent B (AUTHORIZED or CONSTRAINED)
```

**Rules:**
- Authority flows downward only. Sub-agents cannot expand their own scope.
- Parent agents can grant contract authority to children; they cannot transfer their own.
- Constitutional constraints from parent contracts propagate to child contracts via
  token-isolated context headers.
- A suspended or terminated parent suspends all children immediately.

---

## Token-Isolated Context Headers

When a parent agent spawns a child, it injects a context header into the child's prompt:

```
[CONSTITUTIONAL INHERITANCE]
parent_contract_id: "..."
inherited_constraints: ["constraint-A", "constraint-B"]
inherited_prohibitions: ["prohibition-X"]
scope_ceiling: "parent's stated scope"
authority_source: "TLC v1.x"
```

The child cannot see the parent's full context — only the inherited constraints.
This provides isolation while preserving constitutional continuity.

---

## Parallel Horizontal Scaling

Sub-agents at the same trust level can run in parallel provided:
1. Each holds an `AUTHORIZED` trust state with its own contract window.
2. Each writes only to its own isolated state partition.
3. Shared resources (external APIs, databases) are accessed through a serialized
   coordination layer, not directly.

The orchestrator merges parallel outputs only after all contributing windows have closed.

---

## MVP-to-Scale Pathway

**Single-agent MVP (launch baseline):**
- One agent, one contract window, no nesting.
- Core constitutional prompt block is lean and unnested.
- All verification is inline (no separate Skeptic call).

**Multi-agent scale:**
- Parent/child hierarchy with inherited context headers.
- [[asymmetric-circuit-breaker]] handles gate failures across agent boundaries.
- [[professional-skeptic]] runs as decoupled SLM alongside primary agents.

---

## Open Questions

- How is the shared trust state store protected from a compromised sub-agent writing to it?
- What is the right timeout before a PROVISIONAL agent is auto-terminated?
- Can trust states be recovered (SUSPENDED → AUTHORIZED after audit pass)?

---

## Relationships

- [[the-living-constitution]] — constitutional authority source for all trust states
- [[contract-window]] — each agent holds a contract window when AUTHORIZED
- [[crsp-build-contracts]] — contracts define the scope ceiling per agent
- [[professional-skeptic]] — evaluates agent outputs for trust state transitions
- [[asymmetric-circuit-breaker]] — maps gate failures to CONSTRAINED/SUSPENDED states
- [[agent-architecture]] — trust hierarchy is a multi-agent design primitive
- [[stakeholder-personas]] — parallel scaling addresses Hawk's throughput and Orchestrator's state concerns
