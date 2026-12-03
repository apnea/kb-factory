---
concept: partial-dark-factory
entity_type: claim
aliases: ["darkening process steps", "how dark individual parts of a process can become"]
sources: ["../corpus/He Built An AI Software Factory From Scratch, Here's What He Learned.md"]
confidence: medium
created_at: 2026-12-02T18:21:37Z
---

# Partial Dark Factory

## Definition

A **partial dark factory** is a software development system in which some parts of the delivery process are "dark" — they run unattended, executed end-to-end by LLM-driven agents — while other parts remain deliberately human-operated. The term adapts the manufacturing notion of a [[dark-factory]]: a factory so automated that no humans work inside and the lights can be turned off. In its full software version, a company fires everyone and the CEO merely has ideas while money falls into the bank account — a scenario Matt Wynne (known for his work on Cucumber) describes as *"a hideous capitalist fantasy"* (see [[no-engineers-company-fantasy]]).

The productive question is therefore not whether a software factory can be entirely dark, but **how dark individual parts of a process can become**. A factory here is simply automation that involves LLMs, and because [[llm-automation-exceeds-deterministic-automation]], the darkness spectrum is wider than classical automation allowed. Crucially, the lit portions of a partial dark factory are not leftover inefficiency to be eliminated: the conclusion reached by both Wynne and interviewer Emily Bache is that unattended AI coding works only inside a system that human engineers continuously improve — the central claim of [[human-expertise-necessary-for-ai-automation]].

## How it works

A partial dark factory, as demonstrated by Wynne (in an interview with Emily Bache on the Modern Software Engineering channel), is built from a small set of components and disciplined operating habits:

**Factory construction.** The factory consists of a harness — coding harnesses, guides, sensors, skills, and hooks, all of which change rapidly — plus a shell script that runs a Ralph loop, an agent loop that autonomously produces, tests, and commits work. In his worked example, an RPG combat challenge, he started from only a few skill files and the loop script.

**Two commit streams.** The commit history separates:
- **Ralph commits** — finished work, code plus tests, produced and committed by an agent running in the Ralph loop.
- **Kaizen commits** — human changes to the factory itself: the skills and the harness.

Early development holds more Kaizen commits; later development holds more Ralph commits. Code production starts very early, in small volumes, and never fully displaces Kaizen.

**Two backlogs.** The engineer keeps a backlog of valuable product work and a separate Kaizen backlog of ways the factory should work better, oscillating between generating value and improving the factory from its mistakes. Building the factory is never finished.

**Trust through feedback loops.** Because of [[llm-unreliability]] and [[llm-sycophancy]] — LLMs "tell you what you want to hear, they lie, they are transformers with noise in them," an idea Wynne credits to Justin McCarthy — nothing an LLM produces can be trusted directly. Instead the factory embeds feedback loops ([[llm-feedback-loop]]) so agents converge on something close to what was wanted.

**A bounded human steering surface.** The human retains input over exactly two things: behavior and architecture. Acceptance tests written in Gherkin (via Cucumber) serve as a boundary object in the anthropological sense — a shared artifact between people with problems and money and people with technical resources — and a good surface for telling agents what the software should do.

**Code reading as instrumentation.** Initially the human reads a lot of code, because reading is how a human gets feedback on whether the factory is effective; the eventual goal is to stop reading code entirely. This is explicitly distinguished from vibe coding: the reading is deliberate measurement, not passive acceptance of agent output.

**Design method.** Designing a factory resembles TDD: declare the result you want before starting, and specify in the machinery what good looks like.

**Sizing.** The factory must be fitted to the problem. Wynne did not reuse his existing factory for the RPG challenge because that factory was sized for pieces like a user story, and the game problem was the wrong size. Building a factory fitted to a problem is a new skill all engineers need to learn.

## Variants

- **Full dark factory** — the fantasy endpoint in which the process is entirely unattended and the humans are gone. Wynne treats this as the "hideous capitalist fantasy" limit case rather than a viable target.
- **Full immersion mode** — temporarily going maximally dark as a training exercise. Wynne spent a week