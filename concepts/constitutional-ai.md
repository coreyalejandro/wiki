---
title: Constitutional AI
created: 2026-05-10
updated: 2026-05-10
type: concept
tags: [constitutional-ai, alignment, oversight, governance]
sources: []
confidence: high
---

# Constitutional AI

## Definition

Constitutional AI (CAI) is an alignment method developed by Anthropic in which
a language model is trained to critique and revise its own outputs according to
a written set of principles (the "constitution"). Rather than relying purely on
human preference labels, CAI uses AI feedback: the model generates responses,
evaluates them against the constitution, revises them, and the revised outputs
become training data.

## Key Steps

1. Supervised learning phase: model generates responses, critiques them against
   the constitution ("Is this harmful?"), revises them
2. RLHF phase: use AI feedback (RLAIF) to score responses using constitution principles
3. Result: model that is helpful, harmless, and honest with explicit constitutional grounding

## Why It Matters for Governance

CAI operationalizes the idea that values can be articulated as a written document
and used to govern model behavior. This is the direct inspiration for [[the-living-constitution]]
— Corey applies the same principle to build contracts and governance:
state the constitution explicitly, enforce it mechanically, trace every decision to it.

## Limitations

- The constitution itself is not audited externally (who writes it?)
- The model's interpretation of principles can drift
- Does not prevent misuse by operators who write a bad constitution

## Current State

- Anthropic ships Claude with CAI as the alignment backbone
- Academic papers: "Constitutional AI: Harmlessness from AI Feedback" (Bai et al., 2022)
- Open questions: how to audit constitutions, how to handle constitutional amendments

## Relationships

- [[anthropic]] — developed CAI
- [[alignment]] — CAI is one approach to alignment
- [[the-living-constitution]] — applies CAI principles to software governance
- [[oversight]] — CAI is a form of AI-assisted oversight
