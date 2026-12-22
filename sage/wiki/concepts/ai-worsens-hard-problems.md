---
concept: ai-worsens-hard-problems
entity_type: claim
aliases: ["AI changes economics of code production but worsens hard problems"]
sources: ["../corpus/The Industry Is Catching Up The Only Way to Generate AI Code That Works.md"]
confidence: high
created_at: 2026-12-22T09:07:32Z
---

# AI Worsens Hard Problems

## Definition

The observation that AI-assisted programming does not make software development's fundamental difficulties disappear — it makes them worse. Per Dave Farley, programming has always faced three hard problems: precisely specifying what you want, verifying that you got it, and making progress in small steps. Generative AI dramatically improves the economics of only one activity — producing code — while actively degrading the other three. The bottleneck therefore shifts from writing code to knowing whether the code is correct.

## How it works

The claim rests on three mechanisms:

- **Specification degrades.** Prompts are vaguer than programs and open to misinterpretation. Natural language lacks the formality of code, so the "specification" a model receives admits many readings. Kent Beck's dictum — 80% of a payroll system in one prompt is the same thing as 0% — captures that partial intent is effectively no intent.
- **Verification degrades.** Models change more than they were asked to, and generation rates far exceed review capacity. Steve Yegge reports producing 12,000 lines a day with agents, more than any human can meaningfully review. Dan Luu observes that at scale, "anything that's not well tested gets stochastically degraded": without strong verification scaffolding, quality decays probabilistically with every generation. The relevant question is not how fast code can be generated but how fast we can confirm it does the right things.
- **Small steps degrade.** A thousand lines a minute tempts steps so large that important changes drown in noise, destroying the feedback granularity that incremental development depends on.

A corollary: asking the agent to write tests *after* the code fails, because a test generated from the code can only confirm what the code already does. Intent must come from humans, in a form that measures the result — which motivates [[executable-specification]] and [[acceptance-test-driven-development]] as the corrective ([[ai-coding-industry-convergence-on-atdd]]).

## Variants

- **Post-hoc AI testing** — generating tests from AI-written code; widely attempted, structurally insufficient.
- **Prose spec-driven development** — GitHub Spec Kit, Amazon Kiro, Tessl: intent as source of truth, but expressed in markdown, so nothing mechanically fails on violation (see Colin Eberhardt's "Cody's Law": markdown specs lack the formality of code).
- **Executable specifications** — behavior-level tests (e.g., [[gherkin]] scenarios) as the source of truth, giving the agent freedom over *how* but none over *what*.
- **Constrained autonomy** — Bob Martin's approach: never read the agent's code, but surround it with unit tests, Gherkin tests, QA procedures, quality metrics, and [[mutation-testing]].

## Trade-offs

- **Speed vs. correctness:** AI's code-generation gains are real but capped by verification throughput; unverified volume compounds risk rather than progress.
- **Human intent is irreplaceable:** the spec must encode goals the code cannot self-derive, meaning [[human-expertise-necessary-for-ai-automation]] remains central — [[claude-code]] guidance likewise says not to ship what you cannot verify.
- **Prose specs are just prompts:** without executability, a longer specification offers no enforcement, returning teams to reading code and hoping.
- **Scale amplifies error:** stochastic degradation means agents at scale without strong tests make things worse faster than humans ever could.

## See also

- [[acceptance-test-driven-development]]
- [[ai-coding-industry-convergence-on-atdd]]
- [[claude-code]]
- [[executable-specification]]
- [[gherkin]]
- [[human-expertise-necessary-for-ai-automation]]
- [[kent-beck-tdd-superpower-with-agents]]
- [[mutation-testing]]