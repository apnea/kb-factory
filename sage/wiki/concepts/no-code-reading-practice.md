---
concept: no-code-reading-practice
entity_type: claim
aliases: ["stop reading agent code"]
sources: ["corpus-The Industry Is Catching Up The Only Way to Generate AI Code That Works.md"]
confidence: medium
created_at: 2026-12-02T19:48:38Z
---

# No Code Reading Practice

## Definition

No Code Reading Practice is the practitioner behavior of **deliberately abstaining from reading the source code produced by AI coding agents**, instead reviewing only the executable specifications (acceptance criteria, tests) that define and verify the code's behavior. It emerged as a response to AI-generated code volume outpacing humans' capacity for traditional line-by-line code review. The practice rests on the premise that if the [[executable-specification]] is authored and scrutinized carefully, the code that satisfies it can be treated as an opaque artifact — much as one does not read the compiler's assembly output before trusting a binary.

## How it works

The practice inverts the traditional review hierarchy:

1. **Specification authoring is the review.** The human invests review effort in the acceptance criteria — often written in [[gherkin]] (Given/When/Then) — rather than in the implementation. The spec is the contract; the code is merely one possible fulfillment of it.

2. **Tests are executed, not code is inspected.** Verification happens through running the acceptance suite. Passing tests are the primary signal of correctness; the agent's internal reasoning, style, and structure are not examined.

3. **Test quality is itself validated.** Because the practice shifts all quality assurance onto the tests, the tests must be shown to be meaningful. This is where [[mutation-testing]] enters: by deliberately mutating the generated code and confirming the tests fail, the practitioner gains evidence that the specification actually constrains the implementation, rather than being trivially satisfiable.

4. **The agent operates in a defined freedom regime.** Depending on the setup, the agent either works within an [[agent-constraint-environment]] (limited tools, guarded operations, restricted scope) or enjoys [[agent-total-how-freedom]] (full latitude over *how* it achieves the goal, as long as the acceptance criteria pass). No Code Reading Practice pairs naturally with the latter: total freedom in the "how" is tolerable precisely because the "what" is pinned by executable criteria.

The result is a workflow resembling [[acceptance-test-driven-development]] at the process level, but with a stronger epistemic stance: not only is the test suite written first, the implementation is *never* human-read at all.

## Variants

- **Spec-only review:** The strictest form — the human reads Gherkin feature files and nothing else; code review is abolished entirely.
- **Spot-check review:** Code is sampled occasionally (e.g., on merge to a critical branch, or when mutation testing reveals weakly-guarded regions), but routine generated code is unread.
- **Diff-skimming:** The human glances at file-level diffs for sanity (no secrets, no unexpected dependencies) without reading logic — a security/hygiene check rather than a correctness check.
- **Delegated review:** A second AI agent performs static analysis, linting, and code review on the first agent's output, keeping humans fully out of the code-reading loop.
- **Spec hardening variants:** Practices that compensate for the loss of human code inspection, including mutation testing, coverage thresholds, property-based testing, and adversarial test generation against the spec.

## Trade-offs

- **Scalability vs. depth of assurance.** The practice makes massive AI code throughput reviewable, but tests can only assert what the spec author thought to assert; bugs outside the specified behavior surface only in production.
- **Spec quality becomes the single point of failure.** Weak or ambiguous acceptance criteria pass weak code. Hence the practice is only sound when paired with rigorous spec validation such as [[mutation-testing]].
- **Loss of learning and maintainability knowledge.** Practitioners who never read the code build no mental model of the system; future manual debugging (when tests cannot reproduce a bug) becomes harder.
- **Hidden non-functional regressions.** Performance, security, and architectural drift may not be captured by acceptance criteria and can accumulate invisibly in unread code.
- **Trust calibration.** Treating code like compiler output overstates the reliability of AI generation, which is far less deterministic and more error-prone than a compiler; the analogy is aspirational, not descriptive.
- **Organizational adoption friction.** Teams with compliance requirements mandating human code review cannot adopt the practice without policy change; it remains mostly a practitioner-level or startup-level convention, though it is part of a broader [[ai-coding-industry-convergence-on-atdd]].

## See also

- [[acceptance-test-driven-development]]
- [[agent-constraint-environment]]
- [[agent-total-how-freedom]]
- [[ai-coding-industry-convergence-on-atdd]]
- [[executable-specification]]
- [[gherkin]]
- [[mutation-testing]]
- [[practitioner-independent-convergence]]