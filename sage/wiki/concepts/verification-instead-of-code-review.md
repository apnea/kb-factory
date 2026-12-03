---
concept: verification-instead-of-code-review
entity_type: concept
aliases: ["no longer reads agent code"]
sources: ["The Industry Is Catching Up The Only Way to Generate AI Code That Works.md"]
confidence: medium
created_at: 2026-12-02T18:52:25Z
---

# Verification Instead of Code Review

## Definition

**Verification instead of code review** is the practice of establishing the correctness of code — particularly AI-generated code — through automated, executable checks rather than through humans reading the source. Instead of inspecting what the agent wrote line by line, developers state their intent as executable specifications and acceptance tests, and let those checks mechanically confirm or refute the result. The division of labor is strict: humans own the *what* (behavior, intent, acceptance criteria), the AI agent owns the *how* (implementation), and the verification suite is the only arbiter between them — a strict [[what-how-separation]]. Dave Farley describes the endpoint as "the specification is the program": the specification, not the code, becomes the artifact humans maintain and trust.

The concept is also captured by two of its most vivid expressions: practitioners who "no longer read agent-written code," and the strategy of "surrounding agents with verification constraints" in place of inspection.

## How it works

The mechanism rests on three pillars drawn from [[acceptance-test-driven-development]]:

1. **Executable intent comes first.** Before (or alongside) generation, humans write behavior-level specifications as running tests — often in [[gherkin]] or similar forms — that fail until the desired behavior exists. Because the specification is executable (see [[executable-specification]]), it can be fed to the model, and the model's output can be tested against it. Sean Grove of OpenAI distills the loop: "Make the specification executable. Feed the spec to the model and test against the spec."

2. **The agent gets total freedom over the "how", none over the "what".** Bob Martin's version: he no longer reads the code his agents write, but surrounds them with extreme constraints — [[unit-testing]], Gherkin acceptance tests, QA procedures, quality metrics, and [[mutation-testing]]. The agent may produce any implementation that passes the gates; the gates, not the reviewer, define acceptability.

3. **Tests act as pass/fail gates, and work proceeds in small steps.** Every change is driven by a failing test. Adam Tornhill abandoned the fine-grained [[red-green-refactor]] cycle for agent work but kept a single surviving rule — every change must be driven through a failing test — with the tests lifted to end-to-end behavioral specifications. Small steps matter because a thousand lines per minute tempts changes so large that important differences drown in noise; Kent Beck's point that 80% of a payroll system delivered in one prompt is the same thing as 0%.

The full operating loop is: state intent as a failing acceptance test → let the agent implement → run the gates → commit if green → repeat. Because the test suite is now the sole safety net, a second-order verification layer becomes necessary: the tests themselves must be validated. This is the role of mutation testing, which deliberately injects faults to confirm that the suite actually catches defects — verifying the verifier, not just the code.

The rationale is economic. AI collapsed the cost of *producing* code while leaving the cost of *knowing it is correct* unchanged. Steve Yegge reports 12,000 lines of code per day from agents — more than any human can review meaningfully. When generation outpaces inspection, inspection must be automated. Dan Luu's observation from running agents at scale makes the stakes explicit: "Anything that's not well tested gets stochastically degraded."

A critical constraint: the tests must encode *intent*, not be derived from the code. Asking the agent to write tests after producing the code fails structurally — a test generated from code can only confirm what the code already does. Intent must originate from humans, in a form that measures the result. This is why the practice demands specification-writing skill, not merely tooling: someone must know what "correct" means well enough to encode it before it exists.

## Variants

- **Bob Martin's constraint-wall approach.** Surround agents with unit tests, Gherkin acceptance tests, QA procedures, quality metrics, and mutation testing; never read the generated code directly.
- **Adam Tornhill's single-rule TDD.** Abandon red-green-refactor granularity for agent work, but keep one rule — every change driven through a failing test — with tests lifted to end-to-end behavioral specifications.
- **TDD as a superpower (Kent Beck).** Using the test suite as the control interface for agent-driven development, with changes kept small enough that failures localize their cause.
- **Spec-driven development tools.** GitHub Spec Kit (intent as source of truth), Amazon Kiro (structured acceptance criteria), and Tessl (maintain the spec, treat code as regeneratable output). These accept the diagnosis but implement specifications in prose; see Trade-offs.
- **Vendor guidance.** Claude Code's guidance — do not ship what you cannot verify — operationalizes the principle at the tooling level.

See [[ai-coding-industry-convergence-on-atdd]] for the broader pattern of practitioners and vendors independently arriving at this approach.

## Trade-offs

- **Prose specifications do not enforce anything.** The 2025 spec-driven tools diagnose the problem correctly but implement it in markdown. Per Cody's Law (Colin Eberhardt), code is a formal language you can reason about, test, and prove; markdown specifications lack that formality. A prose specification is a prompt with a longer word count — nothing fails when the agent violates it, returning you to reading code and hoping. Gojko Adzic found Spec Kit's markdown spec "lacked tons of detail," with the real spec ending up in unit and integration tests; Birgitta Böckeler reported agents frequently ignoring instructions despite templates, prompts, workflows, and checklists.
- **Verification quality caps code quality.** The test suite becomes the sole safety net, so weak tests silently certify wrong behavior. Mutation testing helps validate the tests themselves, at additional cost.
- **The bottleneck moves, it does not disappear.** Effort shifts from reading code to writing precise specifications. This demands specification-writing skill — the ability to know and encode what "correct" means before it exists — which is scarcer and harder to hire for than code literacy. The premium moves from implementation literacy to analysis and statement of intent.
- **Tests only verify what they encode.** Properties outside the gates — performance characteristics, subtle security issues, emergent interactions between components — remain invisible to a green suite. Dan Luu's stochastic degradation applies to everything the tests fail to cover, so coverage discipline becomes the real ceiling on trust.
- **Loss of incidental knowledge.** Reading code once taught reviewers the system as a side effect. Ceding inspection means humans know the specification deeply but the implementation not at all, which complicates diagnosis when the system misbehaves in ways the gates did not anticipate.

## See also

- [[acceptance-test-driven-development]]
- [[ai-coding-industry-convergence-on-atdd]]
- [[executable-specification]]
- [[gherkin]]
- [[mutation-testing]]
- [[red-green-refactor]]
- [[unit-testing]]
- [[what-how-separation]]