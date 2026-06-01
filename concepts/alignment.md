---
title: Alignment
created: 2026-05-10
updated: 2026-05-10
type: concept
tags: [alignment, constitutional-ai, oversight, research, controversy]
sources: []
confidence: medium
---

# Alignment

## Definition

The alignment problem: how do we build AI systems that reliably pursue the goals
we actually intend, rather than proxies, misspecifications, or emergent instrumental goals?

## Subproblems

1. **Value specification** — can we formally state what we want?
2. **Value learning** — can the model learn values from human feedback?
3. **Goal misgeneralization** — will learned values hold out-of-distribution?
4. **Deceptive alignment** — could a model behave aligned during training and misaligned after?
5. **Corrigibility** — can we correct or shut down an AI that resists correction?

## Major Approaches

- **RLHF** (Reinforcement Learning from Human Feedback) — train on human preferences
- **Constitutional AI** ([[constitutional-ai]]) — critique + revise using a written constitution
- **Interpretability** — understand what the model is actually doing internally
- **Scalable oversight** — use AI to assist humans in evaluating AI outputs at scale
- **Debate** — AI systems argue; humans evaluate the debate
- **Formal verification** — prove properties about model behavior (limited, hard to scale)

## Current State (2026)

- RLHF is the practical backbone of all major deployed models
- CAI is deployed in Claude
- Mechanistic interpretability has advanced (Anthropic's circuits work, dictionary learning)
- No model has been certified aligned — it's empirical engineering, not proof
- Frontier models (GPT-4 class and above) may have capabilities that outpace oversight tools

## Relationship to Corey's Work

Corey's [[the-living-constitution]] and [[crsp-build-contracts]] apply alignment principles
at the build/governance layer: specify intent formally, enforce it mechanically, audit everything.
This is operational alignment — making AI-assisted development safe at the task level.

## Relationships

- [[constitutional-ai]] — one major approach
- [[anthropic]] — leading alignment research lab
- [[the-living-constitution]] — applies alignment principles to governance
- [[contract-window]] — operationalizes alignment at task level

## Contested Areas

- Is RLHF sufficient for frontier models? (contested: many researchers say no)
- Does interpretability scale to frontier-model capabilities? (open)
- Is corrigibility achievable without sacrificing usefulness? (open)
