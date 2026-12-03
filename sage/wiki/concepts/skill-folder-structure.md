---
concept: skill-folder-structure
entity_type: concept
aliases: ["plain-English steps with examples and templates", "skill package", "skills are essentially folders"]
sources: ["../corpus/Anthropic's Engineers Stopped Building AI Agents (Here's What They Build Instead).md"]
confidence: medium
created_at: 2026-12-02T18:20:05Z
---

# Skill Folder Structure

## Definition

The **skill folder structure** is the on-disk layout of an agent-skills|agent skill: a plain directory containing one mandatory file, `skill.md`, alongside optional supporting resources. As Anthropic engineer Barry (name as heard in the source) puts it, skills are "essentially just folders." A skill folder bundles everything an agent needs to perform a specific job — instructions written in plain English, plus optional examples, templates, or custom software — in a format that requires no code, no fine-tuning, and no new agent to install.

The structure is deliberately simple: a folder with a markdown file at its heart, and whatever job-specific assets the task calls for around it. Because the format is folder-based and file-based, it is trivially portable, copyable, and versionable — qualities that later enabled it to become an agent-skills-open-standard|open standard adopted by more than 70 platforms.

## How it works

### The core file: skill.md

Every skill folder's key file is skill-md-file|`skill.md`, a markdown file whose **header carries the skill's name and description**. These two fields serve distinct purposes:

- **Name** — the identifier for the skill.
- **Description** — the routing signal. This field matters most: it is what Claude matches the user's request against to decide whether to open the "toolbox" at all. If the description doesn't clearly describe when the skill applies, the skill will never be invoked, no matter how good its instructions are. This matching mechanism is covered in [[skill-description-matching]].

### The body: plain-English steps

The remainder of `skill.md` holds the steps for the job written in plain English. Skills originated as SOPs (standard operating procedures) — lists of steps for an agent to follow — and this instructional core remains the backbone of the structure. No programming language is required; the model reads and executes natural-language instructions.

### Optional payload: examples, templates, and custom software

Beyond `skill.md`, the rest of the folder may hold:

- **Examples** — sample outputs or worked cases the skill should imitate. For instance, a consultancy's proposal skill can include the firm's best past proposals so it learns the house layout and tone.
- **Templates** — reusable document or output skeletons.
- **Custom software** — scripts or purpose-built tools specific to that skill, which the agent can invoke when the task demands more than prose instructions.

### Where the folder sits in the stack

The skill folder operates at the third layer of Anthropic's agent-stack-computer-analogy|computer analogy for the agent stack:

1. **The model** (the chip)
2. **The agent harness** (the operating system) — plain-English system prompts Anthropic pre-injects when using claude-code|Claude Code, plus the user's own context such as `Claude.md` files and agent memory
3. **Skills** (the apps) — folders the agent plugs into as needed

Installing a skill is like installing an app: you do not buy a new computer for each new capability. This is also why "don't make many agents" means avoiding many workspace folders, each with separate `Claude.md`s and memory files — one general agent (see [[general-agent-over-agent-fleet]]) can be "skill-maxed" with many skill folders instead.

### Creation and refinement paths

In practice, skill folders are typically created or evolved through:

- **Skill Creator** — a free skill bundled with Claude Code and listed out of the box in the Claude app; it writes new skills following Anthropic's best practices.
- **Skillification** — doing a job once alongside the agent, letting it observe every correction, then asking it to turn the session into a skill via Skill Creator, pulling steps and corrections directly from the chat. Repeat runs with new edge cases keep refining the folder's contents (e.g., a continuously-polished animation skill used across many videos).
- Hand-writing a skill folder from scratch (level zero) is the one approach practitioners explicitly advise against, since Skill Creator encodes best practices a human author will miss.

## Variants

- **SOP-style skill folders** — the original form: a folder whose `skill.md` is essentially a list of steps for the agent to follow. Skills have since outgrown this narrow role.
- **Template-and-example folders** — folders enriched with reference material (e.g., past proposals for tone and layout matching), moving beyond pure instructions.
- **Software-carrying skill folders** — folders that bundle custom scripts or tools the agent can run, extending the skill from guidance into executable capability.
- **Visual skills** — variants built for tasks where showing beats telling, created through the Claude desktop app.
- **Cross-platform skill folders** — the same folder structure works unmodified across more than 70 adopting platforms (including ChatGPT, Cursor, and GitHub Copilot), since the format became an open standard led by Anthropic. A skill folder built for Claude works in other tools and pays dividends even if the provider changes.

## Trade-offs

- **The description is the gate.** The structure's simplicity concentrates enormous weight on the `skill.md` header: a vague or poorly worded description means the agent never opens the folder, because matching happens against that text alone. Effort invested in the instructions is wasted if the description fails at routing.
- **Plain English over precision.** Natural-language steps require no code, which lowers the authoring barrier, but the agent must interpret the prose — consistent, refined instructions (as with iterative skillification) are needed for consistent results.
- **One agent, many folders — not many agents.** The folder structure enables the "fewer agents, better skills" posture: managing many agents is compared to managing 100 employees instead of a small core team of A-plus people. The trade is that a single skill-maxed workspace can grow very large (one practitioner's workspace holds roughly 600,000 files), putting the organizational burden on skill folder hygiene rather than agent sprawl.
- **Portability vs. lock-in risk.** Because the folder format is an open standard, skills survive provider switches — a deliberate hedge — but only for the portion of the payload that stays within the standard.
- **Hand-authoring is discouraged.** Writing the folder by hand skips Anthropic's encoded best practices; Skill Creator-mediated creation is the recommended default.

## See also

- [[agent-skills]]
- [[agent-skills-open-standard]]
- [[agent-stack-computer-analogy]]
- [[claude-code]]
- [[general-agent-over-agent-fleet]]
- [[skill-description-matching]]
- [[skill-md-file]]