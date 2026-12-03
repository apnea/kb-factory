---
concept: executable-specification
entity_type: concept
aliases: ["behavior-level executable specification"]
sources: ["The Industry Is Catching Up The Only Way to Generate AI Code That Works.md"]
confidence: medium
created_at: 2026-12-02T18:51:12Z
---

# Executable Specification

An **executable specification** (also called a *behavior-level specification*) is a statement of intended system behavior written in a form a machine can run and evaluate — typically automated acceptance tests, behavior-level scenarios, or other checkable criteria — rather than in prose. In AI-assisted programming it defines the division of authority between humans and coding agents: humans specify *what* the system must do in verifiable form, while the agent gets total freedom over *how* to implement it and none over *what* it implements. As Dave Farley puts it, "the specification is the program"; Sean Grove of OpenAI phrases the operating rule as "make the specification executable"; Emily Bache as "the tests together are the specification"; Farley again as "agents free over how, constrained over what."

The concept and its application to AI agents are surveyed in Farley's talk "The Industry Is Catching Up: The Only Way to Generate AI Code That Works" (Modern Software Engineering channel), the primary source for this article. The independent arrival of multiple practitioners and vendors at the same conclusion is traced in [[ai-coding-industry-convergence-on-atdd]].

## Definition

An executable specification is distinguished from a *prose specification* (a markdown document, prompt, or checklist) by one property: **violating it causes a mechanical failure**. When an AI agent produces code that breaks a prose spec, nothing fails — a human must read the code and hope it matches the document. When the agent breaks an executable spec, a test run turns red. This shifts verification of *what* from human judgment to automated checking, while leaving *how* — the implementation — entirely to the agent (see [[what-how-separation]]).

The specification must also be written **from intent, independent of the code under test**. A test generated from existing code can only confirm what the code already does; it is tautological and cannot detect a wrong implementation of the intent. Intent must come from humans, expressed in a form that measures the result.

## How it works

The practice rests on the observation that programming has always faced three hard problems: **specify precisely what you want**, **verify that you got it**, and **make progress in small steps**. AI coding assistants change the economics of producing code but make all three problems worse: prompts are vaguer than programs and open to misinterpretation, models change more than they were asked to, and generation speeds of thousands of lines per minute tempt steps so large that important changes drown in noise. Steve Yegge reports producing 12,000 lines of code a day with agents — more than any human can meaningfully review. Executable specifications address all three problems:

1. **Specify**: Humans write behavior-level tests — acceptance tests, [[gherkin]] scenarios, end-to-end tests — expressing intent as observable outcomes. Emily Bache frames all the tests together, whoever wrote each kind, as *the* specification.
2. **Drive**: The agent is given the specification and must make a failing test pass. Sean Grove of OpenAI: "Make the specification executable. Feed the spec to the model and test against the spec." Adam Tornhill abandoned fine-grained [[red-green-refactor]] for agent work but kept one rule: drive every change through a failing test, with tests raised to the level of end-to-end behavior.
3. **Verify automatically**: The spec is run, not read. Bob Martin no longer reads the code his agents write — [[verification-instead-of-code-review]] — instead surrounding them with "extreme constraints": [[unit-testing]], Gherkin tests, QA procedures, quality metrics, and [[mutation-testing]]. Anthropic's guidance for Claude Code likewise says: don't ship what you cannot verify.
4. **Keep steps small**: Because agents can generate huge volumes, changes are delivered one verifiable increment at a time so the signal of each test isn't lost. Kent Beck notes that 80% of a payroll system in one prompt is the same thing as 0% — it cannot be verified.

The method fails if the tests are written *after* the code or generated *from* it: such tests only codify existing behavior. This is why the human contribution — stating intent in executable form — is irreducible.

## Variants

- **Acceptance-test-driven development (ATDD)** — Farley's own approach, taught for twenty years: behavior-level acceptance tests written from intent drive all development. See [[acceptance-test-driven-development]].
- **Gherkin/BDD-style scenarios** — structured, readable executable acceptance criteria written in [[gherkin]]; the form used in Bob Martin's constraint regime.
- **Test-level escalation** — Tornhill's adaptation: drop [[unit-testing]]-level red-green-refactor granularity for agents, retain failing-test-first discipline at the end-to-end level.
- **Full TDD with agents** — Kent Beck's position: TDD remains a "superpower" when working with agents, at traditional granularity.
- **Prose-based spec-driven development (2025 wave)** — GitHub's **Spec Kit** (declaring intent the source of truth), Amazon's **Kiro** (structured acceptance criteria), **Tessl** (maintain the spec rather than the code, treating code as a regeneratable output), and ThoughtWorks' Technology Radar placement. Farley accepts their diagnosis but objects that their specifications are markdown prose — "a prompt with a longer word count."
- **Whole-test-suite-as-spec** — Bache's formulation: unit, integration, and acceptance tests collectively constitute the specification regardless of who authored each layer.

## Trade-offs

- **Intent authorship cannot be delegated.** The hard part — precisely stating what is wanted — remains human work. An executable specification trades the low cost of writing a vague prompt for the higher cost of writing precise, checkable intent; the agent removes implementation effort, not specification effort.
- **Tautology risk.** Tests written after the code, or generated from it, only confirm existing behavior and provide no constraint on the agent. Even tests written first can be so weak that many implementations pass them — which is why Martin's regime adds [[mutation-testing]] to prove the specification actually kills wrong implementations.
- **Granularity disagreement.** Practitioners diverge on test level: Beck keeps full red-green-refactor granularity, Tornhill escalates to end-to-end tests because unit-level discipline adds friction without payoff when the agent writes the units. Coarser tests are more robust to implementation churn but localize failures less precisely and run slower.
- **Throughput vs. verifiability.** Small, test-driven steps sacrifice some of the agent's generation speed to preserve signal. Large prompts produce unverifiable output — Beck's "80% is the same as 0%" — so the discipline caps step size even when the model could emit far more.
- **Passing tests are not proof of correctness.** The spec only checks behaviors someone thought to encode. Non-functional qualities (performance, security, design health of the *how*) need supplementary constraints such as quality metrics and QA procedures; code review of *what* is replaced, not all judgment.
- **Maintenance burden.** The specification must evolve with the system and stay authoritative; stale or wrong scenarios actively mislead the agent. Tessl's answer — treat the spec as the maintained artifact and code as regeneratable output — pushes this cost to the limit, but in Farley's view rests on prose that cannot mechanically fail, giving the *feel* of specification without its enforcement mechanism.

## See also

- [[acceptance-test-driven-development]]
- [[ai-coding-industry-convergence-on-atdd]]
- [[gherkin]]
- [[mutation-testing]]
- [[red-green-refactor]]
- [[unit-testing]]
- [[verification-instead-of-code-review]]
- [[what-how-separation]]