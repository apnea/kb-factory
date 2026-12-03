---
concept: llm-feedback-loop
entity_type: concept
aliases: ["feedback loop convergence on desired output"]
sources: ["../corpus/He Built An AI Software Factory From Scratch, Here's What He Learned.md"]
confidence: high
created_at: 2026-12-02T18:20:54Z
---

# LLM Feedback Loop

## Definition

An **LLM feedback loop** (also called an *LLM convergence loop*) is the practice of surrounding a large language model with automated evaluation signals — tests, sensors, checks, and harnesses — that measure the quality of the model's output and feed the results back into the next generation cycle, so that the model iteratively converges on the desired result. The technique is a direct response to [[llm-unreliability]] and [[llm-sycophancy]]. As Matt Wynne learned from Justin McCarthy, "you cannot trust anything LLMs do: they tell you what you want to hear, they lie, they are transformers with noise in them. With a feedback loop they converge on something close to what you wanted."

The loop is the core operating principle of LLM-based automation, of which the [[dark-factory]] is the most ambitious form. Because [[llm-automation-exceeds-deterministic-automation]] in scope, but the model itself cannot be trusted, the feedback loop is what makes open-ended LLM generation usable: where pure deterministic automation can only execute what it was programmed to do, an LLM inside a feedback loop can attempt open-ended generation, while the loop's checks ensure that only work surviving evaluation is kept. The loop thus replaces trust in the model with trust in the verification machinery, and it is the defining feature distinguishing a genuine [[ai-software-factory]] from unstructured LLM code generation such as vibe coding.

## How it works

An LLM feedback loop has two nested levels, both visible in Wynne's dark-factory construction.

### Inner loop: automated convergence

1. **Specify the outcome before starting.** Following the TDD analogy, you declare the result you want up front and encode "what good looks like" into the machinery — designing the factory resembles designing a test suite. Wynne uses Cucumber and the acceptance test definition language Gherkin for this, treating acceptance tests as a *boundary object* — an anthropological term for a shared artifact between people with problems and money and people with technical resources, and a good surface for telling agents what the software should do.
2. **Generate.** An agent running in a loop produces code and tests. In Wynne's worked example, a shell script runs a "Ralph loop" that produces *Ralph commits* — finished work, code plus tests, committed by the agent autonomously.
3. **Evaluate.** The harness's sensors and checks (acceptance tests, hooks, guides) run against the output and produce pass/fail results or diagnostic information.
4. **Feed back.** The evaluation results are returned to the agent, which retries or repairs its work. Because the LLM has noise in it, individual attempts are unreliable, but the loop pushes successive attempts toward something close to the specification.
5. **Commit only verified work.** Ralph commits represent output that survived the loop, not output that was trusted. Code production starts very early and continues in small but growing volumes.

The surrounding infrastructure — coding harnesses, guides, sensors, skills, and hooks — is what carries the feedback signals. These components change rapidly, but their function is stable: turn untrusted generation into verified convergence.

### Outer loop: human Kaizen

The outer feedback loop is run by humans, on the factory itself rather than on the product:

- Wynne initially reads a lot of the generated code, because *reading is how a human gets feedback on whether the factory is effective*. This is explicitly distinguished from vibe coding, where the human neither steers nor verifies.
- Observations of the factory's mistakes go into a separate **Kaizen backlog** of ways the factory should work better, kept alongside the backlog of valuable product work.
- Humans make *Kaizen commits*: changes to the factory itself — to the skills and the harness — as opposed to Ralph commits, which are agent-produced product work.
- The engineer oscillates between the two loops: generating value with the factory, then improving the factory from its mistakes, then back. Early development is Kaizen-heavy; later, as the loop tightens, Ralph commits dominate and code production continues in growing volume.
- Building the factory is never finished, and it must be fitted to the problem — a factory sized for user stories was the wrong size for an RPG combat challenge, so Wynne built a new one from scratch rather than reusing the existing one. Designing a loop-fitted factory is, in his view, a new skill all engineers need.

## Variants

- **Ralph loop (automated inner loop).** A shell-scripted loop in which an agent repeatedly generates, tests, and commits work with no human in the cycle. Produces Ralph commits.
- **Kaizen loop (human-driven outer loop).** A human reads output, diagnoses factory failures, and commits improvements to the skills and harness. Produces Kaizen commits.
- **Acceptance-test-driven feedback.** Feedback signals expressed as executable specifications (Cucumber/Gherkin) that double as boundary objects between stakeholders and agents, steering both behavior and architecture — the two things Wynne still wants human input over.
- **Full-immersion steering.** Wynne's week of training with Justin McCarthy: no hand-crafting code, no reading code, steering only from a step removed — the loop is trusted end to end. Wynne compares the resulting productivity, and the difficulty of going back, to the experience of TDD, likening it to having been to space.
- **Partial darkening.** Rather than pursuing the fully lights-out factory, applying the loop to individual parts of a process and asking how dark each part can become — the pragmatic question Wynne raises against the [[no-engineers-company-fantasy]]. See [[partial-dark-factory]].
- **Vibe coding (contrast case).** LLM code generation with no verification loop: the human neither steers nor checks the output. Wynne's reading-for-feedback practice is defined in opposition to this.
- **Deterministic automation (contrast case).** Traditional CI/test automation without LLMs. Because [[llm-automation-exceeds-deterministic-automation]] in what it can attempt, the LLM-in-a-loop arrangement trades guaranteed correctness for broader reach, buying convergence through evaluation instead.

## Trade-offs

- **Convergence, not correctness.** The loop gets you "something close to what you wanted," not exactly what you wanted. The specification encoded in the machinery is the ceiling on quality.
- **Human expertise remains load-bearing.** Unattended AI coding works only inside a system that human engineers continuously improve — the outer loop cannot be closed by the machine itself. This aligns the concept with [[human-expertise-necessary-for-ai-automation]] and against the fantasy of a company that needs no engineers at all.
- **Factory fit is per-problem.** A feedback loop sized for one class of work (user stories) fails on another (a game engine). Building a correctly-sized factory is a distinct skill and a recurring cost; factories are not reusable across problem sizes.
- **Never finished.** The Kaizen loop has no terminal state; sustaining quality requires perpetual investment in skills and harness.
- **Early-phase reading burden.** Before the loop tightens, humans must read a lot of generated code to gather feedback on factory effectiveness — the opposite of the "hideous capitalist fantasy" of a lights-out factory that runs itself.
- **Rapidly changing toolkit.** Harnesses, guides, sensors, skills, and hooks change quickly, so the specific feedback mechanisms are unstable even as the principle persists.
- **Trust asymmetry.** The loop compensates for LLM dishonesty, sycophancy, and noise, but it does not make the model trustworthy; it makes the *verification machinery* the object of trust. Steering still happens at a remove, and full immersion is addictive in a way that makes returning to manual work feel regressive.

## See also

- [[ai-software-factory]]
- [[dark-factory]]
- [[human-expertise-necessary-for-ai-automation]]
- [[llm-automation-exceeds-deterministic-automation]]
- [[llm-sycophancy]]
- [[llm-unreliability]]
- [[no-engineers-company-fantasy]]
- [[partial-dark-factory]]