---
concept: adam-tornhill-dropped-fine-grained-red-green
entity_type: claim
aliases: ["Tornhill relaxed red-green-refactor"]
sources: ["corpus-The Industry Is Catching Up The Only Way to Generate AI Code That Works.md"]
confidence: medium
created_at: 2026-12-22T08:58:57Z
---

# Adam Tornhill Dropped Fine Grained Red Green

## Definition

"Adam Tornhill Dropped Fine Grained Red Green" refers to a position attributed to Adam Tornhill (creator of CodeScene and author of *Your Code as a Crime Scene*) in discussions about AI-assisted coding practices: abandoning *fine-grained* red-green cycles (the tight, per-assertion inner loop of classic TDD) when working with AI coding agents, in favor of coarser-grained verification at the level of acceptance tests and executable specifications. The insight is that when an AI generates large chunks of code at once, running the full inner red-green loop per micro-assertion becomes impractical; instead, the human specifies behavior at a higher level and lets the agent iterate until the coarse tests pass.

## How it works

In classical TDD, a developer cycles through red-green-refactor many times per hour, adding one small failing test, writing the minimal code to pass it, and refactoring. With AI agents, this loop changes shape:

1. **The human writes coarse-grained, executable specifications** — typically acceptance tests (often in [[gherkin]] or similar Given/When/Then form) describing externally observable behavior.
2. **The agent is turned loose** within an [[agent-constraint-environment]] — a constrained sandbox of tests, linters, and build gates — and iterates autonomously until the specification passes.
3. **The human verifies behavior, not implementation**, reviewing whether the acceptance criteria are genuinely satisfied rather than micro-reviewing each line.

The "dropping" is not of testing itself but of *granularity*: the red-green loop is preserved at the acceptance level while the fine-grained inner loop is delegated to the agent. This is the practical core of [[acceptance-test-driven-development]] applied to AI coding, and a key pattern behind [[ai-coding-industry-convergence-on-atdd]]. Bob Martin's related position ([[bob-martin-agent-constraints]]) emphasizes that the tests themselves must remain trustworthy — the agent must not be free to weaken them.

## Variants

- **Full ATDD with Gherkin specs**: behavior files are the sole specification; the agent never touches them. Closest to [[executable-specification]].
- **Hybrid granularity**: coarse acceptance tests as the outer loop, with the agent encouraged (but not required) to do fine-grained refactoring internally.
- **Property- and mutation-verified variants**: complementing acceptance tests with [[mutation-testing]] to check whether the tests actually constrain the agent's implementation quality.
- **Pure agent freedom**: the opposite pole, where the agent defines its own tests — generally considered unsafe, as discussed under [[agent-total-how-freedom]].

## Trade-offs

- **Lost design feedback**: fine-grained red-green drives incremental design; dropping it means architecture quality depends more on refactoring discipline or the agent's own judgment.
- **Diagnosis latency**: when a coarse acceptance test fails, the failing region is large; debugging can be slower than with fine-grained tests.
- **Test integrity risk**: coarse tests are attractive targets for an agent to "make pass" by weakening assertions, so test files must be locked down.
- **Coverage gaps**: acceptance tests may miss edge cases that fine-grained unit tests would have caught; mutation testing or supplementary unit-test generation can mitigate this.
- **Human role shift**: the human becomes a specifier and auditor rather than an implementer, which requires strong specification skills (see [[agent-total-how-freedom]] for how much discretion to grant).

## See also

[[acceptance-test-driven-development]] · [[agent-constraint-environment]] · [[agent-total-how-freedom]] · [[ai-coding-industry-convergence-on-atdd]] · [[bob-martin-agent-constraints]] · [[executable-specification]] · [[gherkin]] · [[mutation-testing]]