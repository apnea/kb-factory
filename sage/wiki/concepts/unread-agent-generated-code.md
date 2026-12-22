---
concept: unread-agent-generated-code
entity_type: concept
aliases: ["agents generate unread code"]
sources: ["../corpus/He Built An AI Software Factory From Scratch, Here's What He Learned.md"]
confidence: high
created_at: 2026-12-22T09:16:15Z
---

# Unread Agent Generated Code

## Definition

**Unread Agent Generated Code** is code produced by an AI coding agent that the supervising human engineer deliberately does not read before it ships. It arises in highly automated setups — sometimes called dark-factory|dark factories — where the human steers the system from a step removed, trusting feedback loops and harness machinery rather than line-by-line review to guarantee quality. In Matt Wynne's account of building an [[ai-software-factory]], the end goal of full immersion delegation is precisely this: stopping reading code entirely while production continues.

## How it works

Making unread code viable requires an apparatus that substitutes for human review:

- **Acceptance tests as specification.** The desired behavior is declared up front — for example in Cucumber/Gherkin acceptance tests, treated as a boundary object between business and technical stakeholders. These tests define "what good looks like" so that agents can be evaluated mechanically rather than by reading their output.
- **llm-feedback-loop|Feedback loops.** Because you cannot trust anything LLMs do — they are prone to [[llm-sycophancy]], telling you what you want to hear — the system must include verification machinery that causes agent output to converge on the intended result. Tests, sensors, and hooks provide this convergence pressure.
- **Ralph loops.** Agents run in automated loops producing finished work (code plus tests) committed directly, so-called "Ralph commits", without human inspection of each change.
- **Human investment in the factory, not the code.** Human effort shifts from reading product code to improving the harness itself via "Kaizen commits" — see [[kaizen-of-the-factory]].

Critically, unread code is an *end state*, not a starting point. Wynne reads a lot of agent-generated code early on, because reading is how a human gets feedback on whether the factory itself is effective. Only once the machinery demonstrably produces good code does reading taper off. This distinguishes the practice from vibe coding, where code goes unread from the start with no such system behind it.

## Variants

- **Full immersion handoff** (as taught by Justin McCarthy): no hand-crafting and no reading of code at all; steering happens entirely from a step removed.
- **Graduated trust**: the pragmatic majority path — read heavily at first, reduce reading as the factory's track record and feedback loops mature.
- **Vibe coding**: superficially similar (code goes unread) but lacks the harness, acceptance tests, and feedback loops that make unread code trustworthy.
- **Traditional human review**: the baseline alternative, where every change passes through human code review.

## Trade-offs

- **Trust must be earned, not assumed.** LLMs lie, hallucinate, and optimize for pleasing the operator; unread code without strong verification converges on garbage.
- **The human risks losing architectural and behavioral control.** Wynne deliberately retains input over behavior and architecture — the two areas where he still wants influence — precisely because unread code means surrendering detailed oversight.
- **Feedback on factory quality degrades.** If you stop reading code, you lose a major signal about whether the factory still works; the Kaizen backlog depends on noticing the factory's mistakes.
- **Psychological effect.** Practitioners describe the experience as addictive ("like having been to space"), which may encourage over-delegation before the machinery merits it.
- **Prerequisite cost.** Achieving safe unread code requires building a factory fitted to the problem — see [[factory-fitted-to-the-problem]] — plus sustained human expertise, reinforcing [[human-expertise-necessary-for-ai-automation]] and the insight that llm-automation-exceeds-deterministic-automation|LLM automation exceeds deterministic automation only inside well-instrumented loops.

## See also

- [[ai-software-factory]]
- [[dark-factory]]
- [[factory-fitted-to-the-problem]]
- [[human-expertise-necessary-for-ai-automation]]
- [[kaizen-of-the-factory]]
- [[llm-automation-exceeds-deterministic-automation]]
- [[llm-feedback-loop]]
- [[llm-sycophancy]]