---
title: Contract Window
created: 2026-05-10
updated: 2026-06-01
type: concept
tags: [contract, agent, governance, crsp, alignment]
sources: []
confidence: high
---


## Definition

The Contract Window is the minimal trust surface between a human and an agent.
It defines exactly:
- What task the agent is authorized to do
- What scope it is allowed to operate in
- What it must NOT do (explicit prohibitions)
- What constitutes completion (exit conditions)
- Who has authority to expand scope (only the human, never the agent)

---

## Core Principle

An agent with no contract window is a liability. An agent with a well-formed
contract window is a precision tool. The window is small by design — smaller window,
smaller blast radius when the agent makes a mistake.

---

## Deterministic Exit Conditions

Every Contract Window must resolve to exactly one of the following typed exit states.
No agent may remain in an open window indefinitely.

```json
{
  "status": "SUCCESS" | "EXPIRED" | "MALFORMED_OUTPUT" | "CONSTITUTIONAL_VIOLATION"
}
```

| Status | Meaning |
|---|---|
| `SUCCESS` | All Critical gates passed. CVP verified. Window closes cleanly. |
| `EXPIRED` | Window reached its maximum allowed duration without resolving. Auto-abort. |
| `MALFORMED_OUTPUT` | Agent returned output that does not conform to the declared output schema. |
| `CONSTITUTIONAL_VIOLATION` | A Critical gate failed. Execution zeroed. See [[asymmetric-circuit-breaker]]. |

A `DEGRADED_PASS` sub-state of SUCCESS is recorded when one or more Non-Critical gates
failed but all Critical gates passed. Execution completed; the degradation is flagged
in the V&T statement.

These exit states are agreed by all three [[stakeholder-personas]] as Table-Stakes.
They eliminate hanging requests (Hawk), system resource exhaustion (Orchestrator),
and unmonitored execution leaks (Guardian).

---

## Granularity: Macro-Intent Boundaries

Contract Windows are enforced at **macro-intent transition boundaries** — not at
individual tool invocations.

A macro-intent transition is a state change in what the agent is trying to accomplish,
not in which tool it calls. Examples:
- Transitioning from a data-read loop to an external API mutation
- Transitioning from local computation to a network write
- Transitioning from subtask completion to result delivery to the parent

Internal tool calls within a single macro-intent block use lightweight regex/validator
checks instead of full constitutional evaluation. This keeps latency bounded while
maintaining safety at the boundaries that matter.

This granularity decision resolves the Hawk / Orchestrator / Guardian tension in
[[stakeholder-personas]].

---

## Nesting: Maximum Depth 2

Sub-agents can open nested Contract Windows. The maximum nesting depth is 2 layers
from the root orchestrator contract.

```
Root Contract Window (depth 0)
  └── Sub-Agent Window (depth 1)
        └── Nested Sub-Agent Window (depth 2) — maximum
```

At depth 2, a sub-agent that needs to delegate further work must create a **parallel
contract window** at the same depth as its parent — not a deeper nested window.
This prevents context-window collapse and infinite evaluation loops.

The orchestrator enforces depth tracking. Any attempt to open a window at depth 3
is refused with a `MALFORMED_OUTPUT` status.

---

## Relationship to C-RSP

[[crsp-build-contracts]] are the formal, evidence-gated implementation of the Contract Window idea.
A C-RSP contract IS an explicit contract window with operations, evidence gates, and a V&T close.

---

## Portfolio Demo

The Contract Window concept is demoed on `coreyalejandro.com` as an interactive widget in
Section 3 of the portfolio — it lets visitors explore what a constrained task scope looks like
vs. an unconstrained one.

---

## Why It Matters for AI Safety

The Contract Window is a direct application of [[alignment]] thinking at the task level:
- Specifies the intended goal precisely
- Limits the action space
- Requires evidence of completion before authority is returned to the agent

---

## Open Questions

- How do you write a contract window for open-ended research tasks?
- What's the right failure mode when an agent detects scope ambiguity — stop, ask, or log?
- How does EXPIRED differ from MALFORMED_OUTPUT when a timed-out agent returns partial output?

---

## Relationships

- [[crsp-build-contracts]] — formal implementation
- [[the-living-constitution]] — TLC enforces contract windows across all projects
- [[alignment]] — operationalizes alignment at task level
- [[agent-architecture]] — contract window is a key design primitive for safe agents
- [[asymmetric-circuit-breaker]] — gate failures map to window exit states
- [[evidence-schema]] — CVP required before SUCCESS close
- [[multi-agent-trust-hierarchy]] — nesting depth enforcement lives here
- [[stakeholder-personas]] — granularity and exit states address all three personas
- [[corey-alejandro]] — author
