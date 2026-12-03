---
concept: agent-skills-open-standard
entity_type: claim
aliases: ["portable skills", "skills open standard"]
sources: ["../corpus/Anthropic's Engineers Stopped Building AI Agents (Here's What They Build Instead).md"]
confidence: high
created_at: 2026-12-02T14:32:32Z
---

# Agent Skills Open Standard

## Definition

The **Agent Skills Open Standard** is an open specification for packaging domain expertise for AI agents, pioneered by Anthropic with its skills feature launched in October 2025. Rather than building a new, specialized agent for every task, the standard lets any general-purpose agent load modular "skills" — folder-based bundles of instructions, examples, templates, and optional scripts — that teach it how to perform a specific job. Because the format is open, a skill written for one platform can run on any other that implements the standard. As of the source material, more than 70 platforms — including ChatGPT, Cursor, and GitHub Copilot — have adopted the same format, meaning skills are portable across vendors and continue to pay dividends even if a user switches providers.

The standard emerged from a shift in Anthropic's own engineering philosophy: the general agent underneath (e.g., [[claude-code]]) proved more universal than expected, and what it lacked was not reasoning or tooling but domain expertise — precisely what skills supply.

## How it works

### Structure of a skill

A skill is, in the words of Anthropic engineer Barry Jean, "essentially just a folder." Its key component is the [[skill-md-file]] — a markdown file whose frontmatter header carries the skill's **name** and **description**. The description is the most important field: it is what the model matches the user's request against to decide whether to load (open) the skill at all. The body of the folder contains:

- Step-by-step instructions for the job, written in plain English
- Optional examples and templates
- Optional custom software (scripts) specific to the skill

### The three-layer stack

Anthropic visualizes agent capabilities in three layers, analogous to a computer:

1. **Model (the chip)** — the underlying AI model.
2. **Agent harness (the operating system)** — a set of plain-English system prompts Anthropic pre-injects whenever Claude Code runs, plus user-supplied context such as `Claude.md` files and the agent's memory.
3. **Skills (the apps)** — the pluggable packages installed on top.

The analogy carries the core design lesson: you do not buy a new computer for each new capability; you install an app. Consequently, "don't make many agents" means a user does not need many workspace folders in Claude Code's sidebar, each with separate `Claude.md` files and memory. A single workspace can be "skill-maxed" — one creator's single "Robo" workspace holds roughly 600,000 files and accumulates skills instead of fresh agents.

### Skill creation workflow

The recommended path is via **Skill Creator**, a free skill bundled with Claude Code and listed out of the box in the Claude app. Anthropic's recommended creation levels include:

- **Level 0 — write it yourself:** explicitly *not* recommended; skip to level 1.
- **Level 1 — Claude writes the skill:** ask Claude (using Skill Creator and Anthropic's best practices) to generate a skill from a description of the job, optionally supplying exemplar outputs (e.g., past proposals) so it learns the desired layout and tone.
- **Level 2 — do the job once, then skillify:** perform the task together with Claude once; have it watch every correction the user makes (treating Claude like an intern), then convert the session — including steps and corrections pulled directly from the chat — into a skill via Skill Creator. Repeated runs with new edge cases refine the skill further.
- **Level 3 and beyond — visual tasks:** for tasks where showing beats telling, skills can incorporate visual demonstration (e.g., via the Claude desktop app).

### Interoperability

Because over 70 platforms implement the same format, cross-platform portability is a first-class property: a skill built for Claude works in other tools (ChatGPT, Cursor, GitHub Copilot, and others). Anthropic leads the standard's development.

## Variants

- **SOP-style skills** — the original form: lists of steps (standard operating procedures) for an agent to follow.
- **Broader capability skills** — the format has evolved beyond SOPs into a general tool for packaging domain expertise, examples, templates, and bundled custom software.
- **Skill Creator** — a meta-skill bundled with Claude Code that generates other skills following Anthropic's best practices.
- **Platform implementations** — the same open format as adopted by 70+ platforms, including Anthropic's own Claude apps/Claude Code, OpenAI's ChatGPT, Cursor, and GitHub Copilot.
- **Continuously refined skills** — skills treated as living artifacts, iteratively improved through repeated real-world runs (e.g., a personal animation skill refined across many videos for consistent results).

## Trade-offs

- **Fleet management vs. skill management:** managing many agents is likened to managing 100 employees instead of a small core team of A-plus people. Fewer agents with excellent skills beat a fleet of hundreds of half-trained ones — but this concentrates quality in the skills themselves; a poorly described skill may never trigger, since the description gates whether the agent opens the "toolbox" at all.
- **Portability vs. platform depth:** the open standard's cross-vendor compatibility protects skill investment against provider switches, though the standard constrains what a skill can assume about its host harness.
- **One workspace, growing surface:** consolidating into a single skill-loaded agent avoids duplicated memory and context files, but the workspace can grow very large (hundreds of thousands of files), and skills need continuous refinement with new edge cases rather than being write-once.
- **Manual skill authoring:** hand-writing skills (level 0) is discouraged; quality comes from either AI-generated skills with best practices or from skillifying a supervised, corrected working session.

## See also

- [[agent-skills]]
- [[claude-code]]
- [[general-agent-over-agent-fleet]]
- [[skill-md-file]]