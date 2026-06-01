---
title: Evidence Schema (Minimum Evidence Standard)
created: 2026-06-01
updated: 2026-06-01
type: concept
tags: [evidence, crsp, governance, failure-detection, contract]
sources: []
confidence: high
---


## Definition

The Evidence Schema defines the minimum set of verifiable evidence types required
for a C-RSP contract gate to be marked complete. It standardizes what counts as
"sufficient evidence" for autonomous claim passage through a [[professional-skeptic]]
review.

Agreed by all three [[stakeholder-personas]] as Table-Stakes.

---

## Minimum Evidence Set

A claim must present all three of the following to pass a Skeptic review:

### 1. Verified Input Intent Signature
A structured record of the original intent as stated in the contract's UNRESOLVED block,
confirmed unchanged at gate evaluation time. Prevents retroactive intent reframing.

```json
{
  "intent_id": "string",
  "stated_at": "ISO-8601",
  "contract_id": "string",
  "intent_hash": "sha256-hex"
}
```

### 2. Tool Output Hash
A secure hash of the specific tool output being claimed as evidence. This binds the
claim to a concrete, reproducible artifact — not a summary or paraphrase.

```json
{
  "tool_id": "string",
  "invocation_id": "string",
  "output_hash": "sha256-hex",
  "captured_at": "ISO-8601"
}
```

### 3. Multi-Point Contract Conformance Score
A scored evaluation of the claim against the contract's constitutional constraints.
Produced by the [[professional-skeptic]] engine. Must meet threshold to pass.

```json
{
  "claim_id": "string",
  "evaluated_by": "skeptic-engine-version",
  "scores": {
    "scope_conformance": 0.0,
    "evidence_completeness": 0.0,
    "constitutional_alignment": 0.0
  },
  "overall": 0.0,
  "threshold": 0.85,
  "result": "PASS | FAIL"
}
```

---

## Full Cryptographic Validation Payload

These three components combine into the Cryptographic Validation Payload (CVP)
that must be attached to any claim before a [[contract-window]] can close as SUCCESS:

```json
{
  "cvp_version": "1.0",
  "intent_signature": { ... },
  "tool_output_hash": { ... },
  "conformance_score": { ... },
  "cvp_hash": "sha256-hex of above three fields"
}
```

The `cvp_hash` is what gets written into the immutable audit log. It makes the payload
tamper-evident: any post-hoc modification of the three components breaks the hash.

---

## Evidence Types by Gate

| Gate Type | Minimum Evidence Required |
|---|---|
| Critical | Full CVP (all three components) |
| Non-Critical | Tool output hash + scope conformance score only |

---

## What Does NOT Count as Evidence

- Summaries or paraphrases of tool output
- Claimed completeness without a tool invocation record
- Self-attestation by the agent performing the work
- Screenshots or human-readable logs without a hash

---

## Open Questions

- Should CVP support multiple tool output hashes for compound claims (e.g., test suite runs)?
- What is the right threshold for conformance scores in non-production environments?
- Should intent signatures chain across Series A/B/C contracts?

---

## Relationships

- [[crsp-build-contracts]] — evidence schema is embedded in every C-RSP gate
- [[professional-skeptic]] — evaluates claims against this schema
- [[asymmetric-circuit-breaker]] — gate type determines which evidence fields are required
- [[contract-window]] — CVP is required before a window can close as SUCCESS
