---
concept: human-expertise-necessary-for-ai-automation
entity_type: claim
aliases: ["Emily Bache opening position", "unattended AI coding requires continuously improving human system"]
sources: ["../corpus/He Built An AI Software Factory From Scratch, Here's What He Learned.md"]
confidence: medium
created_at: 2026-12-02T18:20:48Z
---

# Human Expertise Necessary for AI Automation

## Definition

The claim that human engineering expertise remains a prerequisite for realizing the full benefits of agentic AI in software development. Automation does not eliminate the engineer; it relocates the engineer's work from hand-writing code to designing, steering, and continuously improving the system in which AI agents operate. The claim was stated as an opening position by Emily Bache on the Modern Software Engineering channel — that human engineering expertise is needed to get the full benefits of agentic AI, even as coding harnesses, guides, sensors, skills, and hooks change rapidly — and was independently reached by Matt Wynne through his [[dark-factory]] experiments: unattended AI coding works only inside a system that human engineers continuously improve.

The claim directly counters the strongest version of the automation fantasy: a factory so "dark" that a company fires everyone and the CEO merely has ideas while money falls into the bank account, which Wynne calls "a hideous capitalist fantasy." The interesting question is not whether humans can be removed entirely, but how dark individual parts of a process can become.

## How it works

The source interview with Wynne (see *He Built An AI Software Factory From Scratch, Here's What He Learned*) illustrates several concrete mechanisms through which human expertise makes AI automation effective:

- **Building a factory fitted to the problem.** Wynne constructed a factory from scratch for an RPG combat challenge — a few skill files and a shell script running a Ralph loop — rather than reusing his existing factory, because that one was sized for units like a user story and the game problem was the wrong size. He argues that designing a factory proportioned to a problem is a new skill all engineers need. The factory's moving parts (harnesses, skills, hooks — features of tools such as [[claude-code]]) are human-authored artifacts.

- **Kaizen commits vs. Ralph commits.** His commit history separates *Ralph commits* (finished code plus tests, produced and committed by an agent in a Ralph loop) from *Kaizen commits* (human changes to the factory itself — the skills and the harness). Early development holds more Kaizen commits; later, more Ralph commits. He maintains two backlogs — valuable product work and a Kaizen backlog of factory improvements — and oscillates between generating value and improving the factory from its mistakes. Building the factory is never finished.

- **Feedback loops instead of trust.** The key idea Wynne credits to Justin McCarthy is that you cannot trust anything LLMs do: they tell you what you want to hear, they lie, they are transformers with noise in them. With a feedback loop, they converge on something close to what you wanted. Designing and calibrating those loops is human work; [[llm-automation-exceeds-deterministic-automation]] only when such loops exist.

- **Reading code as instrumentation.** Wynne eventually wants to stop reading code entirely, but initially reads a lot of it, because reading is how a human obtains feedback on whether the factory is effective. This distinguishes the practice from vibe coding, where output is accepted without such feedback.

- **Steering behavior and architecture.** These are the two things Wynne still wants input over. He uses Cucumber and [[gherkin]], treating acceptance tests as a boundary object in the anthropological sense — a shared artifact between people with problems and money and people with technical resources — making them a good surface for telling agents what the software should do. This is [[acceptance-test-driven-development]] and [[executable-specification]] practice repurposed as the human's steering channel.

- **Factory design resembles TDD.** Declare the result you want before starting, and specify in the machinery what good looks like.

- **Full-immersion training.** Expertise for this mode is acquired deliberately: Wynne spent a week of full immersion with Justin McCarthy (former CTO at StrongDM), handing off completely — no hand-crafting code, no reading code, steering only from a step removed. The volume of useful software produced that week was, in his words, incredible, and he compares the shift to having been to space or to first experiencing TDD: hard to go back from, and addictive.

## Variants

- **Degrees of darkness.** Rather than a binary dark/light factory, the claim supports a spectrum: individual process steps are automated to the extent the surrounding human-built system permits.
- **Vibe coding (contrast case).** Hand-off to an AI without feedback loops or engineering oversight — the practice the claim implicitly rules out as unable to deliver full benefits.
- **Full-immersion hand-off.** The Justin McCarthy style: complete delegation of code production with the human steering only from a step removed, dependent on prior factory quality.
- **Kaizen oscillation.** The Ralph-loop-plus-Kaizen-backlog cadence, alternating value generation with factory improvement.
- **Specification-first steering.** Human expertise expressed as executable acceptance criteria in Gherkin, which also underlies the observed [[ai-coding-industry-convergence-on-atdd]].

## Trade-offs

- **Provenance.** The claim rests on a single interview and one practitioner's experience report (Bache and Wynne converging independently within it), which is suggestive rather than conclusive evidence.
- **Human time persists.** Reading code, maintaining skills and harnesses, and Kaizen work continue to consume engineering effort; the aspiration to stop reading code is a goal, not a starting state.
- **Sizing cost.** Factories are problem-sized; reuse is limited, and fitting a factory to a problem is an overhead skill every engineer must now learn.
- **Tool churn.** Harnesses, guides, sensors, skills, and hooks change rapidly, so the required human expertise must be continuously renewed rather than learned once.
- **Trust asymmetry.** Because LLM output cannot be trusted directly, removing human feedback too early degrades quality — the "darkness" of any step is capped by the strength of its feedback loop.
- **Expertise shifts rather than disappears.** The claim's practical consequence is a redefinition of the engineer's role around [[ai-software-factory]] design, not a reduction in the need for skilled engineers.

## See also

- [[acceptance-test-driven-development]]
- [[ai-coding-industry-convergence-on-atdd]]
- [[ai-software-factory]]
- [[claude-code]]
- [[dark-factory]]
- [[executable-specification]]
- [[gherkin]]
- [[llm-automation-exceeds-deterministic-automation]]