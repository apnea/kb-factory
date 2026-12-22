---
source: ../corpus/The Industry Is Catching Up The Only Way to Generate AI Code That Works.md
source_type: article
source_hash: sha256:7e0bbbfa5f02b655406bd67c22153c717724a8dceaa84af6b12d5b0d32ebc4b4
context_hash: a14c8f9fab6f58bb
compiled_at: 2026-12-22T09:15:01Z
chunk_count: 1
---

## Key Claims
- The AI-coding industry is converging on acceptance test-driven development (ATDD): humans specify intent as executable, behavior-level specifications; the agent gets freedom over how, none over what.
- Bob Martin, Adam Tornhill, Sean Grove (OpenAI), Kent Beck, Emily Bache, and Anthropic's Claude Code guidance all independently reach similar conclusions: the specification is the program.
- AI changes the economics of producing code but worsens the three hard problems of programming: precise specification, verification, and small-step progress. Verification is the bottleneck, not generation speed (e.g., Yegge's 12,000 lines/day is beyond human review capacity).
- Tests generated from code after the fact can only confirm existing behavior; intent must come from humans in a form that measures the result.
- 2025 spec-driven tools (GitHub Spec Kit, Amazon Kiro, Tessl, ThoughtWorks radar) diagnose correctly but implement specs in prose, which lacks formality (Cody's Law) and cannot fail when violated — a prose spec is just a longer prompt.
- Executable specifications (behavior-driven development) collapse spec writing and validation into one artifact that runs against the real system and fails until behavior exists; specs must use problem-domain language, not implementation details.
- The what/how separation is exactly the contract an AI agent needs; development remains human-owned translation (wish → story → example → executable spec) with the agent taking the final step.

## Methodology
- Survey of statements and practices from recognized practitioners (Martin, Tornhill, Grove, Beck, Bache, Adzic, Böckeler, Eberhardt, Fowler, Cooper) and vendor tools (Spec Kit, Kiro, Tessl).
- Advocacy of Farley's four-layer test architecture: domain-language test cases, a domain-specific language, protocol drivers (UI/API), and the system under test — specification on top, technical coupling at the bottom.
- Red-green workflow per scenario: write the spec, watch it fail (proof it can catch errors), let the agent make it pass, review, commit.

## Results
- LMAX (2007) demonstrated this approach at scale, running tens of thousands of executable specifications against every commit.
- Conclusion: spec-driven development is ATDD without the executable part; executable specs, not markdown, are the only way to generate AI code that works.
- Practical rules: keep specs out of the agent's reach (agents delete failing tests), treat acceptance-test changes as human-approved contract changes, work in small steps, pair acceptance testing with mutation testing, require human authorship/approval of tests.
- Farley packaged the approach as an ATDD skill for AI coding agents.

## Concepts
acceptance test-driven development (ATDD), executable specification, specification by example, behavior-driven development (BDD), spec-driven development, fitness function, Cody's Law, stochastic degradation, cognitive debt, mutation testing, Gherkin, red-green-refactor, domain-specific language, protocol drivers, four-layer test architecture, separation of what from how, waterfall in a trench coat, vibe coding, small steps, domain language, Specification by Example, Spec Kit, Kiro, Tessl