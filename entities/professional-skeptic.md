---
title: Professional Skeptic
created: 2026-05-10
updated: 2026-06-01
type: entity
tags: [failure-detection, governance, crsp, agent, tool-use]
sources: []
confidence: high
---


## Overview

Professional Skeptic is a standalone public product and a registered TLC project.
It is a failure-detection agent that audits AI repositories, research claims, and
build plans by identifying: unsupported claims, missing evidence, build-readiness failures,
and governance risks.

Repo: `github.com/coreyalejandro/professional-skeptic`

---

## Stack

- Next.js App Router + TypeScript + ShadCN v4 + Tailwind v4
- LLM: Gemini 2.0 Flash (`gemini-2.0-flash-001`) via `GEMINI_API_KEY`
- GitHub ingestion via public REST API (metadata + README — partial)
- Stateless MVP (no persistence by design)

---

## Core Capabilities

1. Paste raw text (claim, plan, build contract) → get findings with severity ratings
2. GitHub repo URL → ingest metadata + README → audit for unsupported claims
3. Export findings as Markdown

---

## Finding Types

- Unsupported claims (stated without evidence)
- Build-readiness failures (claims of completeness without verification)
- Governance risks (missing contracts, unresolved authority questions)
- Evidence gaps (referenced artifacts that don't exist)

---

## Architectural Footprint (Hardened)

The Skeptic runs as a **decoupled Small Language Model (SLM)** fine-tuned
exclusively for adversarial evaluation. It reads from an independent context
stream and executes in parallel with primary agents via speculative execution.

This resolves the Delivery Hawk / Guardian tension from [[stakeholder-personas]]:
- Guardian's isolation requirement: the Skeptic has no access to the primary agent's
  full context — only the claim payload and the active constitutional version.
- Delivery Hawk's latency requirement: parallel execution means the Skeptic's evaluation
  does not add to the critical path of the user-facing request.

---

## Anti-Gaming Safeguards (Dual-Check Sandboxing)

To defend against adversarial build plans that attempt to game the Skeptic:

1. Before reviewing a claim, the Skeptic tests the proposed build steps in an
   isolated, simulated state-evaluation block.
2. The simulation exercises the claim's tool invocations against a synthetic
   environment — not live state — and checks whether the resulting tool output
   hashes match what the claim asserts.
3. A claim that passes simulation but fails hash verification is flagged
   as `ADVERSARIAL_MANIPULATION` — a finding type distinct from a simple evidence gap.

The simulated block has no write access to any real system. It is a read-only
replay environment.

---

## Evidence Standard

For a claim to pass Skeptic review, it must present a complete Cryptographic
Validation Payload (CVP) as defined in [[evidence-schema]]:

1. A verified input intent signature
2. A secure hash of the utilized tool's output
3. A multi-point contract conformance score

Claims that present partial CVPs are routed to the [[asymmetric-circuit-breaker]]
for gate-type classification before the Skeptic makes a PASS/FAIL determination.

---

## Governance

- Contract: `CRSP-PROFESSIONAL-SKEPTIC-001`
- TLC registration: PR #53 (opened 2026-05-08)
- Lifecycle state: Draft (not yet Active)
- Baseline commit: `47c5bc3d4bf76b82004b4b175f5c74cd6464f977`

---

## Open Questions

- When does GitHub ingestion expand to full source file fetching?
- What's the trigger for flipping lifecycle to Active?
- Does the audit engine need a `contested:` flag output for genuinely ambiguous claims?
- How is the SLM fine-tuned — what dataset? Who maintains it?

---

## Relationships

- [[the-living-constitution]] — governing authority, registered project
- [[crsp-build-contracts]] — the contract that authorized its build
- [[evidence-schema]] — the standard the Skeptic evaluates claims against
- [[asymmetric-circuit-breaker]] — routes partial CVPs to gate classification
- [[stakeholder-personas]] — its architecture resolves the form-factor tension
- [[multi-agent-trust-hierarchy]] — Skeptic runs alongside agents in the trust hierarchy
- [[corey-alejandro]] — author
