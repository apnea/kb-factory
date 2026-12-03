---
concept: test-driven-development
entity_type: technique
aliases: ["TDD", "test-driven design", "test-first development"]
sources: ["../corpus/The Industry Is Catching Up The Only Way to Generate AI Code That Works.md"]
confidence: high
created_at: 2026-12-02T18:23:57Z
---

# Test Driven Development

## Definition

Test Driven Development (TDD) is a software engineering discipline in which tests are written *before* the production code they exercise, so that the tests function as an executable specification of intent rather than as after-the-fact verification. The developer expresses a desired behavior as a failing test, writes just enough code to make it pass, and then improves the code's structure while keeping the test green. The central principle — famously associated with Kent Beck — is that the tests define *what* the software must do, while leaving *how* it does it entirely open. Dave Farley, who has taught the practice for roughly twenty years, frames it as humans stating intent in an executable, behavior-level form and granting the implementer total freedom over the "how" but none over the "what."

A defining property distinguishes TDD from ordinary testing: a test written *after* the code can only confirm what the code already does, because the test is derived from the implementation. A test written *first* must be derived from intent, independent of any implementation, and therefore actually measures whether the result is right.

## How it works

TDD operates through the [[red-green-refactor]] cycle, repeated in very small steps:

1. **Red** — Write a small test expressing one piece of desired behavior. Run it and watch it fail; the failure proves the test can fail and that the behavior does not yet exist.
2. **Green** — Write the minimal production code that makes the test pass. Do not gold-plate.
3. **Refactor** — Clean up both the code and the tests, removing duplication and improving names and structure, while the suite stays green.

Because the suite is kept passing at all times, it doubles as a regression safety net and as living documentation: the tests collectively *are* the specification of the system. Emily Bache makes this point directly — all the tests together form the specification, whoever wrote each kind.

The discipline also enforces the small-steps progression that Farley identifies as one of programming's three hard problems (specify precisely what you want, verify you got it, and make progress in small steps). TDD couples specification and verification into a single mechanism: the failing test is simultaneously a precise statement of intent and a measurable check on the result.

### TDD with AI coding agents

AI-assisted development has renewed the practice's relevance. Code generation is no longer the bottleneck — verification is. Practitioners such as Steve Yegge report producing on the order of 12,000 lines of agent-written code per day, far more than a human can meaningfully review. Kent Beck calls TDD a "superpower" in this context, and observes that 80% of a payroll system produced in one prompt is effectively the same as 0%, because nothing about it is verified. Dan Luu, writing about running agents at scale, notes that "anything that's not well tested gets stochastically degraded."

In this setting the tests become the interface between human intent and machine implementation:

- The human writes behavior-level tests (specifications) first.
- The agent is granted freedom over implementation and none over behavior.
- The agent's output is judged against the spec, not by reading the code. Bob Martin, for example, no longer reads the code his agents write, instead surrounding them with extreme constraints: unit tests, [[gherkin]] tests, QA procedures, quality metrics, and [[mutation-testing]]. Anthropic's [[claude-code]] guidance takes the same stance: do not ship what you cannot verify.

Adam Tornhill, after 25 years of TDD, found that fine-grained red-green-refactor is impractical for agent work and dropped it — but kept one rule: drive every change through a failing test, with the tests moved up to end-to-end behavior specifications.

## Variants

- **Acceptance Test Driven Development (ATDD)** — drives development from the outside in with acceptance tests written as behavior-level specifications, often in Gherkin. Farley argues this is the form the industry is converging on for AI work; see [[ai-coding-industry-convergence-on-atdd]] and [[acceptance-test-driven-development]].
- **Behavior-Driven Development (BDD)** — Dan North's refinement of TDD/ATDD emphasizing shared, readable specifications (Given/When/Then) as a communication tool.
- **Classic (Detroit) vs. mockist (London) schools** — differing on whether tests exercise real collaborator objects or isolated units behind mocks, which changes design pressure.
- **Executable specification** — the generalization of the idea: the specification itself runs and either passes or fails; see [[executable-specification]].
- **Spec-driven development tools (2025)** — GitHub's Spec Kit, Amazon's Kiro, and Tessl treat the specification as the source of truth, but their specs are prose (markdown). Farley accepts the diagnosis while rejecting the medium: a prose specification is "a prompt with a longer word count," and nothing fails when the agent violates it.
- **Mutation testing** — not a variant of TDD but a complement that measures whether the tests actually detect defects, valuable when tests are the only thing standing between you and unreviewed agent output.

## Trade-offs

- **Upfront cost and skill.** TDD demands the ability to specify behavior precisely before building it — the hardest part of programming — and a learning curve before it feels productive.
- **Slower initial velocity, faster long-term velocity.** Short-term throughput drops; regression safety, design feedback, and changeability improve.
- **Test quality is not guaranteed.** Weak tests give false confidence; mutation testing is one way to audit suite strength.
- **Fine granularity breaks down at AI scale.** Line-by-line red-green-refactor is impractical when agents emit thousands of lines; the practice must move up to coarser, behavior-level specifications, trading some feedback precision for tractability.
- **Tests-after-the-fact is a trap with agents.** Asking the agent to write tests after generating code produces tests that merely confirm what the code already does; intent must come from the human, in a form that measures the result.
- **Prose specs fall short.** Non-executable specifications do not fail when violated, returning you to reading code and hoping.
- **Human judgment remains essential.** Someone must decide what the tests should say, which is itself expertise; see [[human-expertise-necessary-for-ai-automation]].

## See also

- [[acceptance-test-driven-development]]
- [[ai-coding-industry-convergence-on-atdd]]
- [[claude-code]]
- [[executable-specification]]
- [[gherkin]]
- [[human-expertise-necessary-for-ai-automation]]
- [[mutation-testing]]
- [[red-green-refactor]]