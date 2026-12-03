---
source: ../corpus/He Built An AI Software Factory From Scratch, Here's What He Learned.md
source_type: article
source_hash: sha256:84ada948cca921221a9dfaf36bbc3fefab554b50f7936296bdbed2f53245ede8
context_hash: 4ca1a0d304e9ba82
compiled_at: 2026-12-02T18:13:35Z
chunk_count: 1
---

## Key claims

- Unattended AI coding (a "dark factory") works only inside a system that human engineers continuously improve; human engineering expertise is required to get the full benefits of agentic AI (Emily Bache's opening position, which Matt Wynne's conclusion matches).
- A "dark factory" is a term from manufacturing: a factory so automated no humans work inside. The full software version — a company with no engineers where the CEO just has ideas while money arrives — Wynne calls "a hideous capitalist fantasy." The practical question is how dark individual parts of a process can become.
- A factory is automation involving LLMs, and LLM-based automation can achieve more than pure deterministic automation.
- LLMs cannot be trusted: they tell you what you want to hear, they lie, they are "transformers with noise in them" (idea credited to Justin McCarthy). With a feedback loop, they converge on something close to what was wanted.
- Building a factory fitted to a specific problem is a new skill engineers need; factories are sized to the pieces they process (e.g., a factory sized for user stories was wrong for a game problem).
- Designing a factory resembles TDD: declare the result you want before starting, and specify in the machinery what good looks like.
- Building the factory is never finished; code production starts very early in small volumes.
- A dark factory does not mean firing engineers; a well-engineered system must keep code quality, architecture, and specifications good through continuous engineering and constant kaizen (Bache's takeaway).
- Learning is best done on a "side quest" — a safe, personally desired, slightly crazy-ambitious problem — because learning in a real codebase where mistakes are terrifying is too hard an environment.

## Methodology

- Full immersion training: Wynne spent a week with Justin McCarthy (former CTO, StrongDM) with complete handoff — no hand-crafting code, no reading code, steering only from a step removed.
- Worked example: building a factory from scratch for an RPG combat challenge, starting from only a few skill files and a shell script running a Ralph loop; the full commit history was retained as evidence.
- Commit taxonomy: distinguishing "Ralph commits" (finished code plus tests produced by an agent in a Ralph loop) from "Kaizen commits" (human changes to the factory itself — skills and harness), and tracking their ratio over time.
- Dual backlogs: one backlog of valuable product work and one Kaizen backlog of ways the factory should work better; oscillating between generating value and improving the factory from its mistakes.
- Human steering of behavior and architecture via: Cucumber with Gherkin acceptance tests, treating acceptance tests as a boundary object (anthropological sense) between people with problems/money and people with technical resources; architecture decision records (ADRs) paired with a regular architecture coherence review; reading every word of the Gherkin and ADRs while staying out of code-level details.
- Reading code heavily early on as the human feedback mechanism for judging factory effectiveness, with the goal of eventually stopping; explicitly distinguished from vibe coding.

## Results

- During the week of full immersion, the amount of software doing useful things for the business was, in Wynne's words, incredible; he compares the experience to having been to space and to TDD — once felt, hard to go back, and addictive.
- Commit history pattern: early development holds more Kaizen commits; later it holds more Ralph commits, showing the shift from factory-building to agent-produced work.
- Feedback loops allow untrusted LLM output to converge on close to what was intended, letting Wynne control behavior and architecture without reading implementation details.
- A complete factory for the RPG combat challenge was built from scratch with a documented commit history, demonstrating the side-quest learning approach.

## Concepts

dark factory, agentic AI, coding harness, LLM-based automation, deterministic automation, Ralph loop, Ralph commits, Kaizen commits, Kaizen backlog, full immersion training, boundary object, acceptance testing, Cucumber, Gherkin, architecture decision records (ADRs), architecture coherence review, feedback loops, TDD analogy, vibe coding (as contrast), skill files, harness, side quest, trust in LLMs, steering behavior and architecture, continuous engineering, code quality, specifications