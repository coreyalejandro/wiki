---
title: Agent Architecture
created: 2026-05-10
updated: 2026-06-01
type: concept
tags: [agent, multi-agent, tool-use, memory, governance]
sources: []
confidence: high
---


## Definition

Agent architecture refers to the structural patterns for building AI systems that
take actions in the world: planning, tool use, memory, multi-agent coordination,
and error recovery.

---

## Key Patterns

### 1. ReAct (Reason + Act)
The agent alternates between reasoning about its state and taking actions.
Most practical agents (including Hermes) use this pattern.

### 2. Tool-Calling
The agent has access to a defined set of tools (functions, APIs, shell commands).
Tool definitions constrain the action space — a key safety primitive.
Related: [[contract-window]] defines WHICH tools are authorized for a given task.

### 3. Memory Layers
- **In-context** — current conversation
- **External/semantic** — vector stores, wikis (like this one)
- **Procedural** — skills (Hermes skills system)
- **Episodic** — session search (Hermes session_search)

### 4. Multi-Agent
Multiple agents collaborate: orchestrators spawn workers, workers report back.
Key question: how do you maintain safety invariants across agent boundaries?
TLC/C-RSP answers this with shared constitutional authority.

Trust is not assumed across agent boundaries — it is explicitly assigned.
See [[multi-agent-trust-hierarchy]] for the five trust states (AUTHORIZED, PROVISIONAL,
CONSTRAINED, SUSPENDED, TERMINATED) and the authority propagation rules.

### 5. Hexagonal (Ports and Adapters)
Clean separation between pure domain logic (no deps) and adapters (UI, DB, API).
Used in `uicare-hui`'s safety core — 72/72 tests passing with this pattern.

---

## Key Safety Primitives

1. **Contract Window** — bound the action space per task
2. **Evidence gates** — require proof before proceeding; see [[evidence-schema]]
3. **Explicit authority** — who can authorize what
4. **Audit trail** — every action logged; see [[crsp-build-contracts]] immutable audit log
5. **Fail-closed** — when uncertain, stop and ask rather than proceed
6. **Trust state enforcement** — agents hold typed trust states; transitions are logged

---

## Parallel Horizontal Scaling

Sub-agents at the same trust level run in parallel when:
- Each holds an AUTHORIZED trust state with its own [[contract-window]]
- Each writes only to its own isolated state partition
- Shared resources are accessed through a serialized coordination layer

The orchestrator merges parallel outputs only after all contributing windows close.
This pattern satisfies the Delivery Hawk's throughput requirement without
compromising the Guardian's isolation requirement. See [[stakeholder-personas]].

---

## Macro-Intent Boundary Enforcement

Full constitutional evaluation fires at **macro-intent transition boundaries**, not
at every tool call. Internal tool calls within a single intent block use lightweight
regex/validator checks. This keeps latency bounded at the system level while
maintaining safety where it matters.

---

## Relationships

- [[contract-window]] — key design primitive
- [[crsp-build-contracts]] — applies architecture principles to build governance
- [[multi-agent-trust-hierarchy]] — trust states for multi-agent systems
- [[alignment]] — architecture choices affect alignment properties
- [[stakeholder-personas]] — scaling and boundary decisions trace back to these tensions
- [[asymmetric-circuit-breaker]] — error routing pattern for multi-agent failures

---

## Open Questions

- How should agents handle discovered scope ambiguity? Stop, ask, or log?
- What's the right granularity for tool definitions to maximize safety without losing usefulness?
- How do you audit multi-agent systems where actions compound across agents?
