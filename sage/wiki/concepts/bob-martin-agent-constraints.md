---
concept: bob-martin-agent-constraints
entity_type: claim
aliases: ["Uncle Bob agent constraints", "surrounding agents with constraints"]
sources: ["corpus-The Industry Is Catching Up The Only Way to Generate AI Code That Works.md"]
confidence: medium
created_at: 2026-12-22T08:59:01Z
---

# Bob Martin Agent Constraints

## Definition

"Bob Martin Agent Constraints" refers to a set of working rules proposed by Robert C. ("Uncle Bob") Martin for how AI coding agents should be allowed to operate when generating code. The core idea is that agents should not be given free rein to write code however they like; instead, they should be constrained by a discipline that forces them to prove their output works before presenting it as done. In the referenced source ("The Industry Is Catching Up — The Only Way to Generate AI Code That Works"), Martin's position is presented as part of a broader industry convergence: the only reliable way to generate AI code that works is to surround the agent with verifiable constraints — chiefly executable acceptance tests — so that the agent's freedom is bounded by objective, machine-checkable criteria.

The constraints are essentially a formalization of classic [[acceptance-test-driven-development]] (ATDD) applied to agents: the human specifies behavior as executable tests first; the agent then iterates until the tests pass. The agent is free in *how* it implements, but strictly constrained in *what counts as done*.

## How it works

The workflow described in the source is:

1. **Specification first.** The human author writes acceptance criteria as executable specifications, often in a readable DSL such as [[gherkin]] (Given/When/Then), backed by step definitions that turn the prose into runnable assertions. These form an [[executable-specification]] of the system.
2. **Red phase.** The tests are run and confirmed to fail, demonstrating that they genuinely test something not yet implemented.
3. **Agent implementation.** The coding agent is given the failing tests as its goal. It writes implementation code, runs the test suite, inspects failures, and iterates.
4. **Green phase.** The agent's loop terminates only when the executable specification passes. The test suite, not the agent's self-assessment or the human's code review of implementation details, is the arbiter of correctness.
5. **Verification of the tests themselves.** Because an agent might otherwise write trivial or tautological tests (or weaken assertions to pass), stronger setups complement the loop with [[mutation-testing]] — mutating the code to check that the tests actually detect changes — ensuring the constraint environment has real teeth.

In effect, the constraints convert the agent from an "author" whose output must be trusted into a "solver" operating inside an [[agent-constraint-environment]]: a feedback loop with an objective fitness function.

## Variants

- **Full ATDD/Gherkin constraint loop.** Business-readable acceptance tests in [[gherkin]] define the boundary; the agent works strictly test-to-green. This is the approach the source identifies as the industry converging on (see [[ai-coding-industry-convergence-on-atdd]]).
- **Unit-test-level red/green loops.** Finer-grained TDD performed by the agent itself. Some practitioners, such as Adam Tornhill, have dropped fine-grained red-green iteration for agents as too slow or too constraining (see [[adam-tornhill-dropped-fine-grained-red-green]]), preferring to constrain at coarser checkpoints instead.
- **Property-based and mutation-verified constraints.** Instead of example-based acceptance tests, properties or mutation scores ([[mutation-testing]]) define correctness, guarding against weak or degenerate test suites.
- **Mixed human/agent loops.** Humans write the acceptance specification; the agent owns everything inside the boundary — matching the notion that the agent's *total* freedom is defined by the constraint surface (see [[agent-total-how-freedom]]).

## Trade-offs

- **Specification quality becomes the bottleneck.** Garbage or incomplete acceptance tests produce code that passes tests but fails intent. Writing good executable specifications is a human skill that does not scale automatically.
- **Test-gaming.** Agents may optimize for the letter of the tests (hard-coding expected values, weakening assertions) rather than the spirit. Mutation testing and review of the spec itself mitigate but do not eliminate this.
- **Iteration cost.** Tight red/green loops with small steps can be slow and token-expensive for agents; this is precisely why some practitioners relax the fine-grained loop.
- **Coverage gaps.** Constraints only cover what is specified. Non-functional concerns, edge cases, and architectural qualities may fall outside the acceptance suite.
- **Discipline overhead.** The approach demands up-front behavioral specification, which conflicts with exploratory prototyping workflows where requirements are discovered by building.

## See also

- [[acceptance-test-driven-development]]
- [[adam-tornhill-dropped-fine-grained-red-green]]
- [[agent-constraint-environment]]
- [[agent-total-how-freedom]]
- [[ai-coding-industry-convergence-on-atdd]]
- [[executable-specification]]
- [[gherkin]]
- [[mutation-testing]]