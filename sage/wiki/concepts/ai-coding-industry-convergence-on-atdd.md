---
concept: ai-coding-industry-convergence-on-atdd
entity_type: claim
aliases: []
sources: ["The Industry Is Catching Up The Only Way to Generate AI Code That Works.md"]
confidence: medium
created_at: 2026-12-02T18:51:06Z
---

# AI Coding Industry Convergence on ATDD

## Definition

The **AI coding industry convergence on ATDD** is the pattern, documented around 2025–2026, in which practitioners, vendors, and thought leaders in AI-assisted software development have independently arrived at [[acceptance-test-driven-development]] as the core discipline for making AI-generated code trustworthy. The name comes from Dave Farley's talk "The Industry Is Catching Up," which frames the trend as the industry finally arriving at the approach he has taught for twenty years: humans state intent as executable, behavior-level specifications, and the AI agent gets total freedom over *how* to implement but none over *what* the result must do.

As a claim, it asserts that with AI code generation the specification — not the code — becomes the primary artifact of programming. Humans author executable-specification|executable specifications (acceptance tests) that express desired behavior; agents produce implementation code that is judged solely against those specifications. In Farley's words, "the specification is the program." It is called a *convergence* because the participants — TDD veterans like Bob Martin, Adam Tornhill, Kent Beck, and Emily Bache, AI vendors like OpenAI and Anthropic, and practitioners running agents at scale like Dan Luu — reached the same conclusion independently rather than following a single shared methodology.

## How it works

**Division of labor: what vs. how.** The human retains responsibility for precisely specifying intended behavior; the agent retains responsibility for implementation (see [[what-how-separation]]). This inverts the traditional review relationship: instead of humans reading generated code, they verify behavior against tests that encode intent.

**Verification as the bottleneck.** Programming has always faced three hard problems: specify precisely what you want, verify that you got it, and make progress in small steps. AI changes the economics of *producing* code while making all three problems worse: prompts are vaguer than programs and open to misinterpretation, models change more than they were asked to, and thousands of generated lines per minute tempt steps so large that important changes drown in noise. Steve Yegge reports roughly 12,000 lines of agent code per day — more than any human can review meaningfully. The real question is not how fast code can be generated but how fast we can know it does the right things.

**Tests must precede code, not follow it.** Asking an agent to write tests after producing code fails, because a test generated from code can only confirm what the code already does. Intent must come from humans, in a form that measures the result. Kent Beck's formulation makes the scale problem vivid: "80% of a payroll system in one prompt is the same thing as 0%."

**Evidence of convergence.** Farley surveys independent arrivals at the same conclusion:

- **Bob Martin** no longer reads the code his agents write, instead surrounding them with extreme constraints: unit-testing|unit tests, gherkin|Gherkin acceptance tests, QA procedures, quality metrics, and [[mutation-testing]].
- **Adam Tornhill**, after 25 years of TDD, dropped fine-grained [[red-green-refactor]] for agent work but kept the single rule of driving every change through a failing test — with tests moved up to specifications of end-to-end behavior.
- **Sean Grove** (OpenAI), at the AI Engineer World's Fair: "Make the specification executable. Feed the spec to the model and test against the spec."
- **Kent Beck** calls TDD a superpower when working with agents.
- **Emily Bache** holds that all the tests together form the specification, whoever wrote each kind.
- **Anthropic's Claude Code guidance** says not to ship what you cannot verify.
- **Dan Luu**, writing about running agents at scale: "Anything that's not well tested gets stochastically degraded."

**Guarding test quality.** Because passing tests can still be weak or vacuous, the converging practitioners add [[mutation-testing]] and other quality metrics to the constraint set, so the specification itself is checked for rigor rather than merely executed.

## Variants

**Executable-specification ATDD (Farley's lineage).** The original form: behavior-level acceptance tests, often [[gherkin]]-based, written by humans before implementation, serving as both specification and automated verification.

**Constraint-saturated agent environments (Martin's variant).** The agent operates inside a cage of unit tests, acceptance tests, QA procedures, metrics, and mutation testing; the human never inspects the code directly (see [[verification-instead-of-code-review]]). What matters is that the constraints fail loudly, not that a person reads the output.

**Fail-first, coarse-grained (Tornhill's variant).** Classic [[red-green-refactor]] at unit granularity is abandoned as too fine-grained for agent work; only the failing-test-first rule survives, applied at the end-to-end behavior level.

**Vendor guidance (Beck, Grove, Bache, Anthropic, Luu).** Not a personal workflow but converging public advice: write the specification first, make it executable, and treat verification as the shipping gate. Beck frames TDD itself as the agent-era superpower; Grove instructs developers to make the spec executable and test the model against it; Bache treats the entire test suite as the specification regardless of who wrote which test; Anthropic's Claude Code guidance warns against shipping anything unverifiable; Luu reports that untested code degrades stochastically under continuous agent modification.

## Trade-offs

**Specification authoring becomes the bottleneck.** The hard problem shifts from producing code to stating intent precisely. Vague prompts inherit the ambiguity of natural language; if the specification is loose, the pipeline amplifies rather than removes error. Writing good executable-specification|executable specifications is a scarce skill that AI does not supply.

**Test quality becomes the failure mode.** Passing tests can be vacuous, and an agent may satisfy the letter of a weak specification. [[mutation-testing]] and quality metrics mitigate this but add tooling cost, runtime overhead, and their own maintenance burden.

**Loss of fine-grained feedback.** Tornhill's abandonment of unit-level [[red-green-refactor]] trades away the design pressure and tight localization that [[unit-testing]] traditionally provided. End-to-end behavior tests are slower, coarser, and localize failures less precisely, which matters when an agent's change breaks something subtle.

**Step size must be enforced by discipline, not tools.** Because agents can emit thousands of lines per minute, the small-steps virtue of TDD no longer comes for free; oversized steps risk drowning important changes in noise (Beck's "80% of a payroll system" problem).

**Skill and trust shift.** In Martin's variant humans stop reading code entirely, so trust rests wholly on the constraint cage — any gap in the constraints passes silently. Code-review skills atrophy while specification-writing skills become the valued expertise.

**The claim is observational, not settled.** The convergence is evidenced by talks, blog posts, and vendor guidance rather than controlled studies; it is a pattern of independent arrivals, not a shared standard, and its durability across model generations and organization types remains unproven.

## See also

- [[acceptance-test-driven-development]]
- [[executable-specification]]
- [[gherkin]]
- [[mutation-testing]]
- [[red-green-refactor]]
- [[unit-testing]]
- [[verification-instead-of-code-review]]
- [[what-how-separation]]