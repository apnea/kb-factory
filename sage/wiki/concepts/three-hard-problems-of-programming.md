---
concept: three-hard-problems-of-programming
entity_type: claim
aliases: ["specifying precisely, verifying results, small steps"]
sources: ["../corpus/The Industry Is Catching Up The Only Way to Generate AI Code That Works.md"]
confidence: high
created_at: 2026-12-22T09:06:58Z
---

# The Three Hard Problems of Programming

## Definition

The **three hard problems of programming** are, according to Dave Farley, the three enduring difficulties that face every act of software development regardless of tooling:

1. **Specifying precisely what you want** — expressing intent accurately and unambiguously.
2. **Verifying that you got it** — knowing that the produced software actually does what was intended.
3. **Making progress in small steps** — advancing incrementally so that errors are caught early and remain traceable to their causes.

These problems predate AI. What has changed is the economics: AI agents dramatically cheapen *code production*, which was never the actual bottleneck — while simultaneously making each of the three hard problems *worse*.

## How it works

The concept functions as a diagnostic lens. Generating code was historically expensive, so effort concentrated there. But code generation was never the hard part; specification, verification, and incremental progress were. When AI makes generation nearly free, the bottleneck migrates fully to the three hard problems.

AI worsens each one:

- **Specification**: prompts are vaguer than programs and open to misinterpretation. A prompt is an even less precise specification than hand-written code.
- **Verification**: models change more code than they were asked to, and volumes like 12,000 lines per day (Steve Yegge's reported output) exceed any human's meaningful review capacity. Dan Luu observes that *"Anything that's not well tested gets stochastically degraded"* when agents run at scale. The relevant question becomes not how fast code can be generated but how fast we can *know* it does the right things.
- **Small steps**: a thousand lines a minute tempts developers into changes so large that important differences drown in noise. Kent Beck's dictum applies: 80% of a payroll system in one prompt is the same thing as 0%.

The proposed remedy is [[acceptance-test-driven-development]]: humans supply intent as [[executable-specification]] — behavior-level, machine-checkable specifications — and the agent gets total freedom over *how* but none over *what*. Asking the agent to write tests *afterward* fails, because a test generated from code can only confirm what the code already does; intent must originate with humans, in a form that measures the result.

## Variants

- **Acceptance test-driven development (Farley)**: behavior-level executable specifications drive all agent work; the specification is the program.
- **Constraint-surrounded agents (Bob Martin)**: agents write code unchecked by human reading, but are fenced in by unit tests, [[gherkin]] tests, QA procedures, quality metrics, and mutation testing.
- **Failing-test-first for agents (Adam Tornhill)**: fine-grained red-green-refactor is dropped, but every change must be driven through a failing test; tests rise to end-to-end behavioral specifications.
- **Spec-driven development tools (2025)**: GitHub's Spec Kit, Amazon's Kiro, and Tessl declare intent the source of truth — but typically implement specs as prose (markdown), which critics argue stops one step short (see Trade-offs).
- **Executable specification advocacy (Sean Grove, OpenAI)**: *"Make the specification executable. Feed the spec to the model and test against the spec."*

## Trade-offs

- **Prose specifications don't verify anything**: Gojko Adzic found Spec Kit's markdown spec lacked critical detail, with the real spec ending up buried in unit and integration tests. Birgitta Böckeler reported agents frequently ignoring instructions despite templates and checklists. Colin Eberhardt's **Cody's Law** names the gap: code is a formal language you can reason about, test, and prove; markdown is not. A prose spec is just a prompt with a longer word count — nothing fails when the agent violates it, so you are back to reading code and hoping.
- **Human intent remains irreplaceable**: intent cannot be outsourced to the model; this is the core of [[human-expertise-necessary-for-ai-automation]].
- **Verification speed, not generation speed, becomes the constraint**: large unreviewed code volume is risk, not productivity.
- **Discipline required**: incremental delivery and test-first workflows demand habits that free-wheeling agent use actively undermines.

## See also

- [[acceptance-test-driven-development]]
- [[ai-coding-industry-convergence-on-atdd]]
- [[ai-worsens-hard-problems]]
- [[claude-code]]
- [[executable-specification]]
- [[gherkin]]
- [[human-expertise-necessary-for-ai-automation]]
- [[kent-beck-tdd-superpower-with-agents]]