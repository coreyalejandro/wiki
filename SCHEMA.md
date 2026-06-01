# Wiki Schema

## Domain
AI Safety, Constitutional Governance, and Neurodivergent-Aware Systems.
This wiki tracks Corey Alejandro's working domain: AI safety research,
constitutional AI governance frameworks (TLC), failure-detection tooling,
alignment concepts, and the human-AI relational infrastructure needed for
high-stakes, high-trust agent deployments.

## Conventions
- File names: lowercase, hyphens, no spaces (e.g., `constitutional-ai.md`)
- Every wiki page starts with YAML frontmatter (see below)
- Use `[[wikilinks]]` to link between pages (minimum 2 outbound links per page)
- When updating a page, always bump the `updated` date
- Every new page must be added to `index.md` under the correct section
- Every action must be appended to `log.md`
- Provenance markers: on pages synthesizing 3+ sources, append `^[raw/articles/source.md]`
  at the end of paragraphs whose claims come from a specific source

## Frontmatter
```yaml
---
title: Page Title
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: entity | concept | comparison | query | summary
tags: [from taxonomy below]
sources: [raw/articles/source-name.md]
confidence: high | medium | low
contested: true   # optional, set when unresolved contradictions exist
---
```

## Tag Taxonomy

### AI Safety
- alignment          # Value alignment, goal misgeneralization
- constitutional-ai  # Constitutional methods, rule-governed behavior
- failure-detection  # Auditing, skeptic tools, governance checks
- oversight          # Human oversight, interpretability, monitoring
- red-teaming        # Adversarial probing, jailbreaks, robustness

### Governance
- governance         # Frameworks, contracts, decision authority
- crsp               # C-RSP build contracts specifically
- tlc                # The Living Constitution project
- contract           # Contract Window, binding agreements
- evidence           # Evidence registries, truth surfaces

### Research
- research           # Academic work, papers, experiments
- benchmark          # Evaluations, benchmarks
- interpretability   # Mechanistic interpretability, circuits
- emergent           # Emergent capabilities, scaling

### People and Orgs
- person             # Individual researchers, practitioners
- lab                # AI labs (Anthropic, DeepMind, OpenAI, etc.)
- company            # AI companies, startups
- community          # Communities, initiatives, coalitions

### Architecture
- agent              # Agent architecture, agentic systems
- tool-use           # Tool-calling, MCP, function calling
- memory             # Persistent memory, knowledge bases
- multi-agent        # Multi-agent systems, orchestration

### Meta
- comparison         # Side-by-side analyses
- timeline           # Historical sequences
- controversy        # Contested claims
- prediction         # Forecasts, polymarket, futures

## Page Thresholds
- Create a page when an entity/concept appears in 2+ sources OR is central to one source
- Add to existing page when a source mentions something already covered
- DON'T create a page for passing mentions, minor details, or out-of-domain items
- Split a page when it exceeds ~200 lines
- Archive a page when its content is fully superseded

## Entity Pages
One page per notable entity (person, org, project, tool). Include:
- Overview / what it is
- Key facts and dates
- Relationships to other entities ([[wikilinks]])
- Source references

## Concept Pages
One page per concept or topic. Include:
- Definition / explanation
- Current state of knowledge
- Open questions or debates
- Related concepts ([[wikilinks]])

## Update Policy
When new information conflicts with existing content:
1. Check dates — newer sources generally supersede older ones
2. If genuinely contradictory, note both positions with dates and sources
3. Mark in frontmatter: `contradictions: [page-name]`
4. Flag for user review in lint report
