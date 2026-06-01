---
title: Contract Window
created: 2026-05-10
updated: 2026-05-10
type: concept
tags: [contract, agent, governance, crsp, alignment]
sources: []
confidence: high
---

# Contract Window

## Definition

The Contract Window is the minimal trust surface between a human and an agent.
It defines exactly:
- What task the agent is authorized to do
- What scope it is allowed to operate in
- What it must NOT do (explicit prohibitions)
- What constitutes completion (exit conditions)
- Who has authority to expand scope (only the human, never the agent)

## Core Principle

An agent with no contract window is a liability. An agent with a well-formed
contract window is a precision tool. The window is small by design — smaller window,
smaller blast radius when the agent makes a mistake.

## Relationship to C-RSP

[[crsp-build-contracts]] are the formal, evidence-gated implementation of the Contract Window idea.
A C-RSP contract IS an explicit contract window with operations, evidence gates, and a V&T close.

## Portfolio Demo

The Contract Window concept is demoed on `coreyalejandro.com` as an interactive widget in
Section 3 of the portfolio — it lets visitors explore what a constrained task scope looks like
vs. an unconstrained one.

## Why It Matters for AI Safety

The Contract Window is a direct application of [[alignment]] thinking at the task level:
- Specifies the intended goal precisely
- Limits the action space
- Requires evidence of completion before authority is returned to the agent

## Relationships

- [[crsp-build-contracts]] — formal implementation
- [[the-living-constitution]] — TLC enforces contract windows across all projects
- [[alignment]] — operationalizes alignment at task level
- [[agent-architecture]] — contract window is a key design primitive for safe agents
- [[corey-alejandro]] — author

## Open Questions

- How do you write a contract window for open-ended research tasks?
- What's the right failure mode when an agent detects scope ambiguity — stop, ask, or log?
