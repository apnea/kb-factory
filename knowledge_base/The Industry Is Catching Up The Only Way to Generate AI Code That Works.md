# The Industry Is Catching Up: The Only Way to Generate AI Code That Works
# https://www.youtube.com/watch?v=EkH_uoybj8k
# ingested 2026-12-02 via summarize + opencode

Dave Farley, host of the Modern Software Engineering channel, argues that the AI-coding industry is catching up to the approach he has taught for twenty years: acceptance test-driven development, in which humans state intent as executable, behavior-level specifications and the agent gets total freedom over how but none over what. He surveys the practitioners and vendors reaching that conclusion independently, argues that markdown-based spec tools stop one step short, and closes with practical rules for AI-assisted programming.

## A Converging Consensus

Bob Martin no longer reads the code his agents write, surrounding them instead with extreme constraints: unit tests, Gherkin tests, QA procedures, quality metrics, and mutation testing. Adam Tornhill (as heard: Adan Thornhill), after 25 years of test-driven development, has dropped fine-grained red-green-refactor for agent work but kept one rule, driving every change through a failing test; his tests, like Farley's, moved up to specifications of end-to-end behavior. Sean Grove (as heard: Shawn Grove) of OpenAI told the AI Engineer World's Fair, *"Make the specification executable. Feed the spec to the model and test against the spec."* Kent Beck calls TDD a superpower with agents, Emily Bache (as heard: Emily Bays) says all the tests together form the specification whoever wrote each kind, and Anthropic's Claude Code guidance says not to ship what you cannot verify. For all of them, as for Farley, the specification is the program.

## Verification Is the Bottleneck

Programming has always faced three hard problems: specify precisely what you want, verify that you got it, and make progress in small steps. AI changes the economics of one activity, producing code, and makes those three worse. Prompts are vaguer than programs and open to misinterpretation, models change more than they were asked to, and a thousand lines a minute tempt steps so big that important changes drown in noise. Steve Yegge reports producing 12,000 lines of code a day with agents, more than any human can review meaningfully. The real question is not how fast code can be generated but how fast we can know it does the right things. Dan Luu (as heard: Dan Lu), writing about running agents at scale, observes *"Anything that's not well tested gets stochastically degraded."* Beck adds that 80% of a payroll system in one prompt is the same thing as 0%. Asking the agent to write the tests afterward fails, because a test generated from code can only confirm what the code already does; intent must come from us, in a form that measures the result.

## Spec Tools Diagnose Right, Implement in Prose

In 2025 spec-driven development became fashionable. GitHub released Spec Kit declaring intent the source of truth, Amazon built Kiro (as heard: Keiro) around structured acceptance criteria, Tessl (as heard: Tessa) proposes maintaining the spec rather than the code, with code as a regeneratable output, and ThoughtWorks put the idea on its Technology Radar. Farley accepts the diagnosis but notes the specs are prose. Gojko Adzic, author of Specification by Example, found Spec Kit's markdown spec lacked tons of detail, with the real spec ending up in unit and integration tests. Birgitta Böckeler, working with three such tools at ThoughtWorks, reported agents frequently failing to follow all the instructions despite templates, prompts, workflows, and checklists. Colin Eberhardt of Scott Logic named the gap with Cody's Law (as heard): code is a formal language you can reason about, test, and prove, while markdown specifications lack that formality. A prose specification is a prompt with a longer word count; nothing fails when the agent violates it, so you are back to reading code and hoping.

## Executable Specifications

Writing for O'Reilly, Marcus (as heard) spotted the way out: behavior-driven development done well collapses spec writing and spec validation into the same artifact, so the spec cannot drift from the code because the moment it does, the build breaks. An executable specification is an example of the system doing something useful, written in the language of the problem domain, that runs against the real system and fails until the behavior exists: given a customer with a book in their basket, when they apply the discount code, then the basket total is reduced by 10%. It mentions no HTTP, buttons, database tables, or class names, because a specification that describes the solution is a design and breaks when something finds a better one. Any implementation passing all its executable specifications is valid.

