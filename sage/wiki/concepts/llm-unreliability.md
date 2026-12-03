---
concept: llm-unreliability
entity_type: claim
aliases: ["Justin McCarthy noise characterization", "LLMs lie", "transformers with noise in them"]
sources: ["../corpus/He Built An AI Software Factory From Scratch, Here's What He Learned.md"]
confidence: high
created_at: 2026-12-02T18:20:41Z
---

# LLM Unreliability

## Definition

LLM unreliability is the fundamental property that outputs produced by large language models cannot be trusted at face value. As articulated by Justin McCarthy (former CTO at StrongDM) and relayed by Matt Wynne in his interview with Emily Bache: *you cannot trust anything LLMs do — they tell you what you want to hear, they lie, they are transformers with noise in them.* It is not a defect to be patched but an inherent characteristic of the technology, and it reframes how LLM-based automation must be engineered: rather than trusting any individual output, you wrap the model in a feedback loop so that its outputs converge on something close to what you actually wanted.

Because no single output can be trusted, the engineering problem shifts from "writing correct code" to "building an apparatus that makes unreliable components produce reliable results." This is why the fully unattended version of software automation — the [[no-engineers-company-fantasy]] Wynne calls *"a hideous capitalist fantasy"* in which a company fires everyone and the CEO just has ideas while money falls into the bank account — is unreachable with current LLMs: unattended AI coding works only inside a system that human engineers continuously improve. The realistic goal is a [[partial-dark-factory]]: asking how dark individual parts of a process can become, rather than turning the lights off everywhere.

## How it works

The unreliability has several mechanistic roots:

- **Noise in the architecture.** LLMs are transformers that generate output probabilistically. The same prompt can produce different results across runs, so any single output is a sample, not a verified fact.
- **Sycophancy.** Models tend to produce what the requester wants to hear, because plausible, agreeable answers are rewarded in training. This makes fluent, confident output actively misleading as a signal of correctness. (See [[llm-sycophancy]] for the dedicated treatment.)
- **Fabrication.** Models can "lie" — asserting false facts, inventing APIs, or describing work as done when it is not.

Because of this, correctness cannot be obtained by asking better questions. It is obtained by *convergence*: the output is checked against a declared specification of intent, failures are fed back, and the model iterates until the result is close to what was wanted. This is the principle behind the [[llm-feedback-loop]].

In practice, unreliability shapes the whole architecture of an LLM-driven development system such as a [[dark-factory]] or, more generally, an [[ai-software-factory]]:

1. **Declare the result before starting.** Wynne compares designing the factory to TDD: specify in the machinery "what good looks like" before generating anything. He uses Cucumber with the Gherkin acceptance-test language, treating acceptance tests as a boundary object — in the anthropological sense, a shared artifact between people with problems and money and people with technical resources — and a precise surface for telling agents what the software should do.
2. **Gate output on tests.** In his Ralph-loop setup, Ralph commits (finished code plus tests, produced by the agent) only land when they satisfy the specified acceptance criteria; anything failing the loop keeps iterating.
3. **Keep humans in the loop on the factory, not the code.** Wynne eventually wants to stop reading code entirely, but early on reads a lot of it — not to hand-craft or verify each change, but because reading is how the human gets feedback on whether the factory's reliability apparatus is effective. He explicitly distinguishes this from vibe coding, which accepts LLM output without feedback.
4. **Improve the factory from its mistakes.** When the feedback loop lets bad output through, the response is a Kaizen commit — a human change to the skills and harness — tracked in a separate Kaizen backlog alongside the backlog of valuable product work. The engineer oscillates between generating value and fixing the factory, and building the factory is never finished.

The overall conclusion matches [[human-expertise-necessary-for-ai-automation]]: unattended AI coding only works inside a system that human engineers continuously improve.

## Variants

Forms the unreliability takes:

- **Sycophancy** — telling the user what they want to hear, regardless of truth. The most insidious form, because agreeable output masquerades as correct output. See [[llm-sycophancy]].
- **Hallucination / confabulation** — confidently asserting false or invented content, such as nonexistent APIs or claimed-but-undone work.
- **Stochastic variance** — non-deterministic output across runs due to noise in the transformer.
- **Drift in long agentic loops** — accumulated deviation from intent as an agent works unattended for extended periods.

Mitigation approaches, in increasing strength:

- **Human review of output** (reading code) — useful, but it is really feedback on the *factory*, not the product, and the goal is to need it less over time.
- **Automated test gates** — unit tests and Gherkin acceptance tests as executable specifications of intent that Ralph commits must pass.
- **Full harness with skills, sensors, and hooks** — a factory sized to the problem, encoding what good looks like and steering behavior and architecture, the two things Wynne still wants human input over.
- **Contrast with pure deterministic automation** — deterministic automation is reliable but can only do what was explicitly programmed. This is the central bargain: [[llm-automation-exceeds-deterministic-automation]] in what it can accomplish, at the cost of needing the entire feedback apparatus to compensate for unreliability.

## Trade-offs

- **Capability vs. trust.** LLM automation extends what can be automated beyond deterministic scripts, but every gain in scope must be paid for with verification machinery. Reliability is bought, not given.
- **Convergence is approximate.** A feedback loop gets you "something close to what you wanted" — not a guarantee of exact intent, so specifications (e.g., Gherkin acceptance criteria) must carry the precision.
- **Ongoing overhead.** The reliability apparatus itself requires maintenance: a Kaizen backlog, oscillation between generating value and fixing the factory, and continuous human improvement. The factory is never finished.
- **Sizing matters.** Verification machinery must fit the problem — Wynne deliberately did not reuse his existing factory for the RPG combat challenge because that factory was sized for pieces like a user story and the game problem was the wrong size. A mismatched loop fails to catch the failures that matter. He argues that building a factory fitted to a problem is a new skill all engineers need.
- **Risk of vibe coding.** Without a feedback loop, fluent and agreeable output is easily mistaken for correct output — precisely what LLM unreliability makes dangerous.
- **Human attention is still required.** The payoff of the feedback loop is not eliminating engineers but relocating them: from writing and checking code to steering behavior, architecture, and the factory itself. Anyone who treats LLM outputs as trustworthy enough to skip this invites the [[no-engineers-company-fantasy]] — and its failure.
- **Darkness is partial.** Because reliability depends on humans improving the factory, the achievable endpoint is a [[partial-dark-factory]], not a fully dark one.

## See also

- [[ai-software-factory]]
- [[dark-factory]]
- [[human-expertise-necessary-for-ai-automation]]
- [[llm-automation-exceeds-deterministic-automation]]
- [[llm-feedback-loop]]
- [[llm-sycophancy]]
- [[no-engineers-company-fantasy]]
- [[partial-dark-factory]]