---
concept: prose-specs-lack-formality
entity_type: claim
aliases: ["specifications in prose lack formality"]
sources: ["The Industry Is Catching Up The Only Way to Generate AI Code That Works.md"]
confidence: medium
created_at: 2026-12-22T09:16:28Z
---

# Prose Specs Lack Formality

## Definition

"Prose specs lack formality" is the observation that software requirements written as natural-language prose—plain English paragraphs, tickets, README-style documents—are inherently underspecified for driving correct implementation, particularly by AI coding agents. Prose admits ambiguity, implicit context, unstated assumptions, and contradictions in a way that both human developers and (more acutely) language-model-based agents exploit or misinterpret. The claim, developed in "The Industry Is Catching Up: The Only Way to Generate AI Code That Works," is that to generate reliable code from AI, the specification must be made **formal**: expressed as verifiable, executable statements of behavior rather than descriptive text.

The core problem is not that prose is unreadable—humans cope with it through shared context—but that prose cannot be *checked*. A formal specification has a truth condition: either the behavior it describes is satisfied or it is not. Prose has no such binary.

## How it works

The failure mode arises from the nature of natural language and the nature of LLM agents:

1. **Ambiguity and underdetermination.** A sentence like "the form should validate the email" does not specify which validation rules, which error messages, when validation fires, or what happens on edge cases. When a human reads it, years of convention fill the gaps. When an LLM reads it, the model fills the gaps with whatever is statistically plausible—not necessarily what the author intended.

2. **No verifiability.** Prose cannot be executed against the implementation. There is no way to mechanically determine whether the delivered code "matches" a paragraph. This removes the feedback loop that makes iteration converge: the agent gets no signal about correctness, so it produces plausible-looking code and stops.

3. **Compounding drift.** In multi-step agentic work, each ambiguous instruction is resolved independently. Small misinterpretations compound across a session, producing code that superficially matches the prose but diverges from intent.

The remedy is to convert intent into a formal artifact—typically executable acceptance criteria. Instead of "validate the email," one writes a test: `expect(validate("a@b.c")).toBe(true); expect(validate("nope")).toBe(false)`. The agent-constraint-environment then closes the loop: the agent writes code, the tests mechanically evaluate it, and failures drive the next iteration. Formality is what makes the loop *converge* rather than merely terminate.

Note that formality is graded, not binary. [[gherkin]] scenarios are semi-formal (structured natural language with fixed semantics for Given/When/Then). Full unit tests are fully formal. Static types, invariants, and property-based test generators occupy intermediate positions. The practical rule of thumb—echoed in [[codys-law]] ("the tests are the spec")—is that whatever must be true about the software should be stated in a form a machine can evaluate.

## Variants

- **Executable specification**: the general pattern of requirements expressed as runnable code, so the spec and the verification are the same artifact.
- **Acceptance-test-driven-development (ATDD)**: writing acceptance tests before implementation; pre-dates AI but maps directly onto agent workflows. See [[independent-discovery-of-atdd]] and [[ai-coding-industry-convergence-on-atdd]] for how the industry has re-derived this practice specifically as the answer to AI code generation.
- **[[gherkin]] / BDD scenarios**: structured natural language (Given–When–Then) that increases formality while remaining readable to non-programmers; often compiled into executable steps.
- **Property-based specification**: invariants and generators (e.g., QuickCheck-style) specify *classes* of behavior rather than examples; pairs well with [[mutation-testing]], which verifies the tests themselves are sensitive to defects.
- **Typed contracts and design-by-contract**: pre/post-conditions and type systems as lighter-weight formalism.

## Trade-offs

- **Front-loaded effort.** Writing formal specs is slower than writing prose, and feels wasteful when the author could "just code it." The payoff appears only when someone (human or agent) implements from the spec.
- **Formal specs can still be wrong.** Formality guarantees the code matches the spec, not that the spec matches intent. A mistaken acceptance test produces confidently incorrect software.
- **Coverage gaps.** Any formal spec enumerates cases; unanticipated behaviors fall outside it. Prose's vagueness sometimes captures holistic intent ("it should feel fast") that tests cannot express.
- **Rigidity.** Executable specs encourage building exactly what's tested. Overly literal specs can suppress sensible design judgment the way overly literal prose does not.
- **Maintenance cost.** Specs must evolve with requirements; stale executable specs actively mislead agents, arguably worse than vague prose.

Despite these costs, the position argued in the source is that for AI-driven development the trade-off is not optional: without formal, machine-checkable specification, generated code quality is bounded by the model's guesswork, and no amount of prompting compensates.

## See also

- [[acceptance-test-driven-development]]
- [[agent-constraint-environment]]
- [[ai-coding-industry-convergence-on-atdd]]
- [[codys-law]]
- [[executable-specification]]
- [[gherkin]]
- [[independent-discovery-of-atdd]]
- [[mutation-testing]]