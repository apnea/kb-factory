---
concept: what-how-separation
entity_type: concept
aliases: ["agent freedom over how but none over what"]
sources: ["The Industry Is Catching Up The Only Way to Generate AI Code That Works.md"]
confidence: medium
created_at: 2026-12-02T18:51:42Z
---

# What/How Separation

## Definition

What/How separation is the principle — articulated most prominently by Dave Farley in the context of AI-assisted programming, and condensed in the slogans "freedom over how, none over what" and "humans specify intent, agents decide implementation" — that responsibility for software development should be split along the line between *intent* and *implementation*. Humans state **what** the system should do as precise, executable, behavior-level specifications, while the AI coding agent receives total freedom over **how** to achieve it — and none over what. The human owns the specification; the agent owns the code. Because the specification is executable, it becomes the program's definition of correctness, and the agent's output is judged solely by whether it passes. This is the core mechanism of [[acceptance-test-driven-development]] applied to AI code generation, and the central claim of [[ai-coding-industry-convergence-on-atdd]]: the only way to generate AI code that reliably works.

## How it works

The workflow inverts the traditional division of labor:

1. **Humans write the spec first.** Intent is captured as executable acceptance tests — behavior-level specifications of end-to-end outcomes, often expressed in [[gherkin]] or similar readable, executable formats. This yields an [[executable-specification]].
2. **The spec is fed to the model.** Sean Grove of OpenAI, speaking at the AI Engineer World's Fair, condensed the method: "Make the specification executable. Feed the spec to the model and test against the spec."
3. **The agent writes code with total freedom.** It may choose structure, algorithms, naming, and architecture — the "how" — unconstrained except by the spec.
4. **The tests arbitrate.** Passing tests signal done; failing tests signal not done. Because the specification executes, nothing depends on a human reading the generated code and hoping it is right — the practice of [[verification-instead-of-code-review]]. Bob Martin reportedly no longer reads the code his agents write at all, instead surrounding them with extreme constraints: [[unit-testing]], Gherkin acceptance tests, QA procedures, quality metrics, and [[mutation-testing]].

Two orderings are essential to the method:

- **Spec before code.** Asking the agent to write tests *afterward* fails, because a test generated from code can only confirm what the code already does. Intent must come from the human, in a form that measures the result. Emily Bache frames it as: all the tests together form the specification, whoever wrote each kind.
- **Small steps.** Each change is driven by a failing test. Adam Tornhill, after 25 years of TDD, dropped fine-grained [[red-green-refactor]] for agent work but kept this one rule; his tests, like Farley's, moved up to specifications of end-to-end behavior.

### Why the separation is necessary

The rationale is the verification bottleneck. Programming has always faced three hard problems — specify precisely what you want, verify that you got it, and make progress in small steps. AI changes the economics of *producing code* while making all three worse. Prompts are vaguer than programs and open to misinterpretation; models change more than they were asked to; and a thousand lines a minute tempt steps so large that important changes drown in noise. Steve Yegge reports producing 12,000 lines per day with agents — more than any human can meaningfully review. Kent Beck's formulation: 80% of a payroll system in one prompt is the same thing as 0%. The real question is not how fast code can be generated but how fast we can know it does the right things. Under What/How separation, the human's scarce attention is spent entirely on the "what," where it is decisive, and none on reviewing the "how," where it cannot scale.

## Variants

- **Classic ATDD (Farley).** The original practice, taught for roughly twenty years before the AI wave: executable acceptance tests as the specification, implementation subordinate to it.
- **Constraint-wrapping (Bob Martin's variant).** Rather than a single spec, the agent is surrounded by layers of verification — unit tests, Gherkin tests, QA procedures, quality metrics, mutation testing — and trusted to produce code inside them.
- **Failing-test-only TDD (Tornhill's variant).** The minimal remnant of red-green-refactor kept for agent work: every change driven by a failing test, with tests elevated to end-to-end behavioral specifications.
- **Spec-driven development tools (2025).** GitHub's Spec Kit (declaring intent the source of truth), Amazon's Kiro (structured acceptance criteria), and Tessl (maintain the spec, treat code as a regeneratable output); ThoughtWorks placed the idea on its Technology Radar. Farley accepts their diagnosis but argues these tools implement it in prose — markdown specifications that stop one step short. Evidence cited: Gojko Adzic found Spec Kit's markdown spec "lacked tons of detail," with the real spec ending up in unit and integration tests; Birgitta Böckeler, working with three such tools at ThoughtWorks, reported agents frequently failing to follow the instructions despite templates, prompts, workflows, and checklists; Colin Eberhardt named the gap "Cody's Law" — code is a formal language you can reason about, test, and prove, while markdown is not. A prose specification is a prompt with a longer word count.
- **Vendor guidance as an implicit variant.** Anthropic's guidance for Claude Code — do not ship what you cannot verify — and Grove's OpenAI advice to make the specification executable and test against it converge on the same boundary without naming it: the human's responsibility ends at verified intent, the agent's begins at implementation.

## Trade-offs

- **Specifying is the hard part, and it does not go away.** The first of the three hard problems — saying precisely what you want — is now the whole human job. The bottleneck moves from writing code to writing exact, behavior-level specifications, a scarce skill; a vague spec yields a confidently wrong system that passes its own weak tests.
- **Prose specs are a half-measure.** As Farley's critique of the spec-driven tools shows, markdown intent documents lack the formality to be checked. The real specification migrates into the tests anyway, so a prose-first workflow pays the documentation cost twice and still relies on executable verification to arbitrate.
- **The spec becomes the correctness ceiling.** If the specification is the definition of done, everything not captured in it — performance budgets, security properties, edge cases, maintainability — goes unregulated, since the human is no longer reading the code. Bob Martin's constraint-wrapping (unit tests, QA procedures, metrics, mutation testing) exists precisely to push that ceiling up.
- **Test quality must itself be verified.** Passing tests can pass vacuously against weak assertions. Mutation testing is the standard check that the specification actually discriminates between correct and broken implementations, adding a meta-level of verification effort.
- **Small steps must be enforced against temptation.** Generation speed invites huge prompts, and Kent Beck's arithmetic (80% in one prompt ≈ 0%) says large unverified steps have near-zero value. The discipline of one failing test per change is a deliberate throttle on throughput.
- **The what/how boundary is fuzzy.** Even behavior-level tests embed implementation commitments — interfaces, data shapes, environmental assumptions — so the agent's "freedom over how" is never total, and the human's specification choices silently constrain the solution space.
- **Ongoing cost shifts to spec maintenance.** If code becomes a regeneratable output (Tessl's stance), the durable engineering artifact is the specification, which must be kept precise and current as intent evolves — the permanent locus of human labor under this model.

## See also

- [[acceptance-test-driven-development]]
- [[ai-coding-industry-convergence-on-atdd]]
- [[executable-specification]]
- [[gherkin]]
- [[mutation-testing]]
- [[red-green-refactor]]
- [[unit-testing]]
- [[verification-instead-of-code-review]]