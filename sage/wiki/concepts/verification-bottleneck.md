---
concept: verification-bottleneck
entity_type: concept
aliases: ["do not ship what you cannot verify", "verification not generation"]
sources: ["../corpus/The Industry Is Catching Up The Only Way to Generate AI Code That Works.md"]
confidence: high
created_at: 2026-12-02T14:34:29Z
---

# Verification Bottleneck

## Definition

The **verification bottleneck** is the inversion of software development's limiting constraint in the era of AI coding agents. For most of the discipline's history, the scarce resource was the production of code; with LLM-based agents, code generation becomes cheap and abundant, and the rate-limiting step becomes knowing that the generated code does the right things. The binding constraint shifts from *writing* to *specifying and verifying*: the question is no longer how fast code can be produced, but how fast its correctness can be established. Dave Farley frames it as one of three permanent hard problems of programming — specify precisely what you want, verify that you got it, and make progress in small steps — where AI accelerates only the middle activity of producing code while making all three hard problems worse. The claim underlies the broader [[ai-coding-industry-convergence-on-atdd]] and motivates the practice of [[verification-instead-of-code-review]].

## How it works

The mechanism has several reinforcing parts:

- **Cheap generation, unchanged verification capacity.** Steve Yegge reports producing roughly 12,000 lines of code per day with agents — more than any human can review meaningfully. Human review throughput does not scale with generation throughput, so review becomes the queue everything waits in.
- **Vaguer inputs.** Prompts are vaguer than programs and open to misinterpretation, so the specification problem gets *harder* with AI, not easier. Models also change more than they were asked to, so outputs need checking for unintended changes, not just intended ones.
- **Noise from big steps.** A thousand lines a minute tempts steps so large that important changes drown in noise, undermining the small-steps discipline that previously made progress controllable.
- **Stochastic degradation.** Dan Luu, writing about running agents at scale, observes that "anything that's not well tested gets stochastically degraded" — unverified code drifts over successive agent operations rather than failing cleanly.
- **Tests cannot be delegated after the fact.** Asking the agent to write the tests after the code fails as a verification strategy, because a test generated from existing code can only confirm what the code already does. Intent must come from the humans, in a form that measures the result — which is precisely the role of [[executable-specification]].

Kent Beck's formulation captures the economics: getting 80% of a payroll system in one prompt is the same thing as getting 0%, because the unverified portion cannot be trusted or shipped. The practical consequence, argued by Farley and the practitioners he surveys, is that verification speed becomes the true throughput of an AI-assisted workflow. The remedy is [[acceptance-test-driven-development]]: humans state intent as executable, behavior-level specifications — the *what* — and the agent gets total freedom over the *how* but none over the *what*. Bob Martin no longer reads the code his agents write at all, instead surrounding them with extreme constraints: unit tests, [[gherkin]] acceptance tests, QA procedures, quality metrics, and [[mutation-testing]] — an instance of [[verification-instead-of-code-review]].

## Variants

Several distinct responses to the verification bottleneck appear in practice, together forming the [[ai-coding-industry-convergence-on-atdd]]:

- **Constraint-wrapped agents (Bob Martin).** The human stops reading generated code entirely and relies on dense automated verification: unit tests, [[gherkin]] tests, QA procedures, quality metrics, and [[mutation-testing]].
- **Failing-test-first for agents (Adam Tornhill).** Tornhill dropped fine-grained red-green-refactor for agent work but kept one rule: drive every change through a failing test. The tests move up from implementation-level to specifications of end-to-end behavior.
- **Executable-spec feeding (Sean Grove, OpenAI).** His instruction to the AI Engineer World's Fair: "Make the specification executable. Feed the spec to the model and test against the spec." The specification is simultaneously the input to generation and the oracle for verification.
- **Specification as test suite (Emily Bache).** All the tests together form the specification, regardless of which kind each test is — collapsing spec-writing and test-writing into one activity.
- **Vendor guidance (Anthropic).** The [[claude-code]] guidance encodes the bottleneck as a shipping rule: do not ship what you cannot verify.
- **Prose spec-driven development (2025 wave).** GitHub's Spec Kit, Amazon's Kiro, Tessl (which proposes maintaining the spec rather than the code, treating code as a regeneratable output), and ThoughtWorks' Technology Radar entry all diagnose the bottleneck correctly — intent as the source of truth — but implement the spec in markdown. Farley's critique, supported by Colin Eberhardt's "Cody's Law" (code is a formal language you can reason about, test, and prove; markdown specifications lack that formality), is that a prose specification is a prompt with a longer word count: nothing fails when the agent violates it, so the developer is back to reading code and hoping. Gojko Adzic found Spec Kit's markdown spec lacked detail, with the real specification ending up in the unit and integration tests; Birgitta Böckeler reported agents frequently failing to follow the prose instructions despite templates, prompts, workflows, and checklists.

## Trade-offs

- **Speed vs. confidence.** Generation velocity without matching verification velocity adds no shippable value: Beck's 80%-equals-0% arithmetic. Unverified output is a liability, not an asset.
- **Prose vs. executable specifications.** Prose specs are cheaper to write but unenforceable — they degrade into prompts. Executable specs are enforceable oracles but require the discipline and skill of writing behavior-level tests, which is a genuine human capability that does not disappear with AI (see [[human-expertise-necessary-for-ai-automation]]).
- **Where human effort goes.** Since test-writing cannot be delegated to the agent after the fact, human labor shifts from writing code to writing and maintaining specifications — a reallocation, not an elimination, of skilled work.
- **Reading vs. verifying.** Replacing code review with automated verification ([[verification-instead-of-code-review]]) trades the reviewer's broad judgment for a narrow but scalable oracle: the constraints catch what they were designed to catch, and nothing else.
- **Step size.** The abundance of generated code tempts large batches, which bury meaningful changes in noise; small, test-framed steps remain valuable even when the agent executes them.
- **Tool maturity.** The 2025 spec-driven tools stop one step short of the executable ideal, so adopting them means accepting the gap between the stated spec and the enforced spec — with the real specification silently migrating into the test suite anyway.

## See also

- [[acceptance-test-driven-development]]
- [[ai-coding-industry-convergence-on-atdd]]
- [[claude-code]]
- [[executable-specification]]
- [[gherkin]]
- [[human-expertise-necessary-for-ai-automation]]
- [[mutation-testing]]
- [[verification-instead-of-code-review]]