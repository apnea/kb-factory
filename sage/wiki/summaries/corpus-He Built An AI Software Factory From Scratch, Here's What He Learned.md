---
source: ../corpus/He Built An AI Software Factory From Scratch, Here's What He Learned.md
source_type: article
source_hash: sha256:84ada948cca921221a9dfaf36bbc3fefab554b50f7936296bdbed2f53245ede8
context_hash: a14c8f9fab6f58bb
compiled_at: 2026-12-22T09:14:50Z
chunk_count: 1
---

## Key Claims

- Unattended AI coding ("dark factory" software development) works only inside a system that human engineers continuously improve; human engineering expertise remains essential.
- LLMs cannot be trusted on their own — they tell you what you want to hear and contain noise — but with feedback loops they converge on something close to what was intended.
- Building a factory fitted to the problem at hand is a new skill engineers need; factories sized for one problem type (e.g., user stories) don't transfer directly to others.
- Continuous improvement (kaizen) of the factory itself is never finished; code production starts early in small volumes.
- A "dark factory" does not mean eliminating engineers; it means engineering the system that keeps code quality, architecture, and specifications good when agents generate unread code.

## Methodology

- A week-long full immersion training under Justin McCarthy (former CTO, StrongDM), where Wynne handed off completely: no hand-crafted code, no reading code, steering only from a step removed.
- A worked example: building a factory from scratch for an RPG combat challenge, starting from a few skill files and a shell script running a Ralph loop.
- Commit history classified into two types: "Ralph commits" (agent-produced code plus tests) and "Kaizen commits" (human improvements to skills and harness); early development has more Kaizen commits, later more Ralph commits.
- Two backlogs maintained: valuable product work and a Kaizen backlog of factory improvements.
- Trust maintained through feedback surfaces the human reads entirely: Gherkin acceptance tests (treated as a boundary object between business and technical stakeholders) and architecture decision records with a regular architecture coherence review.
- Factory design treated like TDD: declare the desired result beforehand and specify in the machinery what "good" looks like.

## Results

- During the immersion week, an "incredible" volume of useful software was produced; Wynne compares the experience to having been to space and to discovering TDD — addictive and hard to reverse.
- In the RPG combat example, the commit history shows the expected progression from Kaizen-heavy to Ralph-heavy commits.
- Wynne steers behavior and architecture (via Gherkin and ADRs) while deliberately staying out of low-level code details; his goal is to eventually stop reading code entirely.
- Recommended entry path: take a "side quest" — a safe, ambitious personal problem — rather than learning in a real codebase where mistakes are costly.

## Concepts

dark factory, agentic AI, Ralph loop, Ralph commits, Kaizen commits, kaizen backlog, full immersion training, vibe coding (distinguished from), feedback loops, acceptance tests, Gherkin, Cucumber, boundary object, architecture decision records (ADRs), architecture coherence review, TDD analogy, side quest, Samman Coaching