---
concept: kaizen-of-the-factory
entity_type: claim
aliases: ["continuous improvement of the ai factory"]
sources: ["../corpus/He Built An AI Software Factory From Scratch, Here's What He Learned.md"]
confidence: medium
created_at: 2026-12-22T09:15:59Z
---

# Kaizen Of The Factory

## Definition

*Kaizen of the factory* is the practice of continuously improving the automation system itself — the harness, skills, sensors, and hooks of an [[ai-software-factory]] — rather than only improving the product it produces. The term adapts the Japanese manufacturing concept of *kaizen* (continuous improvement) to AI-driven software production. In the account of Matt Wynne, who built [[dark-factory]]-style software factories, kaizen is the human workstream: engineers make deliberate changes to the factory machinery so that the agents working inside it commit better work over time. It is the counterpart to the autonomous work the agents do, and embodies the principle that [[human-expertise-necessary-for-ai-automation]]: unattended AI coding only works inside a system humans continuously improve.

## How it works

In Wynne's worked example (an RPG combat challenge), the factory consisted of a few skill files and a shell script running a Ralph loop — an agent loop that repeatedly produces and commits work. The resulting commit history revealed two distinct commit types:

- **Ralph commits**: finished work (code plus tests), produced and committed by the agent autonomously inside the loop.
- **Kaizen commits**: human changes to the factory itself — improvements to skills, harness configuration, acceptance tests, and feedback mechanisms.

The dynamics over time are characteristic: early development contains many Kaizen commits as the human shapes the machinery; later, the balance shifts toward Ralph commits as the factory stabilizes and produces reliably. The human maintains two backlogs:

1. A **product backlog** of valuable work for the software being built.
2. A **Kaizen backlog** of ways the factory should work better, often derived from mistakes the factory made.

The engineer oscillates between the two: generate value with the factory, then improve the factory based on what went wrong. Crucially, building the factory is never finished — the kaizen loop has no end state. Reading generated code initially serves as the human feedback channel for judging factory effectiveness (distinct from vibe coding); over time, the goal is to replace code reading with stronger automated sensors and acceptance tests so the human can steer from further away.

Designing and improving the factory resembles [[test-driven-development]]: declare the desired result before building, and specify *in the machinery* what "good" looks like — typically via acceptance tests written in Gherkin, treated as a boundary object between business intent and technical execution.

## Variants

- **Full hand-off immersion**: Wynne's week of training with Justin McCarthy (former CTO at StrongDM) — no hand-writing or reading code, steering only from a step removed. An advanced stage of kaizen maturity where the human works almost exclusively on the factory.
- **Partial immersion**: earlier stages where the human reads substantial code as the primary feedback loop and performs frequent kaizen.
- **Factory-per-problem**: because factories are sized to their problem (a factory built for user-story-sized work did not fit a game-sized problem), kaizen includes deciding when to build a new [[factory-fitted-to-the-problem]] rather than tune an existing one.
- **Contrast — vibe coding**: ad-hoc AI coding without a maintained factory or feedback discipline; kaizen of the factory is precisely what distinguishes the two approaches.

## Trade-offs

- **Upfront cost, delayed value**: early phases are dominated by kaizen work with low code output; code production starts early but only in small volumes.
- **Never done**: the factory requires ongoing human investment indefinitely; the "lights-off" ideal of a [[dark-factory]] remains out of reach in the full sense.
- **Trust constraints**: kaizen is the corrective mechanism for [[llm-unreliability]] and [[llm-sycophancy]] — LLMs tell you what you want to hear and lie. Without a robust [[llm-feedback-loop]], output diverges; with one, it converges on something close to what was wanted, but the loop itself needs maintenance.
- **Human attention is the bottleneck**: even mature factories need a human steering behavior and architecture, so scaling requires more engineers improving factories, not fewer engineers overall.
- **Mis-sizing risk**: over-investing in kaizen for a factory whose size does not match the problem wastes effort; sometimes a new factory is the right move.

## See also

- [[ai-software-factory]]
- [[dark-factory]]
- [[factory-fitted-to-the-problem]]
- [[human-expertise-necessary-for-ai-automation]]
- [[llm-automation-exceeds-deterministic-automation]]
- [[llm-feedback-loop]]
- [[llm-sycophancy]]
- [[llm-unreliability]]