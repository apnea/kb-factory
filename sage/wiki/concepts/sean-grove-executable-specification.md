---
concept: sean-grove-executable-specification
entity_type: concept
aliases: ["make the specification executable"]
sources: ["../corpus/The Industry Is Catching Up The Only Way to Generate AI Code That Works.md"]
confidence: medium
created_at: 2026-12-22T09:07:00Z
---

# Sean Grove Executable Specification

## Definition

The Sean Grove executable specification is a formulation of the idea that in AI-assisted programming, the specification — not the code — should be the primary artifact, and that this specification must be **executable**: machine-checkable rather than prose. Sean Grove of OpenAI expressed it at the AI Engineer World's Fair as: *"Make the specification executable. Feed the spec to the model and test against the spec."* The principle holds that humans should state intent as behavior-level specifications that can be automatically verified, while giving the AI agent total freedom over *how* to implement but none over *what* is required.

## How it works

The approach inverts the traditional relationship between code and specification:

1. **Human writes intent as an executable spec.** Instead of writing prose requirements or prompts, the human expresses desired end-to-end behavior in a formal, testable format — acceptance tests, Gherkin scenarios, or similar behavior-level specifications.
2. **The spec is fed to the model.** The specification becomes the input (or part of the input) that drives code generation.
3. **The result is tested against the spec.** Because the spec is executable, the generated code is validated automatically. Success or failure is determined by the spec, not by a human reading code.
4. **Iteration is objective.** When the code fails the spec, the agent has a precise, machine-checkable target to correct against.

The underlying insight is that for all practitioners converging on this approach (Dave Farley, Bob Martin, Kent Beck, Grove), "the specification is the program" — the code is a regeneratable artifact whose only job is to satisfy the spec.

This addresses AI's core bottleneck: AI drastically accelerates *producing* code but makes it harder to specify precisely, verify what you got, and make progress in small steps ([[ai-worsens-hard-problems]]). When code can be generated at thousands of lines per minute, the limiting factor is no longer generation speed but *verification* speed. A test generated from code after the fact can only confirm what the code already does; intent must come from the human, in a form that measures the result.

## Variants

- **Acceptance test-driven development (ATDD)** — Farley's own twenty-year-old practice: driving every change through a failing behavior-level test, now applied to agent work. See [[acceptance-test-driven-development]].
- **Gherkin-style executable specs** — Bob Martin surrounds agents with Gherkin tests, unit tests, mutation testing, and QA metrics without reading the code. See [[gherkin]].
- **TDD with agents** — Kent Beck and Adam Tornhill retain only the core rule of driving changes through failing tests. See [[kent-beck-tdd-superpower-with-agents]].
- **Spec-driven development tools** — GitHub's Spec Kit, Amazon's Kiro, and Tessl declare intent the source of truth, but their specs are written in prose/markdown. Critics (Gojko Adzic, Colin Eberhardt's "Cody's Law," Birgitta Böckeler) argue these *stop one step short*: a prose spec is a prompt with a longer word count, and nothing fails when the agent violates it. The Grove formulation distinguishes itself precisely by demanding executability rather than prose.
- **Verification-first agent workflows** — Anthropic's [[claude-code]] guidance reflects the same principle: do not ship what you cannot verify.

## Trade-offs

- **Upfront effort shifted to specification.** Writing precise, executable behavior specs is hard intellectual work; it does not eliminate human expertise but relocates it ([[human-expertise-necessary-for-ai-automation]]).
- **Specs can under-specify.** Even formal test suites may miss edge cases; Adzic found real specifications often live in unit and integration tests beyond the acceptance layer.
- **Large steps still fail.** As Beck notes, "80% of a payroll system in one prompt is the same thing as 0%" — executability alone does not solve the small-steps problem if scope is too big.
- **Unverified output degrades.** Per Dan Luu, "anything that's not well tested gets stochastically degraded" — executable specs are the defense, but coverage gaps compound with scale.
- **Prose specs don't fail.** The key limitation of markdown-based alternatives: without a machine-checkable spec, the human is reduced to reading generated code and hoping.

## See also

- [[acceptance-test-driven-development]]
- [[ai-coding-industry-convergence-on-atdd]]
- [[ai-worsens-hard-problems]]
- [[claude-code]]
- [[executable-specification]]
- [[gherkin]]
- [[human-expertise-necessary-for-ai-automation]]
- [[kent-beck-tdd-superpower-with-agents]]