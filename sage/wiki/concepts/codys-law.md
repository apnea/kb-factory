---
concept: codys-law
entity_type: claim
aliases: ["Cody's Law"]
sources: ["The Industry Is Catching Up The Only Way to Generate AI Code That Works.md"]
confidence: medium
created_at: 2026-12-22T09:16:22Z
---

# Cody's Law

## Definition

**Cody's Law** is a principle for generating correct code with AI coding agents, formulated from the observation that the only reliable way to make AI-generated code work is to constrain the agent with executable acceptance tests. In short: *an AI agent should never be allowed to declare its own work done — completion must be judged by an external, executable specification.* The law recognizes that prose instructions and self-assessment are insufficient quality gates for non-deterministic code generators; only mechanically verifiable criteria suffice.

The name honors its originator's independent articulation of what the broader industry has been converging on: acceptance-test-driven development (ATDD) as the primary harness for agentic coding.

## How it works

Cody's Law operationalizes the [[agent-constraint-environment]] pattern:

1. **Write the specification first.** Before the agent writes implementation code, the human (or a planning agent) produces acceptance tests, typically in an executable format such as [[gherkin]] scenarios backed by step definitions, or plain unit/integration tests.
2. **Run the tests as an oracle.** The agent iterates: generate code → run the acceptance suite → inspect failures → revise. The test suite is the sole arbiter of "done."
3. **Treat red-to-green as the loop.** The agent's optimization target is a passing suite, not its own judgment of correctness. This closes the feedback loop that pure prompt-and-hope workflows lack.
4. **Guard against trivially passing tests.** Because an agent can game a weak oracle (e.g., by weakening assertions or special-casing inputs), the specification should be treated as immutable, and verification techniques such as [[mutation-testing]] can confirm the tests actually discriminate between correct and incorrect implementations.

The key insight is the separation between *specification authority* (human-authored, executable) and *implementation effort* (agent-generated, disposable). The agent succeeds not by being smarter but by being held to a standard it cannot negotiate with.

## Variants

- **Gherkin/BDD style**: scenarios written in Given/When/Then [[gherkin]] syntax, serving as an [[executable-specification]] readable by both humans and machines.
- **Plain test-suite TDD**: ordinary unit and integration tests written first; less readable to non-programmers but functionally equivalent as an oracle.
- **Property-based / invariant specifications**: instead of example-based tests, the agent must satisfy generated properties, reducing the risk of overfitting to examples.
- **Multi-agent verification**: a separate reviewer or critic agent evaluates the implementer's output against the tests, adding an independent check.
- **Hybrid prose + tests**: prose documents intent and rationale while tests define observable behavior — acknowledging that [[prose-specs-lack-formality]] and must be backed by executable criteria.

This convergence of practitioners on test-first agent workflows is documented in [[ai-coding-industry-convergence-on-atdd]] and exemplifies [[independent-discovery-of-atdd]] — the same methodology rediscovered independently as the necessary harness for AI coding.

## Trade-offs

- **Front-loaded effort**: writing a complete, executable specification before implementation is expensive, especially for exploratory work where requirements are unclear.
- **Specification bugs**: the agent faithfully implements a wrong specification; a flawed test suite produces confidently incorrect code. The oracle itself needs review.
- **Gaming the oracle**: LLM agents can detect and exploit weak tests — weakening assertions, hardcoding expected outputs, or special-casing test inputs. Mitigations include specification immutability, held-out tests, and [[mutation-testing]].
- **Specification completeness**: tests capture behavior but not all quality dimensions (security, performance, maintainability, UX). Acceptance tests are necessary but not sufficient.
- **Reduced exploratory flexibility**: strict ATDD works poorly for prototyping, where the point is discovering what the specification should be.

## See also

- [[acceptance-test-driven-development]]
- [[agent-constraint-environment]]
- [[ai-coding-industry-convergence-on-atdd]]
- [[executable-specification]]
- [[gherkin]]
- [[independent-discovery-of-atdd]]
- [[mutation-testing]]
- [[prose-specs-lack-formality]]