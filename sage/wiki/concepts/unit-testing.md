---
concept: unit-testing
entity_type: technique
aliases: []
sources: ["The Industry Is Catching Up The Only Way to Generate AI Code That Works.md"]
confidence: high
created_at: 2026-12-02T18:51:34Z
---

# Unit Testing

## Definition

Unit testing is the practice of verifying the behavior of the smallest independently testable pieces of a program — typically functions, methods, or classes — in isolation from the rest of the system. A unit test exercises a unit with controlled inputs and asserts that the resulting outputs, events, or state changes match expectations. Because each test targets a small, isolated piece, failures localize quickly: when a unit test breaks, the defect is usually in the unit under test or in the test's assumptions about it.

In the context of AI-assisted programming discussed by Dave Farley, unit testing takes on a second role: tests act as machine-checkable constraints on code-generating agents. Bob Martin, for example, reportedly no longer reads the code his agents write, instead surrounding them with "extreme constraints" — unit tests, Gherkin tests, QA procedures, quality metrics, and [[mutation-testing]] — so that violations fail loudly rather than requiring human inspection. Unit tests are one layer of this broader strategy of [[verification-instead-of-code-review]].

## How it works

A unit test typically follows the arrange-act-assert pattern:

1. **Arrange** the unit under test and its inputs, replacing real dependencies (databases, networks, clocks, other objects) with test doubles — stubs, fakes, mocks — so the test exercises only the unit's own logic.
2. **Act** by invoking the unit with those inputs.
3. **Assert** that returned values, emitted events, or state changes match expected behavior.

A well-designed unit test has four properties: it runs in milliseconds (so whole suites complete in seconds), it is deterministic (no flakes, no dependence on ordering or environment), it is isolated (one unit per test, one logical reason to fail), and it states its intent clearly enough that a reader can reconstruct the expected behavior from the test alone. Test frameworks automate discovery, execution, and reporting, and the resulting fast feedback loop lets developers — or agents — verify changes within seconds of making them. The suite also functions as a regression safety net: any change that breaks previously verified behavior is flagged immediately.

Two mechanisms make unit tests effective as constraints:

- **Isolation** — by severing dependencies, a unit test attributes failure to a specific unit, which makes the feedback actionable rather than a mere signal that "something is broken."
- **Executability** — a unit test is a formal, checkable statement of expected behavior, unlike prose. Colin Eberhardt's observation (cited in Farley's talk) that code is a formal language you can reason about, test, and prove — while markdown is not — applies equally to tests: they are among the few specification artifacts that fail when violated, making them building blocks of an [[executable-specification]].

### Unit tests and AI code generation

Farley's talk frames unit testing within a broader verification problem. AI agents change the economics of producing code but make specifying, verifying, and taking small steps harder: prompts are vaguer than programs, models change more than asked, and agents can produce thousands of lines per day (Steve Yegge reports 12,000 lines/day) that no human can review meaningfully. Executable tests — unit-level and above — become the primary verification channel.

A critical caveat from the source: asking an agent to write tests *after* generating code fails, because a test derived from code can only confirm what the code already does. Intent must come from humans, expressed in a form that measures the result — which pushes the most meaningful tests up toward behavior-level specifications. Gojko Adzic found the same dynamic in spec-driven tools: GitHub's Spec Kit markdown specs "lacked tons of detail," with the real specification ending up in unit and integration tests. Emily Bache's formulation, cited by Farley, is that *all* the tests together form the specification, whoever wrote each kind.

Unit tests also illustrate the [[what-how-separation]] that governs testing AI-generated code: a test that specifies *what* a unit should do (observable behavior, inputs and outputs) survives an agent freely rewriting the implementation, while a test that encodes *how* the unit works internally couples the specification to one particular solution and churns when the implementation changes. The same separation explains why acceptance-level tests written in [[gherkin]] can grant an agent freedom over implementation while pinning down intent.

## Variants

- **Test-driven development (TDD)** — unit tests written *before* the code they verify, driving design through the [[red-green-refactor]] cycle. Kent Beck, TDD's best-known advocate, calls it a "superpower" when working with agents.
- **Acceptance test-driven development ([[acceptance-test-driven-development]])** — tests moved up to specifications of end-to-end behavior, often written in [[gherkin]], giving an agent freedom over *how* but not *what*. Adam Tornhill, after 25 years of TDD, dropped fine-grained red-green-refactor for agent work but kept one rule: every change driven by a failing test — with the tests now being behavior-level specifications.
- **Integration tests** — exercise multiple units together, sacrificing localization for realism. Unit and integration tests together carried the real specification in Adzic's Spec Kit analysis.
- **Classical vs. mockist styles** — the "Detroit" school isolates only at test boundaries and uses real collaborators where practical; the "London" (mockist) school isolates every collaborator with mocks, verifying interactions as well as results. The choice determines how implementation-coupled the suite becomes.
- **Mutation testing** — deliberately introduces small faults into the code to check whether the unit tests detect them, measuring test *quality* rather than code coverage. Part of Bob Martin's constraint envelope for agents.
- **Characterization (golden-master) tests** — capture what code *currently* does, useful for safely refactoring or replacing legacy code, but explicitly not statements of intent; this is the mode a test-generator falls into when it derives tests from existing code.
- **Property-based testing** — asserts invariants over generated input ranges rather than specific examples, broadening the input space a unit test covers.
- **Test doubles taxonomy** — stubs (canned return values), fakes (working lightweight implementations), spies (recording interactions), mocks (pre-scripted expectations), chosen according to whether the test verifies state or interaction.

## Trade-offs

- **Localization vs. realism.** Isolation makes failures precise but removes exactly the interaction bugs that integration and end-to-end tests catch; a test strategy needs layers, not just units.
- **Behavior vs. implementation coupling.** Fine-grained unit tests tend to encode implementation structure. With agents rewriting implementations freely, tests coupled to internal structure churn or become noise — the reason Tornhill abandoned fine-grained TDD for agent work while keeping failing-test-first. This is the practical cost of blurring the [[what-how-separation]].
- **Tests as post-hoc rationalization.** Tests written from the code (by humans or agents) only confirm current behavior. Per Farley, this is why test-generation-after-the-fact fails for AI work: intent must be injected by humans through tests written *before* or independently of the code.
- **Coverage is a weak proxy.** Line coverage says nothing about whether assertions are meaningful; mutation testing exists precisely because high-coverage suites can still miss defects.
- **Maintenance cost.** Large unit suites are code that must be kept correct and current; brittle or redundant tests cost more than they protect, and the cost compounds as agents rewrite the code under them.
- **Not a complete specification alone.** Per Bache, the specification is the union of all test kinds; unit tests alone sit too low to express user-facing intent, which is why the industry convergence documented in [[ai-coding-industry-convergence-on-atdd]] treats unit tests as one layer of a broader verification strategy — the executable constraints that replace human reading of AI-generated code — rather than the whole of it.

## See also

- [[acceptance-test-driven-development]]
- [[ai-coding-industry-convergence-on-atdd]]
- [[executable-specification]]
- [[gherkin]]
- [[mutation-testing]]
- [[red-green-refactor]]
- [[verification-instead-of-code-review]]
- [[what-how-separation]]