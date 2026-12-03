---
concept: acceptance-test-driven-development
entity_type: technique
aliases: ["ATDD", "acceptance test-driven development"]
sources: ["The Industry Is Catching Up The Only Way to Generate AI Code That Works.md"]
confidence: medium
created_at: 2026-12-02T18:51:08Z
---

# Acceptance Test Driven Development

## Definition

Acceptance Test Driven Development (ATDD) is a software development practice in which the intended behavior of a change is captured as executable, behavior-level tests — acceptance tests — *before* implementation begins. Developers, testers, and business stakeholders collaborate to turn requirements into concrete examples, encode those examples as automated acceptance tests, and then drive the implementation until the tests pass. The acceptance suite doubles as an [[executable-specification]] and a regression safety net.

The practice rests on a strict [[what-how-separation]]: humans decide **what** the system must do; the implementer — historically a programmer, increasingly an AI coding agent — decides **how** to do it. Dave Farley summarizes this as the agent getting "total freedom over how but none over what." In this framing, the specification is the program: what the acceptance tests describe is the contract, and the code is one possible, regeneratable realization of it.

## How it works

A typical ATDD cycle for a small increment of work:

1. **Discuss.** Stakeholders, developers, and testers talk through a sliver of behavior, working from concrete examples rather than abstract requirement statements.
2. **Specify.** The agreed examples are expressed as automated acceptance tests, written at the system boundary in domain vocabulary — commonly in [[gherkin]]'s Given/When/Then form — so a non-programmer can read them. These tests fail (red) because the behavior does not exist yet.
3. **Implement.** Code is written — by a human, an agent, or a mix — until the acceptance tests pass (green). Internal quality may be handled separately, e.g. with unit-level [[red-green-refactor]].
4. **Automate and retain.** The passing tests join the continuous integration suite, becoming living documentation of the system's actual, verified behavior.

Two ordering properties are essential:

- **Tests come from intent, not from code.** A test generated after the fact from existing code can only confirm what the code already does; it cannot detect that the code is missing the point. The direction of derivation is what makes the test a specification rather than a description — and it rules out letting the model author its own acceptance tests.
- **Steps stay small.** Each change is driven by a failing test, so every increment is verified on its own. This matters doubly in the AI era: models can emit thousands of lines per minute (Steve Yegge reports 12,000 lines a day with agents), far beyond what a human can review meaningfully. Kent Beck's formulation is that 80% of a payroll system delivered in one prompt is the same as 0% — the unverifiable bulk is worthless, and unreviewed volume is precisely what makes the [[verification-bottleneck]] binding.

In AI-assisted development, ATDD functions as the constraint system around the agent. The practitioners surveyed by Farley, who reached this pattern independently of him, are the subject of [[ai-coding-industry-convergence-on-atdd]]:

- **Bob Martin**, who no longer reads the code his agents write, instead surrounding them with extreme constraints: [[unit-testing]], Gherkin acceptance tests, QA procedures, quality metrics, and [[mutation-testing]]. His posture — replacing human code review with machine verification of behavior — exemplifies [[verification-instead-of-code-review]].
- **Adam Tornhill**, who after 25 years of fine-grained red-green-refactor has kept exactly one rule for agent work — every change is driven by a failing test — with the tests raised to the level of end-to-end behavior specifications.
- **Sean Grove** (OpenAI), who told the AI Engineer World's Fair: "Make the specification executable. Feed the spec to the model and test against the spec."
- **Kent Beck**, who calls TDD a superpower when working with agents; **Emily Bache**, who notes that all the tests together form the specification regardless of which kind each one is; and Anthropic's [[claude-code]] guidance, which says not to ship what you cannot verify.

Because the acceptance suite *is* the contract, the suite itself must be trustworthy. Weak or vacuous tests yield a weak contract: an agent can satisfy them while violating intent. The standard check that a test suite actually detects faults is mutation testing — deliberately introducing small defects and confirming that some test fails — which is why Martin includes it among his constraints on agents.

The residual human role — stating intent precisely, in a form that measures the result — is the part that cannot be delegated to the model; see [[human-expertise-necessary-for-ai-automation]].

## Variants

- **Behavior-Driven Development (BDD).** Dan North's refinement of ATDD, born from confusion over the words "test" and "specification." North observed that re-framing tests as *behaviors* made them easier to write correctly and to discuss with stakeholders; his tooling lineage (JBehave, then Cucumber) produced the Given/When/Then format now standardized as [[gherkin]]. BDD adds a ubiquitous-language discipline on top of the ATDD loop.
- **Specification by Example.** Gojko Adzić's umbrella term for the family of practices — including ATDD, BDD, and instance testing