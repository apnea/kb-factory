---
concept: tests-written-after-code-are-tautological
entity_type: claim
aliases: ["test-after-code-failure", "tests generated from code only confirm what the code does"]
sources: ["../corpus/The Industry Is Catching Up The Only Way to Generate AI Code That Works.md"]
confidence: high
created_at: 2026-12-22T09:06:57Z
---

# Tests Written After Code Are Tautological

## Definition

Tests written after code are tautological: a test generated from already-written code can only confirm what the code already does, not what it was supposed to do. Such tests restate the implementation's existing behavior rather than measuring intent. In the context of AI-assisted programming, Dave Farley argues that asking an agent to write the tests *afterward* fails as a verification strategy, because the same model that produced the code will produce tests consistent with its own (possibly wrong) output. Intent must therefore come from humans *before* the code exists, in a form that can mechanically measure the result — an executable specification.

## How it works

The logical structure of the problem is circularity. When tests are derived from the code:

1. **The code is the source of truth.** The test author (human or agent) inspects the implementation and writes assertions matching its observed behavior.
2. **Bugs become invariants.** If the implementation misunderstands the requirement, the tests faithfully encode that misunderstanding, and everything passes.
3. **No independent signal exists.** A passing suite proves only consistency between code and tests — a tautology — not correctness relative to the actual goal.

This matters acutely with AI code generation because AI worsens the underlying hard problems: prompts are vaguer than programs, models change more than requested, and verification becomes the true bottleneck. As Dan Luu observes of agents at scale, "Anything that's not well tested gets stochastically degraded." Without independently specified tests, unverified behavior erodes across iterations.

The escape is to fix intent *first*: humans specify desired end-to-end behavior as executable acceptance tests (e.g., in [[gherkin]]), the agent then generates code freely, and the tests — which encode intent the agent never saw as implementation — act as a genuine oracle. The agent gets total freedom over *how* but none over *what*.

## Variants

- **Test-first in classical TDD.** Kent Beck's red-green-refactor applies the same principle at fine grain; Beck now calls TDD a "superpower with agents." Adam Tornhill dropped fine-grained TDD for agent work but kept one rule: drive every change through a failing test.
- **Acceptance-test-driven development.** Tests move up to behavior-level, end-to-end specifications — the whole suite forms the specification, per Emily Bache.
- **Spec-driven tools (partial implementations).** GitHub Spec Kit, Amazon Kiro, and Tessl treat intent as source of truth, but their specs are prose (markdown). Per Cody's Law, prose specifications lack the formality of code: nothing fails when the agent violates them, so they remain prompts with a longer word count. Only [[executable-specification]] escapes the tautology.
- **Post-hoc test generation.** The anti-pattern itself: agent writes code, then tests. Common with tooling like [[claude-code]] when users skip writing acceptance criteria first.

## Trade-offs

- **Front-loaded design effort.** Writing behavior specifications first requires humans to think precisely about intent before seeing any code — slower initially than generate-and-eyeball.
- **Specs can still be wrong or incomplete.** An executable spec fixes the tautology but not omission; it measures only what was specified.
- **Granularity tension.** Strict test-first at every micro-step may slow agent iteration; practitioners like Tornhill relax to "always a failing test first" at behavior level instead.
- **Scale limits.** Even with strong tests, very large agent steps (e.g., 12,000 lines/day per Steve Yegge, or Beck's "80% of a payroll system in one prompt is 0%") drown review and diagnosis in noise; tests must be paired with small increments.
- **Human involvement is irreducible.** The intent-bearing tests cannot themselves be delegated to the code-writing agent without reintroducing circularity — [[human-expertise-necessary-for-ai-automation]].

## See also

- [[acceptance-test-driven-development]]
- [[ai-coding-industry-convergence-on-atdd]]
- [[ai-worsens-hard-problems]]
- [[claude-code]]
- [[executable-specification]]
- [[gherkin]]
- [[human-expertise-necessary-for-ai-automation]]
- [[kent-beck-tdd-superpower-with-agents]]