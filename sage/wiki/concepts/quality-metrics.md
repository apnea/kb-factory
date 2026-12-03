---
concept: quality-metrics
entity_type: concept
aliases: []
sources: ["The Industry Is Catching Up The Only Way to Generate AI Code That Works.md"]
confidence: medium
created_at: 2026-12-02T18:51:57Z
---

# Quality Metrics

## Definition

Quality metrics are quantifiable, machine-verifiable signals used to determine whether software — especially ai-coding-industry-convergence-on-atdd|AI-generated code — actually works. In the context of AI-assisted development, they shift the evaluation of "quality" away from subjective human judgment (code review, intuition, "looks right") and toward objective measures derived from executable-specification|executable specifications: acceptance test pass rates, mutation scores, and verifiable cycle states. The core insight is that an AI agent cannot be trusted to self-assess — it will confidently report success regardless of actual behavior — so quality must be expressed as a measurable, automatable property that both humans and agents can check independently of anyone's claim.

This distinguishes quality metrics from mere observables: a metric is only useful if it is cheap to compute, deterministic, and adversarially hard to fake.

## How it works

Quality metrics in AI-era development rest on a pipeline of escalating verification strength:

1. **Executable specification as the metric substrate.** Acceptance criteria are agreed *before* code is generated, typically written in [[gherkin]] (Given/When/Then) and automated into a runnable suite. This is the practice of [[acceptance-test-driven-development]]. The suite is the ground truth: code either satisfies the specification or it does not. Because the criteria exist prior to implementation, they cannot be retrofitted to whatever the code happens to do.

2. **Pass rate as the primary (first-order) metric.** The most basic quality metric is the fraction of acceptance tests that pass. Because the tests encode business behavior rather than implementation detail, a green suite is a meaningful claim about *functionality*, not just syntax or style. It is cheap, fast, and binary — which makes it suitable for tight feedback loops.

3. **Cycle-state metrics.** The [[red-green-refactor]] discipline produces discrete, verifiable states: red (a failing test proves the behavior is genuinely missing), green (a minimal implementation makes it pass), and refactor (structure improves with the suite staying green). Each transition is itself a checkable quality event — the refactor step is only "safe" because the metric (pass rate) is invariant across it.

4. **Mutation testing to grade the metric itself.** A passing suite can still be weak: tests may assert too little. [[mutation-testing]] deliberately injects defects (mutants) into the code — flipping operators, changing constants, removing calls — and measures how many are caught (killed). The *mutation score*, the percentage of mutants killed, is a second-order quality metric: it measures the quality of the tests that produce the first-order metric. A high pass rate combined with a high mutation score is a strong signal; a high pass rate with a low mutation score means the suite would happily accept broken code.

5. **Metrics as agent constraints.** In an [[agent-constraint-environment]], quality metrics serve as gates or reward signals for AI agents. The agent is not trusted to declare success; it is only released when the acceptance suite is green (and optionally, when the mutation score clears a threshold). Metrics become the contract between agent and supervisor — a protocol neither party can talk its way around.

6. **Static and procedural supplements.** Lint rules, complexity thresholds, and CI build status add cheap signals, while formal [[qa-procedures]] wrap the automated metrics in human checkpoints for release decisions. The automated metrics answer "does it behave as specified?"; the human procedures answer "is this the right specification, and is it safe to ship?"

The industry trend captured in the [[ai-coding-industry-convergence-on-atdd]] observation is that teams are converging on acceptance-test-derived metrics precisely because humans cannot review AI-generated code at the pace it is produced. When generation is fast and cheap, verification must become the bottleneck — and the only scalable form of verification is one that runs without a human in the loop.

## Variants

- **Acceptance test pass rate** — the fraction of executable acceptance scenarios that succeed; the baseline metric of ATDD.
- **Mutation score (kill rate)** — the fraction of injected mutants detected by the test suite; measures test-suite strength. Survived mutants pinpoint specific assertions that are too weak.
- **Code coverage** (line, branch, path) — a cheap but weak proxy; coverage only proves code was *executed*, not that its behavior was *checked*.
- **Scenario coverage** — the proportion of specified [[gherkin]] behaviors exercised, particularly across edge cases and negative paths; measures the specification's completeness rather than the code's.
- **Static analysis metrics** — lint violation counts, cyclomatic complexity, duplication ratio; useful hygiene signals but behavior-blind.
- **Refactor invariance** — the property that pass rate remains green across a refactor step; a boolean metric of behavioral preservation.
- **Test flake rate** — the frequency of non-deterministic failures; a meta-metric that indicates how much to trust the pass-rate signal itself.
- **Defect escape rate** — in traditional [[qa-procedures]], the ratio of bugs found post-release versus pre-release; the human-era ancestor of the automated metrics above.

## Trade-offs

- **Goodhart's law / gaming.** Any metric that becomes a target can be gamed. An AI agent optimizing for pass rate may write trivially-satisfiable tests, delete failing cases, or overfit the implementation to the specific suite. Mutation scores partially counter this, but are themselves more expensive to game *and* to run.
- **Coverage is necessary but not sufficient.** 100% line coverage can coexist with a suite that would accept gravely broken behavior. Coverage tells you what ran, not what was verified.
- **Cost of verification strength.** Mutation testing requires many compilation-and-test cycles per mutant, making it computationally expensive — a real constraint when it must run inside an [[agent-constraint-environment]] with tight feedback loops. Practical systems often sample mutants or reserve deep verification for critical modules.
- **Metrics only measure the specified.** An executable specification verifies the behaviors it encodes. Unstated requirements, non-functional properties (performance, security, usability), and unimagined edge cases remain invisible to the metric. The quality of the metric is capped by the quality of the specification — the tests are only as honest as the people (or agents) who wrote them.
- **Brittleness and flakiness.** Flaky or non-deterministic tests corrupt the pass-rate signal: a metric that intermittently fails for environmental reasons destroys the trust both humans and agents place in it, and can trap an agent in futile fix-retry loops.
- **Maintenance burden.** As requirements evolve, specifications must be updated in lockstep, or the metric drifts from the actual definition of "works." A stale green suite is worse than no suite, because it lends false confidence.
- **Threshold-setting is judgment in disguise.** Choosing "good enough" cutoffs (80% pass rate? 70% mutation score?) reintroduces human judgment at a distance; the objectivity of the metric does not extend to the choice of threshold.

These trade-offs are manageable, and that is the point: the convergence documented in [[ai-coding-industry-convergence-on-atdd]] rests on the observation that metric-based verification of AI code scales, whereas trust-based or review-based assessment does not.

## See also

- [[acceptance-test-driven-development]]
- [[agent-constraint-environment]]
- [[ai-coding-industry-convergence-on-atdd]]
- [[executable-specification]]
- [[gherkin]]
- [[mutation-testing]]
- [[qa-procedures]]
- [[red-green-refactor]]