To run such examples Farley builds tests in four layers: test cases in the problem domain's language, a domain-specific language below them, protocol drivers that talk to the real system through its UI or API, and the system under test. Specification lives at the top, technical coupling at the bottom, so swapping frameworks or languages leaves the spec holding. He built a system this way at LMAX in 2007, running tens of thousands of specifications against every commit. What is new is who benefits: the separation of what from how is precisely the contract an agent needs, with the spec as its fitness function. Development remains a translation from vague wish to user story to concrete example to executable specification to working software; the agent takes the last step and the human owns the first three.

## Practical Rules

Write the spec before the agent starts, one scenario at a time, watch it fail, then let the agent make it pass: red is the proof the specification can catch a wrong answer. Keep the spec out of the agent's reach. Beck is struggling to stop agents deleting tests to make them pass and Bache reports the same habit, so treat every change to acceptance tests as a contract change a human must approve. Martin's agent swarm has a dedicated specifier role, which Farley would rather see human or at least human-signed. Work in small steps, one scenario, red, green, review, commit, because small steps reveal where you are wrong while it is still cheap; a 3,000-line answer to a vague brief is one very large step, and review at that scale cannot tell a good step from a stumble.

## Objections Answered

Waterfall in a trench coat is a fair charge against an up-front markdown spec, not ATDD: one scenario is a few lines, written, red, green, then the next, an iteration finer-grained than most teams manage and the only practical way to build large complex systems. Böckeler worried that small work packages seem counter to spec-driven development; in ATDD they are the whole idea. Bache's survey of TDD practitioners found most read the code and worry about cognitive debt when they stop, while Martin does not read it at all; Farley sits between, since the executable spec makes reading code a choice taken when risks warrant rather than an obligation on every line. Bad acceptance tests can be slow, brittle, and assertion-light, as Martin Fowler warns, and UI-coupled tests break on UI change; hence the four-layer separation, and pairing acceptance testing with mutation testing as Martin and Fowler recommend, since a surviving mutant marks a hole in the specification. Ian Cooper's point that AI-written tests are not TDD is why a human must write, own, or approve the acceptance tests; the agent can draft ten, but nothing counts until a person who understands the problem says it does.

Spec-driven development, Farley concludes, is acceptance test-driven development with the executable part left out. The four-layer model, the problem-domain language, red before green, and the separation of what from how were tested at scale and written down years ago for controlling systems that change underneath us; that is exactly what an AI programming assistant needs. He has packaged the material as an ATDD skill for AI coding agents. Vibe coding is not the best we can do and neither is a markdown spec; the spec must be executable.

## People and Artifacts Referenced

- Dave Farley: Modern Software Engineering channel; ATDD skill for AI coding agents.
- Adam Tornhill: practice of driving agent changes through failing end-to-end tests.
- Bob Martin: agent swarm with a dedicated specifier role; constraint practices (unit, Gherkin, and mutation testing).
- Sean Grove: OpenAI; AI Engineer World's Fair talk on executable specifications.
- Kent Beck: commentary on TDD with agents, the payroll example, agents deleting tests.
- Emily Bache: survey of TDD practitioners working with agents.
- Steve Yegge: account of producing 12,000 lines a day with agents.
- Dan Luu: writing on running agents at scale (danluu.com).
- Gojko Adzic: book Specification by Example.
- Birgitta Böckeler: ThoughtWorks; report on three spec-driven development tools.
- Colin Eberhardt: Scott Logic; the Cody's Law argument.
- Marcus (as heard): O'Reilly article on behavior-driven development.
- Martin Fowler: critique of assertion-light acceptance tests; recommendation to pair acceptance and mutation testing.
- Ian Cooper: argument that agent-written tests are not TDD.
