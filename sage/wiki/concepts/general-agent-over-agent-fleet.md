---
concept: general-agent-over-agent-fleet
entity_type: claim
aliases: ["fewer agents with better skills", "managing agents like a small core team vs 100 employees", "one general agent beats a fleet of specialized agents"]
sources: ["../corpus/Anthropic's Engineers Stopped Building AI Agents (Here's What They Build Instead).md"]
confidence: medium
created_at: 2026-12-02T18:19:46Z
---

# General Agent Over Agent Fleet

## Definition

**General Agent Over Agent Fleet** is an architectural claim about how to build AI agent systems, articulated by engineers at Anthropic: instead of deploying many specialized agents, run a *single* general-purpose agent — such as [[claude-code]] — as the universal execution layer for all tasks, and supply domain expertise externally through [[agent-skills]]. The core observation is that the general agent underlying tools like Claude Code turned out to be more universal than its builders expected; the missing ingredient for each new domain was never a new agent — it was domain expertise, which is exactly what skills supply. The position is popularly summarized as "fewer agents loaded with excellent skills beat a fleet of hundreds of half-trained ones," and is also rendered as "one agent over many agents" or the "single general agent" approach. Notably, Anthropic's team (per engineer Barry Jean, as heard in the source) initially believed in the many-agents approach themselves, until they observed that one general agent could already do work across several fields.

## How it works

The philosophy rests on the [[agent-stack-computer-analogy]] — the "model-as-chip, agent-as-OS, skills-as-apps" metaphor:

- **The chip** is the underlying AI model.
- **The operating system** harnessing it is the agent (e.g., Claude Code).
- **The apps** installed on top are skills.

Just as you do not buy a new computer for each new capability — you install an app — you do not build a new agent for each new task; you add a skill. Managing many agents is likened to managing 100 employees instead of a small core team of A-plus people.

Anthropic visualizes the resulting architecture as three layers:

1. **The model** at the core.
2. **The agent harness** — the set of plain-English system prompts Anthropic pre-injects whenever Claude Code runs, plus the user's own context such as `CLAUDE.md` files and the agent's memory.
3. **The skills layer** — the modular, on-demand domain expertise the agent plugs into.

Mechanically, a skill is simply a folder following the standard [[skill-folder-structure]]. Its key file is `skill.md` ([[skill-md-file]]), a markdown file whose header carries the skill's name and description. The description matters most: it is what Claude matches the user's request against to decide whether to open that "toolbox" at all — the mechanism described in [[skill-description-matching]]. The rest of the folder contains the steps for the job in plain English, plus optional examples, templates, or custom software specific to the skill. Because triggering depends entirely on the description, skill authorship is a matching problem as much as a documentation problem.

Practically, "don't make many agents" means avoiding many separate workspace folders in Claude Code's sidebar, each with its own `CLAUDE.md` and memory files. One practitioner in the source keeps a single workspace folder (called "Robo", holding roughly 600,000 files) and "skill-maxes" that one agent rather than retraining fresh workspaces.

The philosophy is operationalized through a six-level progression for creating skills (the source details levels zero through three):

- **Level 0** — writing a skill by hand yourself; explicitly *not* recommended.
- **Level 1** — having Claude write the skill using Anthropic's best practices via **Skill Creator**, a free skill bundled with Claude Code and listed out of the box in the Claude app. Recommended to be used by default for every new skill. Example use case: a consultancy asking for a skill that turns call notes or transcripts into a one-page proposal, including past best proposals so it learns the firm's layout and tone.
- **Level 2** — the recommended default for most people: do the job once *with* Claude, instructing it to watch every correction you make (correcting it "