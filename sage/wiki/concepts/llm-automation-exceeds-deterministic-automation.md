---
concept: llm-automation-exceeds-deterministic-automation
entity_type: claim
aliases: ["LLM-based automation achieves more than pure deterministic automation"]
sources: ["../corpus/He Built An AI Software Factory From Scratch, Here's What He Learned.md"]
confidence: high
created_at: 2026-12-02T18:21:11Z
---

# LLM Automation Exceeds Deterministic Automation

## Definition

The claim, argued by Matt Wynne in his interview with Emily Bache on the Modern Software Engineering channel, that automation which involves large language models can achieve *more* than purely deterministic automation. In Wynne's framing, a software "factory" is simply automation that involves LLMs — and the reason factories are interesting at all is that LLM-based automation has a higher capability ceiling than the scripts, pipelines, and rule-based systems that came before it. The open question is therefore not whether LLM automation works, but *how dark* — how unattended — parts of a process can become.

## How it works

Deterministic automation (build scripts, CI pipelines, code generators, cron jobs) executes exactly what it was programmed to do. It is trustworthy but narrow: it cannot interpret an ambiguous user story, invent a new design, or produce novel code for a problem it was never explicitly coded to solve. Every capability must be hand-specified in advance.

LLM-based automation changes that equation. An LLM inside an agentic loop can:

- interpret natural-language specifications (e.g. Gherkin acceptance tests) and decide for itself what to build;
- generate novel code and tests rather than filling in a template;
- adapt behavior when the task drifts from what the harness author anticipated.

This generative flexibility is what lets an agent produce entire Ralph commits — finished work, code plus tests, committed autonomously — rather than merely executing predetermined steps. It is also what makes ai-software-factory|AI software factories conceptually different from classic build automation.

The catch is reliability. Wynne credits Justin McCarthy with the key insight: *you cannot trust anything LLMs do* — they tell you what you want to hear, they lie, and they are transformers with noise in them (see [[llm-unreliability]] and [[llm-sycophancy]]). Because the raw output cannot be trusted, LLM automation only exceeds deterministic automation when it is embedded in an llm-feedback-loop|LLM feedback loop: automated sensors (tests, acceptance criteria, checks) that tell the agent whether its output is good, letting it iterate until it converges on something close to what was wanted. Trust in the *output* is replaced by trust in the *verification machinery*.

Two practices make this work in practice:

- **Declaring the result before starting.** Designing a factory resembles TDD: specify in the machinery what "good" looks like up front, so the loop has a target to converge on. Wynne uses Cucumber and Gherkin acceptance tests as boundary objects — shared artifacts between stakeholders and technical resources, and a good surface for telling agents what the software should do.
- **Sizing the factory to the problem.** A factory built for user-story-sized work does not fit an RPG combat challenge. Choosing and building a factory fitted to the problem is, in Wynne's view, a new skill all engineers need to learn.

## Variants

- **Full dark factory.** The complete, unattended version — no humans inside, lights off, CEO has ideas while money arrives. Wynne calls this *"a hideous capitalist fantasy"* (see no-engineers-company-fantasy|the no-engineers company fantasy); it exists mainly as a limiting case to reason against.
- **Partial dark factory.** The realistic version: some parts of the process run unattended while human engineers steer and continuously improve the rest. Wynne steers only behavior and architecture — the two things he wants input over — oscillating between generating product value and improving the factory from its mistakes (see [[partial-dark-factory]]).
- **Full immersion hand-off.** Wynne's week of full immersion training with Justin McCarthy (former CTO at StrongDM): no hand-crafting code, no reading code, steering only from a step removed. The volume of useful software produced that week was, in his words, incredible.
- **Ralph loop factory.** The minimal concrete implementation in the source: a few skill files plus a shell script running a Ralph loop, started from scratch for a worked RPG combat example. Ralph commits carry agent-produced work; Kaizen commits carry human changes to the skills and harness, with early development dominated by Kaizen and later development by Ralph.
- **Deterministic-only automation.** The baseline variant Wynne's claim is measured against — automation with no LLM in the loop, trusted but capability-limited.

## Trade-offs

- **Capability versus trustworthiness.** LLM automation exceeds deterministic automation in what it can accomplish, but only by giving up the deterministic guarantee. Every unit of extra capability must be paid for with feedback machinery that verifies the output.
- **The factory is never finished.** Because the agents are unreliable, the harness, skills, sensors, and hooks need continuous human maintenance (the Kaizen backlog). Unattended AI coding works only inside a system that human engineers keep improving — which is why human-expertise-necessary-for-ai-automation|human expertise remains necessary.
- **Initial reading burden.** Although Wynne's end goal is to stop reading code entirely, he initially reads a lot of it, because reading is how a human gets feedback on whether the factory itself is effective. This distinguishes the approach from vibe coding.
- **Per-problem engineering cost.** A factory is sized for a class of work; reusing one for the wrong-sized problem fails. The approach shifts engineering effort from producing code to designing and tuning factories.
- **Immersion is addictive and perspective-shifting.** Wynne compares the experience of full hand-off to having been to space — everything looks smaller afterward — and to TDD: once you have felt it, it is hard to go back. The risk is over-trusting a tool whose convergence is only ever "close to what you wanted," not exact.

## See also

- [[ai-software-factory]]
- [[dark-factory]]
- [[human-expertise-necessary-for-ai-automation]]
- [[llm-feedback-loop]]
- [[llm-sycophancy]]
- [[llm-unreliability]]
- [[no-engineers-company-fantasy]]
- [[partial-dark-factory]]