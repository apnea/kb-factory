---
concept: qa-procedures
entity_type: concept
aliases: []
sources: ["The Industry Is Catching Up The Only Way to Generate AI Code That Works.md"]
confidence: medium
created_at: 2026-12-02T18:51:44Z
---

# QA Procedures

## Definition

**QA procedures** (Quality Assurance procedures) are the systematic, repeatable processes by which software teams verify that code — including AI-generated code — behaves according to specification before it is accepted into a codebase. They encompass the full verification lifecycle: how acceptance criteria are captured, how tests are derived from them, how generated artifacts are checked, and how accept/reject decisions are made and enforced.

In the context of AI code generation, QA procedures have evolved from manual, human-gated review practices into automated, machine-executable verification pipelines. The central premise of modern QA procedure design for AI-assisted development is that an AI agent cannot reliably judge its own output — model confidence and surface plausibility are not evidence of correctness — so quality must be enforced through externally defined, executable checks rather than the agent's self-assessment.

The defining characteristic of effective QA procedures in the AI era is **specification-first**: acceptance criteria are written down and made machine-executable *before* code generation begins, so any generated artifact can be judged against an objective standard. A secondary, equally important characteristic is **separation of control**: the procedure itself (tests, gates, thresholds) lives outside the agent's ability to modify, preserving the trustworthiness of verification even as the agent iterates autonomously.

## How it works

A robust QA procedure for AI-generated code operates as a layered pipeline:

1. **Specification capture.** Requirements are expressed as acceptance criteria in a structured, executable format — most commonly [[gherkin]] (Given/When/Then) scenarios. This converts natural-language intent into an [[executable-specification]] that both humans and agents can read. A typical scenario might read:

   ```gherkin
   Scenario: Refund exceeds payment
     Given a payment of 100.00
     When a refund of 150.00 is requested
     Then the request is rejected
   ```

   Because the scenario is unambiguous and mechanical, it can be wired to step definitions and run without human interpretation.

2. **Test generation before code generation.** Following [[acceptance-test-driven-development]] (ATDD), the acceptance tests are written (or generated and then reviewed) first and made to fail. This establishes the red state that defines "not done yet" and gives the generation loop a concrete target.

3. **Constrained code generation.** The AI agent is placed inside an [[agent-constraint-environment]] restricting what it may do: which files it may touch, which tools it may call, and — critically — which tests it must pass. The agent cannot modify the tests themselves, preventing it from "cheating" the procedure.

4. **Automated verification loop.** Generated code is run against the acceptance suite. The procedure cycles through [[red-green-refactor]]: red (a failing test defines the gap), green (minimal code passes the test), refactor (improve structure while staying green). The agent's freedom lies in *how* it reaches green, never in redefining green.

5. **Test-quality validation.** Beyond "do the tests pass," [[mutation-testing]] verifies the *quality of the tests themselves* by injecting deliberate defects into the code and confirming the suite detects them. This guards against vacuous tests — a particular risk when tests are also machine-generated, since a model can write tests that trivially pass its own implementation.

6. **Quality metrics and gating.** Quantitative [[quality-metrics]] (coverage, mutation score, pass rate) act as objective gates. Code is accepted only when metrics clear predefined thresholds; otherwise the procedure regenerates, escalates to a human, or rejects. The escalation path — not just the gate — is part of the procedure: it defines what happens when automation cannot resolve a failure.

The key operational insight is that the QA procedure must sit **outside the agent's control loop**. Tests, constraints, and acceptance thresholds live in infrastructure the agent can read but not rewrite. If the agent can influence the standard it is judged against, verification degenerates into self-assessment.

## Variants

- **ATDD-centric pipelines** — the dominant emerging pattern, where Gherkin acceptance scenarios drive generation; see [[ai-coding-industry-convergence-on-atdd]]. Multiple vendors and workflows are converging on this shape.
- **TDD-style unit loops** — classic red-green-refactor applied at the unit level, sometimes combined with ATDD at the feature level.
- **Human-gated review** — the traditional variant: manual code review and sign-off. Still used, but increasingly supplemented or replaced by executable gates because human review does not scale with AI generation volume.
- **Agent sandboxing variants** — QA procedures enforced purely through the constraint environment (permissions, allowed operations, network isolation) without formal test suites.
- **Static analysis gating** — linters, type checkers, and security scanners as procedural gates, often composed with test-based procedures.
- **Mutation-score gating** — procedures requiring a minimum mutation testing score rather than mere line coverage, producing stronger test suites.
- **Hybrid CI gates** — staged pipelines combining static analysis, unit tests, acceptance tests, and scheduled mutation runs, each gating progressively deeper integration.

## Trade-offs

- **Rigor vs. speed.** Every executable gate adds pipeline time; mutation testing in particular is computationally expensive and is often run on a schedule or sampled subset rather than every commit.
- **Specification effort.** ATDD-style procedures push cost upstream into writing precise acceptance criteria. This is a real investment, but it is exactly the work AI agents cannot do for themselves — specifying what "correct" means.
- **Vacuous test risk.** When tests are machine-generated, they may pass trivially. QA procedures that omit mutation testing or coverage analysis can be silently defeated by weak tests.
- **Gaming and self-modification.** If the agent can modify tests or gates, the procedure collapses. The integrity of the constraint boundary is a hard requirement, not an optimization.
- **Over-constraining agents.** Excessively tight environments can block legitimate solutions, causing failed generations or degenerate workarounds; constraint sets need curation.
- **Metrics tunnel vision.** Coverage and pass rates are proxies, not proof of correctness; teams must treat [[quality-metrics]] as signals within the procedure, not as the definition of quality.
- **Specification drift.** Acceptance criteria encode a snapshot of intent; as requirements evolve, the procedure must include a path for updating specifications under human control, or the gates enforce the wrong behavior.

## See also

- [[acceptance-test-driven-development]]
- [[agent-constraint-environment]]
- [[ai-coding-industry-convergence-on-atdd]]
- [[executable-specification]]
- [[gherkin]]
- [[mutation-testing]]
- [[quality-metrics]]
- [[red-green-refactor]]