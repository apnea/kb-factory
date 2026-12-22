---
concept: spec-driven-development-tools
entity_type: concept
aliases: ["Amazon Kiro", "GitHub Spec Kit", "Tessl"]
sources: ["The Industry Is Catching Up The Only Way to Generate AI Code That Works.md"]
confidence: medium
created_at: 2026-12-22T09:16:44Z
---

# Spec Driven Development Tools

## Definition

Spec Driven Development (SDD) tools are software tools that place a formal specification — rather than directly written code — at the center of the development workflow. The developer's primary artifact is a structured, often executable specification of *what* the software must do; the implementation is then generated, verified, or iteratively refined against that specification. In the context of AI-assisted coding, SDD tools use the specification as the controlling input for AI code generation, constraining the model's output to behavior that the spec explicitly demands.

## How it works

The typical workflow proceeds in phases:

1. **Specification authoring.** The developer writes a spec describing intent, requirements, behavior, and constraints — often in a structured format such as user stories, acceptance criteria, or executable scenarios (e.g., [[gherkin]] Given/When/Then syntax).
2. **Spec refinement.** The specification is reviewed and made unambiguous. Ideally it becomes an [[executable-specification]] — runnable as tests — so that "correct" has a mechanical definition.
3. **Plan generation.** The tool decomposes the spec into an implementation plan: architecture, modules, data contracts.
4. **Code generation.** An AI agent generates code from the plan. Crucially, the spec functions as an [[agent-constraint-environment]]: the agent is steered toward the spec's acceptance criteria rather than free-form generation.
5. **Verification loop.** Generated code is validated against the executable spec. Failures feed back as concrete, actionable error signals for the agent to fix, iterating until the spec passes.

The key insight is that the specification becomes the interface between human intent and machine output. Instead of reviewing and correcting generated code line by line, developers evaluate behavior: does the implementation satisfy the spec? This shifts effort from "writing code that works" to "writing specs that cannot be misunderstood" — and aligns with [[codys-law]], the observation that the bottleneck in AI coding moves to clearly specifying intent.

## Variants

- **GitHub Spec Kit.** An open-source toolkit formalizing the SDD lifecycle: `/specify` to create a spec, `/plan` to derive a technical plan, `/tasks` to break the plan into implementable units, and `/implement` to execute. It is workflow- and agent-agnostic, integrating with various AI coding agents.
- **Amazon Kiro.** An AI-powered IDE built around SDD, with three artifacts: requirements (EARS-format user stories with acceptance criteria), a technical design, and a task list derived from both, which agents then implement.
- **Tessl.** A platform positioning "spec-centric development": specs become the primary, persistent artifact, and code is treated as a regenerable projection of the spec.
- **Roll-your-own ATDD workflows.** Many practitioners independently arrived at the same pattern — writing acceptance tests or [[gherkin]] scenarios first, then having agents implement against them — a case of [[independent-discovery-of-atdd]]. This is essentially [[acceptance-test-driven-development]] (ATDD) revived as the natural control loop for AI agents.
- **Classical precursors.** Formal specification languages, model-driven development, and BDD frameworks (Cucumber et al.) predate AI, though SDD tools add generation and agentic iteration.

## Trade-offs

- **Spec quality becomes the bottleneck.** Ambiguous, incomplete, or contradictory specs yield plausible but wrong code. Writing precise specs is a skill distinct from (and often harder than) writing code.
- **Overspecification vs. underspecification.** Too much detail turns the spec into pseudo-code; too little leaves the agent guessing. Finding the right abstraction level is nontrivial.
- **Verification limits.** Specs that pass don't guarantee correctness beyond the specified cases — untested edge cases, security issues, and quality attributes (performance, maintainability) can still be wrong. Techniques like [[mutation-testing]] can measure whether an executable spec actually discriminates broken implementations.
- **Rigidity.** Heavy process (full spec → design → tasks) can slow exploration and prototyping, where direct prompting is faster.
- **Spec drift.** If code is edited directly without updating the spec, the spec rots and its value as the source of truth erodes.
- **Convergence signal.** The rapid, independent emergence of Spec Kit, Kiro, Tessl, and ad-hoc ATDD workflows suggests convergence of the industry on the same underlying idea — see [[ai-coding-industry-convergence-on-atdd]] — but also risks lock-in to immature, fast-churning tooling.

## See also

- [[acceptance-test-driven-development]]
- [[agent-constraint-environment]]
- [[ai-coding-industry-convergence-on-atdd]]
- [[codys-law]]
- [[executable-specification]]
- [[gherkin]]
- [[independent-discovery-of-atdd]]
- [[mutation-testing]]