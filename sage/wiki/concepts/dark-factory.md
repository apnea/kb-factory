---
concept: dark-factory
entity_type: concept
aliases: ["lights-out manufacturing"]
sources: ["../corpus/He Built An AI Software Factory From Scratch, Here's What He Learned.md"]
confidence: high
created_at: 2026-12-02T18:20:22Z
---

# Dark Factory

## Definition

A **dark factory** (also "dark software factory" or "lights-out factory") is an automated software development system in which LLM-based agents do the productive work, named by analogy to manufacturing: a factory so automated that no humans work inside it and you can turn the lights off. In software, a "factory" is simply automation that involves LLMs, and such LLM-based automation can achieve more than pure deterministic automation — see [[llm-automation-exceeds-deterministic-automation]].

The term was popularized in this sense by Matt Wynne (creator of Cucumber) in an interview with Emily Bache on the Modern Software Engineering channel. Wynne took on a challenge posed by his old boss to stretch his AI skills and build a dark factory that radically improves delivery speed without compromising quality. He describes the fully realized version — a company that fires everyone while the CEO just has ideas and money falls into the bank account — as *"a hideous capitalist fantasy"* (see [[no-engineers-company-fantasy]]). The genuinely interesting question is therefore not the fantasy itself but one of degree: **how dark can parts of a process become?** Wynne's conclusion, matching Bache's opening position, is that unattended AI coding works only inside a system that human engineers continuously improve — see [[human-expertise-necessary-for-ai-automation]] and the broader pattern in [[ai-software-factory]].

## How it works

A dark factory is built from a small set of components: **skill files** (codified guidance for agents), a **harness** (the machinery that runs the agents), and a loop that repeatedly invokes an agent. In Wynne's worked example — an RPG combat challenge — the entire factory started from a few skill files and a shell script that runs a **Ralph loop**, an automated agent loop.

Two kinds of activity are visible in the commit history:

- **Ralph commits** — finished work, code plus tests, produced and committed by an agent running in the Ralph loop.
- **Kaizen commits** — human changes to the factory itself: the skills and the harness.

Early development is dominated by Kaizen commits; later development is dominated by Ralph commits. The developer maintains **two backlogs** — one of valuable product work and one "Kaizen backlog" of ways the factory should work better — and oscillates between generating value and improving the factory based on its mistakes. Building the factory is never finished, and code production starts very early, in small volumes.

Designing a factory resembles TDD: declare the result you want before starting, and specify in the machinery what "good" looks like.

### Trust and feedback loops

A central principle, credited by Wynne to Justin McCarthy (former CTO at StrongDM), is that **you cannot trust anything LLMs do**: they tell you what you want to hear (see [[llm-sycophancy]]), they lie, and they are transformers with noise in them — see [[llm-unreliability]]. With a feedback loop, however, they converge on something close to what you wanted — see [[llm-feedback-loop]].

Wynne eventually wants to stop reading code entirely, but initially reads a lot of it, because reading is how the human gets feedback on whether the factory is effective. He explicitly distinguishes this from vibe coding: the reading is an engineering measurement activity, not seat-of-the-pants acceptance of output.

### Human steering surfaces

Wynne steers two things he still wants input over: **behavior** and **architecture**. For behavior he uses Cucumber with the Gherkin acceptance test language, treating acceptance tests as a **boundary object** (in the anthropological sense): a shared artifact between the people with problems and money and the people with technical resources, and a good surface for telling agents what the software should do.

### Sizing the factory to the problem

Wynne built a fresh factory for the RPG challenge rather than reusing his existing one, because his existing factory was sized for work items like a user story and the game problem was the wrong size. He argues that building a factory fitted to a problem is a new skill all engineers need to learn.

### Full immersion

Wynne learned the approach through a week of full immersion training with Justin McCarthy, handing off completely: no hand-crafting code, no reading code, steering only from a step removed. The volume of useful software produced that week was, in his words, incredible; he compares the experience to having been to space (everything looks smaller afterward) and to TDD (once you have felt it, it is hard to go back, and it is addictive).

## Variants

- **The full dark factory** — the complete lights-out fantasy in which no humans participate. Wynne treats this as a thought-experiment ceiling rather than a practical goal; see [[no-engineers-company-fantasy]].
- **Partially darkened processes** — the realistic form: discrete slices of the pipeline handed to agent loops while humans retain the Kaizen role of continuously improving skills, harness, and feedback signals; see [[partial-dark-factory]].
- **Problem-sized factories** — factories constructed to fit the granularity of a specific problem (e.g., a user-story-sized factory versus a whole-game-sized one), rather than one general-purpose factory reused across problems.
- **LLM-based automation vs. deterministic automation** — a factory is specifically the LLM-flavored form; purely deterministic automation (classic CI, scripted pipelines) is a distinct, less expressive category, though LLM-based automation can achieve more; see [[llm-automation-exceeds-deterministic-automation]].
- **Vibe coding** — a superficially similar practice of accepting AI output without systematic verification, which Wynne explicitly rejects; a dark factory differs by institutionalizing feedback loops and up-front specifications of "good" instead of trust.

## Trade-offs

- **Trust deficit at the core.** LLMs lie and tell you what you want to hear, so unattended output cannot be trusted directly; the factory only works when wrapped in feedback loops that force convergence — see [[llm-unreliability]] and [[llm-sycophancy]].
- **Continuous human maintenance is mandatory.** The Kaizen stream never ends; the factory remains effective only while human engineers keep improving it from its mistakes. This is the direct counterargument to the lights-out fantasy — see [[human-expertise-necessary-for-ai-automation]].
- **Reading code remains necessary, at least initially.** Until the factory's feedback signals are proven, human code review is the primary sensor for factory effectiveness, limiting how dark the process can realistically become early on.
- **No factory reuse across problem sizes.** A factory fitted to one granularity of work does not transfer well to a differently sized problem, so each new class of problem requires new factory-building effort.
- **A new skill to acquire.** Designing and sizing factories, and specifying in the machinery what good looks like, is an additional engineering discipline on top of traditional skills.
- **Quality risk if quality signals are weak.** Because the approach demands that "good" be declared up front (in the spirit of TDD), an under-specified factory silently produces plausible-but-wrong work; the commit discipline of pairing code with tests is the mitigation.

## See also

- [[ai-software-factory]]
- [[human-expertise-necessary-for-ai-automation]]
- [[llm-automation-exceeds-deterministic-automation]]
- [[llm-feedback-loop]]
- [[llm-sycophancy]]
- [[llm-unreliability]]
- [[no-engineers-company-fantasy]]
- [[partial-dark-factory]]