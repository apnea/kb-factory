---
concept: small-volume-early-production
entity_type: technique
aliases: ["incremental factory ramp-up"]
sources: ["../corpus/He Built An AI Software Factory From Scratch, Here's What He Learned.md"]
confidence: high
created_at: 2026-12-22T09:16:20Z
---

# Small Volume Early Production

## Definition

**Small Volume Early Production** is a principle in AI-driven software development, articulated by Matt Wynne, which holds that an [[ai-software-factory]] should begin producing finished software very early in the process, and in small volumes, rather than after the factory has been fully built or perfected. The factory and the product co-evolve: code generation starts while the automation machinery is still immature, and the factory itself is improved iteratively based on the mistakes it makes during real production.

## How it works

In Wynne's model, a factory is a system of LLM-driven automation (skills, harnesses, loops such as a Ralph loop) that converts requirements into committed, tested code. Rather than treating factory construction as a separate phase that must complete before value delivery, the engineer starts production immediately at low volume:

- The agent produces small, complete increments of work — code plus tests — committed autonomously.
- The human observes the output, reading code extensively at first, to get feedback on whether the factory is effective. This reading is deliberate and distinct from vibe coding: it is how the human calibrates trust in an LLM system, since LLMs suffer from [[llm-sycophancy]] and cannot be trusted outright; only a closed [[llm-feedback-loop]] converges on what was actually wanted.
- Based on observed failures, the human makes **Kaizen commits** — improvements to the factory itself (skills, harness, guides, sensors) — which gradually shift the commit history from mostly human "Kaizen" work to mostly agent "Ralph" work.
- The human maintains two backlogs: one of valuable product work, and one Kaizen backlog of ways the factory should work better, oscillating between them.

This mirrors TDD: declare the result you want before starting, and encode in the machinery what "good" looks like via acceptance tests (e.g., Gherkin/Cucumber as a boundary object between business and technical concerns).

## Variants

- **Dark factory, full form**: the "hideous capitalist fantasy" of fully unattended production (see [[dark-factory]]). Small Volume Early Production is the pragmatic path toward it, not the end state.
- **Full immersion handoff**: Wynne's week-long training with Justin McCarthy, steering only from a step removed with no code reading — a later-stage variant enabled once the factory is mature.
- **Problem-fitted factories**: building a fresh, smaller factory per problem when the existing one is the wrong size (see [[factory-fitted-to-the-problem]]), which also implies starting small rather than generalizing.

## Trade-offs

- **Early volume is low quality volume**: production starts before the factory is reliable, so the human must read a lot of code initially — the opposite of the hands-off ideal.
- **The factory is never finished**: continuous kaizen effort is required indefinitely; the payoff only materializes over time (see [[kaizen-of-the-factory]]).
- **Requires human expertise**: the approach depends entirely on skilled engineers improving the machinery — it does not eliminate them (see [[human-expertise-necessary-for-ai-automation]]).
- **Sizing matters**: a factory sized for one granularity of work item may not fit another problem; scaling up prematurely wastes effort.
- LLM-based automation exceeds what deterministic automation can achieve ([[llm-automation-exceeds-deterministic-automation]]), but its noise means quality assurance must be built into the factory rather than assumed.

## See also

- [[ai-software-factory]]
- [[dark-factory]]
- [[factory-fitted-to-the-problem]]
- [[human-expertise-necessary-for-ai-automation]]
- [[kaizen-of-the-factory]]
- [[llm-automation-exceeds-deterministic-automation]]
- [[llm-feedback-loop]]
- [[llm-sycophancy]]