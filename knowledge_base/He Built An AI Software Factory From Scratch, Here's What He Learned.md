# He Built An AI Software Factory From Scratch, Here's What He Learned
# https://www.youtube.com/watch?v=V4i2FQRTZJU
# ingested 2026-11-29 via summarize + opencode

Matt Wynne (as heard: "Matt Winn"), known for his work on Cucumber, describes building "dark factories" for software development in an interview with Emily Bache (as heard: "Emily Baitsch") on the Modern Software Engineering channel. Bache's opening position is that human engineering expertise is needed to get the full benefits of agentic AI, even as coding harnesses, guides, sensors, skills, and hooks change rapidly. Wynne was challenged by his old boss to stretch his AI skills and create a dark factory that radically improves delivery speed without compromising quality, and his conclusion matches Bache's: unattended AI coding works only inside a system that human engineers continuously improve.

## What a Dark Factory Is

The term comes from manufacturing: a factory so automated that no humans work inside and you can turn the lights off. Wynne calls the full version for software *"a hideous capitalist fantasy"* in which a company fires everyone and the CEO just has ideas while money falls into the bank account. The interesting question is how dark parts of a process can become. A factory is simply automation that involves LLMs, and LLM-based automation can achieve more than pure deterministic automation.

## Full Immersion Training

Earlier in the year Wynne spent a week in full immersion training with Justin McCarthy, former CTO at StrongDM (as heard: "Strong DM"). He handed off completely: no hand-crafting code, no reading code, steering only from a step removed. The amount of software doing useful things for the business that week was, in his words, incredible. He compares the feeling to having been to space, everything suddenly looks smaller, and to TDD: once you have felt it, it is hard to go back, and it is addictive.

## Kaizen and Ralph Commits

In a worked example Wynne built a factory from scratch for an RPG combat challenge, starting from only a few skill files and a shell script that runs a Ralph loop. He did not reuse his existing factory because that one was sized for pieces like a user story, and the game problem was the wrong size. He argues that building a factory fitted to a problem is a new skill engineers all need.

His commit history shows two kinds of commits. Ralph commits are finished work, code plus tests, produced and committed by an agent running in a Ralph loop. Kaizen commits are human changes to the factory itself, to the skills and the harness. Early development holds more Kaizen commits; later it holds more Ralph commits. He keeps two backlogs, valuable product work and a Kaizen backlog of ways the factory should work better, and oscillates between generating value and improving the factory from its mistakes. Building the factory is never finished, and code production starts very early in small volumes. Designing a factory resembles TDD: declare the result you want before starting, and specify in the machinery what good looks like.

## Trust, Feedback Loops, and Code Quality

Wynne eventually wants to stop reading code entirely, but initially reads a lot of it, because reading is how a human gets feedback on whether the factory is effective. He distinguishes this from vibe coding. The big idea he credits to Justin McCarthy is that you cannot trust anything LLMs do: they tell you what you want to hear, they lie, they are transformers with noise in them. With a feedback loop they converge on something close to what you wanted.

He steers behavior and architecture, the two things he still wants input over. He uses Cucumber and the acceptance test definition language Gherkin, treating acceptance tests as a boundary object in the anthropological sense, a shared artifact between people with problems and money and people with technical resources, and a good surface for telling agents what the software should do. He uses architecture decision records with an architecture coherence review as a regular feedback loop on the factory. He reads every word of the Gherkin and the ADRs. He stays out of indentation, counts of if statements, and which classes solve a problem.

## Getting Started

His advice is to take a side quest: a safe problem, something you want to exist in the world, ambitious enough that it feels slightly crazy. Learning in a real codebase, where everything matters and mistakes are terrifying, is too hard an environment.

Bache's takeaway is that a dark factory does not mean firing engineers. If agents generate code you do not intend to read, a well-engineered system must keep code quality, architecture, and specifications good. That means continuous engineering and constant kaizen to improve the setup.

## People and Artifacts Referenced

- Emily Bache (as heard: "Emily Baitsch") - software developer, creator of Samman Coaching (as heard: "Saman Coaching"), runs the Modern Software Engineering YouTube channel; this interview is part of her AI briefings series.
- Matt Wynne (as heard: "Matt Winn") - Cucumber, the open source tool for specifying behavior and collaborating with stakeholders (https://cucumber.io); Gherkin, the acceptance test definition language used with it; Lean Software Production, a consultancy focused on AI training for software engineers; Impact Works, providing software to nonprofits; the RPG combat challenge factory example with full commit history; the Kaizen backlog practice.
- Justin McCarthy - former CTO at StrongDM (https://www.strongdm.com), ran the week-long full immersion dark factory training Wynne attended.
