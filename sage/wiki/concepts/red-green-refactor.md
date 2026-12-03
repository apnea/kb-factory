---
concept: red-green-refactor
entity_type: technique
aliases: ["fine-grained red-green-refactor"]
sources: ["The Industry Is Catching Up The Only Way to Generate AI Code That Works.md"]
confidence: high
created_at: 2026-12-02T18:52:02Z
---

# Red Green Refactor

## Definition

**Red Green Refactor** (also called the red-green-refactor cycle or red/green/refactor) is the microcycle at the heart of Test-Driven Development: write a small test that fails because the behavior does not yet exist (*red*), write the simplest code that makes the test pass (*green*), then clean up the code's structure without changing its behavior, safe in the knowledge that the still-green tests pin that behavior (*refactor*). The names come from the colors test frameworks use to report failure and success. The cycle turns programming into a sequence of tiny, verifiable steps in which intent is captured first as an executable, failing test, and implementation follows. When practiced at the granularity of individual functions it is sometimes called *fine-grained red-green*; the same rhythm can also be lifted to coarser, behavior-level steps.

## How it works

1. **Red.** The developer states a new piece of desired behavior as a test and runs it. The test fails — often for trivial reasons at first (a missing method), later for substantive ones. The failure proves the test *can* fail, and the test now acts as a precise, executable statement of intent that is independent of any implementation.
2. **Green.** The developer writes just enough production code to make the test pass and nothing more. The point is not elegance but immediate feedback: the gap between intent and implementation is closed in one small, observable step. Kent Beck describes strategies for calibrating this step, such as "fake it till you make it," the "obvious implementation," and "triangulation" (generalizing only when a second example forces it).
3. **Refactor.** With the suite green, the developer removes duplication and improves names and structure. Because behavior is pinned by the tests, structural change is safe. Refactoring and extension are strictly separated: never do both at once.

Repeating this loop at small granularity yields a design that grows out of tested behavior, a suite of regression tests, and — as practitioners like Emily Bache and Dave Farley emphasize — a body of tests that *is* the specification of the system.

The cycle maps directly onto the three persistent problems of programming Dave Farley identifies: specifying precisely what you want (the red test), verifying you got it (the green run), and making progress in small steps (the loop itself). Each step is short enough that mistakes surface immediately rather than getting lost in noise. Step size is the critical variable: Beck's example of prompting for "80% of a payroll system" in one go is equivalent to taking no TDD step at all, because intent that large cannot be verified. The same "verify everything, every step" posture underlies [[verification-instead-of-code-review]].

## Variants

- **Unit-level TDD (the classic cycle).** Fine-grained red-green-refactor on individual classes and functions, exercising code through [[unit-testing]], as taught in Beck's *Test-Driven Development by Example*.
- **[[acceptance-test-driven-development]] (ATDD).** The same red-green rhythm lifted from units to end-to-end behavior: the failing test is an executable specification of user-visible behavior, often written in [[gherkin]] as an [[executable-specification]]. Dave Farley has taught this variant for twenty years, framing it as an instance of [[what-how-separation]]: humans state the *what*, and freedom over the *how* is delegated.
- **Outside-in / London school.** Drives the cycle from acceptance-level tests downward, mocking collaborators on the way in, then implementing inward.
- **AI-agent variants.** Adam Tornhill, after 25 years of TDD, dropped fine-grained red-green-refactor when working with coding agents but kept the one rule he considers load-bearing: drive every change through a failing test, with tests moved up to end-to-end behavior specifications. In this coarse-grained form, the human owns the *red* step (expressing intent as a failing test), while the agent performs *green* — and some *refactor* — under constraints such as quality metrics and [[mutation-testing]], the posture Bob Martin advocates. This shift is part of a broader [[ai-coding-industry-convergence-on-atdd]].
- **Spec-driven development tools** (e.g., GitHub Spec Kit, Amazon Kiro, Tessl) attempt a prose-spec-first workflow, but critics note a markdown specification lacks the formality of code: nothing fails when the agent violates it.

## Trade-offs

- **Perceived slowness and discipline cost.** The cycle demands writing tests before code and taking steps far smaller than many developers' habit; without discipline, the refactor step — the first casualty — is skipped and design quality erodes.
- **Displacement in AI-assisted work.** When agents produce thousands of lines per day (Steve Yegge reports 12,000), fine-grained cycles become unreviewable by humans, and per Farley, larger steps risk important changes "drowning in noise" — a payoff that would make the whole approach worthless if it held. The resolution is coarser, behavior-level steps rather than abandoning the failing-test-first rule.
- **Tests written after code cannot express intent.** Asking an agent to generate tests after the fact fails, because a test derived from the code can only confirm what the code already does. The red step — intent from a human in a form that measures the result — is the part that must not be delegated.
- **Prose specs are prompts with more words.** Replacing the red test with a markdown document reintroduces ambiguity, since nothing executable fails on violation.
- **Trust in the tests themselves.** A green suite is only as good as its assertions, which is why [[mutation-testing]] is used to check that tests actually detect injected faults, and why under-specified areas "stochastically degrade" at scale, in Dan Luu's observation.
- **Step-size calibration.** Too large a step is equivalent to zero: intent cannot be verified. The cycle's value depends on keeping each step small enough to verify — which, for agent work, means end-to-end specifications rather than unit micro-cycles.

## See also

- [[acceptance-test-driven-development]]
- [[ai-coding-industry-convergence-on-atdd]]
- [[executable-specification]]
- [[gherkin]]
- [[mutation-testing]]
- [[unit-testing]]
- [[verification-instead-of-code-review]]
- [[what-how-separation]]