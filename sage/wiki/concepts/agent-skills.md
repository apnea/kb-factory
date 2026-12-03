---
concept: agent-skills
entity_type: concept
aliases: ["skills"]
sources: ["../corpus/Anthropic's Engineers Stopped Building AI Agents (Here's What They Build Instead).md"]
confidence: medium
created_at: 2026-12-02T18:19:35Z
---

# Agent Skills

## Definition

Agent Skills are modular packages of domain expertise that extend a general-purpose AI agent. Introduced by Anthropic in October (a little over a year before the source video), a skill is — in Anthropic engineer Barry Jean's words (as heard) — "essentially just a folder": a directory whose key file is a `skill.md` markdown file (see [[skill-md-file]]) plus optional supporting resources. The core insight behind skills is that the general agent underneath, such as claude-code|Claude Code, is more universal than Anthropic's engineers expected; what it was missing was domain expertise, and that is exactly what skills supply. Rather than building a new agent for every task, users equip one agent with many skills.

Skills have since become an open standard (see [[agent-skills-open-standard]]), led by Anthropic and adopted by more than 70 platforms, and have evolved from their origin as written standard operating procedures (SOPs) into a much broader tool.

## How it works

### Anatomy of a skill

A skill lives in a folder (see [[skill-folder-structure]]) whose key file is `skill.md`, a markdown file whose header carries the skill's **name** and **description**. The description matters most: it is what Claude matches the user's request against (see [[skill-description-matching]]) to decide whether to open that "toolbox" at all. The rest of the folder holds the steps for the job in plain English, plus optional examples, templates, or custom software specific to that skill.

### The three-layer stack

Anthropic visualizes the architecture in three layers, which the video's speaker Jay compares to a computer (see [[agent-stack-computer-analogy]]):

1. **The model** — the chip.
2. **The agent harness** — the operating system: plain-English system prompts Anthropic pre-injects whenever you use Claude Code, plus your own context such as CLAUDE.md files and the agent's memory.
3. **The skills** — the apps plugged in on top.

You do not buy a new computer for each new capability; you install an app. Practically, "don't make many agents" means you do not need many workspace folders in Claude Code's sidebar, each with separate CLAUDE.md and memory files. Jay keeps a single workspace folder ("Robo", now holding roughly 600,000 files) and "skill maxes" that one agent instead of retraining fresh workspaces.

### Levels of skill creation

The source video walks through six levels of using agent skills; the available material covers levels zero through three:

- **Level 0 — writing a skill yourself.** The one level Jay never recommends; skip straight to level one.
- **Level 1 — Claude writes the skill.** Use Skill Creator, the free skill bundled with Claude Code and listed out of the box in the Claude app, which applies Anthropic's best practices. Jay recommends telling Claude to use it by default for every new skill. Example: a consultancy could request a skill that turns call notes or transcripts into a one-page proposal, seeded with your best past proposals so it learns your layout and tone.
- **Level 2 — do the job once, then skillify it.** Jay's recommended approach for most people: tell Claude you will do the task together once, have it watch every correction you make (correct it like an intern), and at the end have the session converted into a skill using Skill Creator, pulling the steps and corrections straight from the chat. Each repeat run with new edge cases refines the skill further — Jay's own `animate` skill for video animations is continuously refined this way for consistent results across videos.
- **Level 3 — visual tasks.** Covers tasks where showing beats telling, using the Claude desktop app. (The source text is truncated at this point, so the details of level three — beginning with a click in the desktop app — and any higher levels are not captured.)

## Variants

- **Open-standard skills.** More than 70 platforms — including ChatGPT, Cursor, and GitHub Copilot — adopted the same skill format, so a skill built for Claude can work in other tools. See [[agent-skills-open-standard]].
- **Skill Creator.** A meta-skill (a skill for authoring skills) bundled with Claude Code and listed by default in the Claude app; the recommended tool for generating skills with Anthropic's best practices.
- **Skills as SOPs vs. skills as broader tools.** Skills originated as standard operating procedures — lists of steps for an agent to follow — but have outgrown that narrow role into a broader tool.
- **The alternative: agent fleets.** The competing pattern is a fleet of many specialized agents. See [[general-agent-over-agent-fleet]]. Anthropic's team once believed in many agents too, until they observed that one general agent such as [[claude-code]] could already do work across several fields.

## Trade-offs

- **Fewer agents, better skills vs. a fleet.** Managing many agents is compared to managing 100 employees instead of a small core team of A-plus people. Hundreds of half-trained agents lose to fewer agents loaded with excellent skills.
- **Description quality is critical.** Because the agent decides whether to invoke a skill by matching the request against the skill's description, a weak description means the skill is never opened.
- **Skills are not write-once.** They need refinement through repeat runs with new edge cases; the "do the job once, then skillify" workflow (level 2) makes this iteration cheap but does not eliminate it.
- **Hand-writing is discouraged.** Level 0 (writing skills yourself) is explicitly not recommended; generation via Skill Creator with Anthropic's best practices is preferred.
- **Portability as a hedge.** Because skills are an open standard adopted across 70+ platforms, the investment pays dividends even if you switch providers.
- **Context management.** A single long-lived workspace accumulates enormous context (e.g., ~600,000 files in Jay's Robo workspace), which is the trade for not fragmenting memory and CLAUDE.md files across many workspaces.

## See also

- [[agent-skills-open-standard]]
- [[agent-stack-computer-analogy]]
- [[claude-code]]
- [[general-agent-over-agent-fleet]]
- [[skill-description-matching]]
- [[skill-folder-structure]]
- [[skill-md-file]]