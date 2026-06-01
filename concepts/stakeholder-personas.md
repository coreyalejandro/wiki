---
title: Stakeholder Personas & Conflicting Priorities
created: 2026-06-01
updated: 2026-06-01
type: concept
tags: [governance, agent, multi-agent, alignment, crsp]
sources: []
confidence: high
---


## Overview

Three archetypes that surface in every LLM governance and safety design review.
They are not straw men — each represents a legitimate set of constraints.
Understanding where they agree and where they conflict is prerequisite to building
systems that survive contact with production.

---

## The Delivery Hawk (Velocity-Driven Product Lead)

Obsessed with rapid deployments, ultra-low latency, minimizing token spend, and
seamless UX. Views safety guardrails as structural friction and potential performance
bottlenecks. Not reckless — just optimizing for a different loss function.

**Primary concerns:**
- API round-trip latency per user request
- Token cost per operation
- Time-to-ship for features gated behind safety checks
- Perceived product polish (no visible failure states)

**Where they yield:** Accepts safety overhead when it is asynchronous, bounded,
and invisible to the user. Will accept a degraded safety mode over a hard stop.

---

## The Guardian (Chief AI Safety & Risk Officer)

Prioritizes absolute alignment, deterministic safety boundaries, rigorous evidence
loops, and total immunity to adversarial manipulation. Zero tolerance for unverified
agent behavior. Will accept velocity loss to prevent a safety violation.

**Primary concerns:**
- Context contamination across agent boundaries
- Adversarial prompt injection bypassing safety checks
- Unverified claims passing as complete
- Constitutional violations going unlogged

**Where they yield:** Yields to operational feasibility when an alternative provides
equivalent isolation guarantees at lower cost (e.g., a fine-tuned SLM instead of a
fully separate model instance).

---

## The Orchestrator (Multi-Agent Core Systems Architect)

Focused on system state machines, modularity, elegant error routing, data schemas,
and preventing execution deadlocks or infinite loops across asynchronous sub-agents.
Wants systems that compose predictably at depth.

**Primary concerns:**
- Deterministic exit conditions on every contract boundary
- Nesting depth limits to prevent context-window collapse
- Circuit-breaker patterns for partial completions
- Parallel sub-agent coordination without state corruption

**Where they yield:** Accepts that not every micro-step needs a full constitutional
evaluation — lightweight validators at internal tool calls, full evaluation at
macro-intent transitions.

---

## Synthesized Master List

| Item | Tier | Agreement |
|---|---|---|
| Deterministic Exit Conditions | Table-Stakes | 3/3 |
| Skeptic Gaming Defenses | Essential | 3/3 |
| Skeptic Architectural Footprint | Essential | 3/3 |
| Minimum Evidence Schemas | Table-Stakes | 3/3 |
| Contract Window Granularity | Essential | 2/3 (Hawk, Orchestrator) |
| Partial Completion Routing | High-Value | 2/3 (Hawk, Orchestrator) |
| Constitutional Evolutionary Engine | High-Value | 2/3 (Guardian, Orchestrator) |
| Nested Window Management | High-Value | 2/3 (Orchestrator, Guardian) |
| Single-Agent MVP Baseline | Table-Stakes | 2/3 (Hawk, Orchestrator) |

---

## Key Adjudications

### Skeptic Form Factor
Guardian wants full model isolation. Hawk rejects double-hop latency.
**Resolution:** Decoupled SLM fine-tuned exclusively for adversarial evaluation,
running in parallel with speculative execution. See [[professional-skeptic]].

### Partial Completion Handling
Hawk wants tolerant partial success. Guardian demands hard stop on any failure.
**Resolution:** [[asymmetric-circuit-breaker]] — gates typed Critical vs Non-Critical.
Non-Critical failure = degraded mode. Critical failure = immediate top-level abort.

### Contract Window Granularity
Orchestrator + Guardian want per-tool-call windows. Hawk refuses micro-overhead.
**Resolution:** Windows enforced at macro-intent transition boundaries only.
Internal tool calls use lightweight regex/validator checks. See [[contract-window]].

---

## Relationships

- [[asymmetric-circuit-breaker]] — partial completion resolution
- [[contract-window]] — granularity adjudication applied here
- [[professional-skeptic]] — form-factor adjudication applied here
- [[evidence-schema]] — evidence standard agreed by all 3 personas
- [[crsp-build-contracts]] — the contract framework all three operate within
