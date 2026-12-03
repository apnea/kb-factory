---
concept: claude-code
entity_type: concept
aliases: []
sources: ["../corpus/Anthropic's Engineers Stopped Building AI Agents (Here's What They Build Instead).md"]
confidence: medium
created_at: 2026-12-02T18:19:42Z
---

# Claude Code

## Definition

Claude Code is Anthropic's general-purpose agent — a harness that wraps the Claude model so it can carry out real work (notably software engineering and other multi-step tasks) rather than merely answer prompts. In the mental model Anthropic's engineers use — the [[agent-stack-computer-analogy]] — the AI model is the chip, the agent is the operating system built on top of it, and skills are the apps installed on that system. Claude Code is that operating system: it supplies the pre-injected instructions, user context, memory, and pluggable skill library that turn a raw model into a working agent.

Its significance to Anthropic's engineering philosophy is that it is *one* agent rather than many. Anthropic's team initially believed in building many specialized agents, but found that a single general agent such as Claude Code can already do work across several fields — the missing ingredient was domain expertise, which is exactly what [[agent-skills]] supply. This underpins the [[general-agent-over-agent-fleet]] argument: fewer agents loaded with excellent skills beat a fleet of hundreds of half-trained ones, just as you do not buy a new computer for each new capability but install an app instead.

Claude Code also carries a distinctive engineering stance: Anthropic's official Claude Code guidance says **do not ship what you cannot verify**. In Dave Farley's survey of practitioners, this places Claude Code alongside Bob Martin, Kent Beck, Sean Grove, and others in the [[ai-coding-industry-convergence-on-atdd]] — the converging consensus that agentic code generation must be governed by verifiable, behavior-level specifications rather than trust in generated code. Humans supply the intent as executable checks; the agent gets freedom over implementation.

## How it works

Claude Code is organized as three layers:

1. **The model** — the Claude AI model itself, the "chip" of the stack.
2. **The agent harness** — a set of plain-English system prompts that Anthropic pre-injects whenever Claude Code runs, combined with the user's own context: `Claude.md` files (project-level instructions) and the agent's accumulated memory.
3. **Skills** — the domain-expertise "apps" the agent plugs into.

Key mechanics:

- **Skills are folders.** The key file is `skill.md`, a markdown file whose header carries the skill's name and description. The rest of the folder holds the job's steps in plain English, plus optional examples, templates, or custom software specific to that skill.
- **The description is the trigger.** The `skill.md` description is what Claude matches the user's request against to decide whether to open that "toolbox" at all — making it the most important part of a skill. A poorly written description means the skill is never invoked no matter how good its contents.
- **Workspaces.** Claude Code's sidebar supports multiple workspace folders, each with its own `Claude.md` and memory files. The recommended pattern is the opposite of sprawling: keep a single workspace and "skill-max" that one agent. Practitioner Jay maintains one workspace, "Robo," holding roughly 600,000 files, rather than retraining fresh workspaces per task. A concrete skill workflow: a consultancy can ask for a skill that turns call notes or transcripts into a one-page proposal, including best past proposals so it learns the desired layout and tone.
- **Skill Creator.** Claude Code ships with a free, bundled skill called Skill Creator, listed out of the box in the Claude app, which applies Anthropic's best practices when generating new skills — the recommended default path for authoring them.
- **Verification-first operation.** Because agents can produce code far faster than humans can review it (Steve Yegge reports ~12,000 lines a day), Claude Code's "don't ship what you can't verify" guidance makes verification, not generation, the bottleneck. In practice this means driving Claude Code with an [[executable-specification]] or acceptance tests: tests written *before* or independently of the code, since a test generated from existing code can only confirm what the code already does. This is the working method of [[acceptance-test-driven-development]], with [[gherkin]]-style scenarios as one common specification format.

Because skills became an open standard (launched October 2025 per the video's timeline) adopted by more than 70 platforms, skills built for Claude Code in this format can also run in other tools.

## Variants

- **Claude Code vs. the Claude desktop app.** Skill creation and management differ by surface: the Claude desktop app exposes bundled skills like Skill Creator in its interface and supports visually demonstrating tasks (useful where "showing beats telling"), while Claude Code serves as the general agent harness for hands-on work.
- **Single-agent vs. multi-agent configurations.** A user can maintain many workspace folders, each with separate `Claude.md` and memory — effectively many agents — or one workspace with a large skill library. The single-general-agent pattern is the one Anthropic's engineers converged on.
- **Cross-platform harnesses.** The skills format Claude Code uses is an open standard shared by ChatGPT, Cursor, GitHub Copilot, and 70+ other platforms (see [[agent-skills-open-standard]]), meaning the "apps" layer is portable even if the harness changes.
- **Operating regimes.** Claude Code can be run free-form (prompt and hope) or constrained, in the style Bob Martin describes: surrounding the agent with unit tests, [[gherkin]] acceptance tests, QA procedures, quality metrics, and mutation testing, so its output is checked rather than read. Anthropic's own guidance pushes toward the constrained regime.
- **Skill authoring levels.** The practitioner-known levels of using agent skills: level zero, writing a skill yourself (the one never recommended); level one, having Claude write skills with Anthropic's best practices via Skill Creator; level two, "do-the-job-once then skillify" — tell Claude you will do the task together once, have it watch every correction you make like an intern, then ask it to pull the steps and corrections straight from the chat into a skill using Skill Creator, refining with each repeat run and new edge cases; and level three, visual/teaching-based approaches in the desktop app for tasks where showing beats telling.

## Trade-offs

- **One agent to manage instead of many.** Operating many agents is likened to managing 100 employees instead of a small core team of A-plus people: duplicated instructions, memories, and maintenance. A single skill-maxed agent concentrates investment, though its workspace can grow very large (Jay's ~600,000 files), putting weight on the harness's memory and context handling.
- **The general agent lacks domain expertise by itself.** Claude Code's generality means it can act across fields, but only performs domain work well once skills inject the missing expertise. Without them, output quality reverts to generic.
- **Skill quality gates everything.** Since Claude decides whether to invoke a skill by matching the request against the skill's description, a poorly written description means the toolbox never opens — and a thin body of steps means it opens but underperforms. Skills need repeated refinement with new edge cases (Jay's animation skill is continuously refined this way for consistent results across videos).
- **Speed amplifies the verification problem.** Claude Code's generation rate outstrips human review capacity, and its own guidance forbids shipping unverifiable output — so effective throughput is capped by the tests and specifications a human can write, not by the model. Dan Luu's observation that anything not well tested gets "stochastically degraded" applies directly to unverified Claude Code output.
- **Prose instructions are not enforceable.** Skills and `Claude.md` instructions are markdown, not formal checks: nothing fails when the agent violates them, so skills alone inject expertise but cannot *guarantee* correctness. Executable acceptance tests remain the enforcement layer — the same gap Farley identifies in markdown-based spec tools.
- **Vendor lock-in is reduced, not eliminated.** Because the skills format is an open standard, skill-building effort pays dividends even if the user switches to another provider's harness — but the agent layer itself (system prompts, memory, `Claude.md` conventions) remains Anthropic-specific.
- **SOP origins can be a constraint.** Skills outgrew their origin as written standard-operating-procedure lists, but users who still treat them as static SOPs rather than broader, evolving tools underuse them.

## See also

- [[acceptance-test-driven-development]]
- [[agent-skills]]
- [[agent-skills-open-standard]]
- [[agent-stack-computer-analogy]]
- [[ai-coding-industry-convergence-on-atdd]]
- [[executable-specification]]
- [[general-agent-over-agent-fleet]]
- [[gherkin]]