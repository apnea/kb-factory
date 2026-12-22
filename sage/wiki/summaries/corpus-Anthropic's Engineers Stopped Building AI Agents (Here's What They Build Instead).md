---
source: ../corpus/Anthropic's Engineers Stopped Building AI Agents (Here's What They Build Instead).md
source_type: article
source_hash: sha256:443e517e354ffd2d9daf360d414e344b70a6786c07c2bd8f19a906166b01baca
context_hash: a14c8f9fab6f58bb
compiled_at: 2026-12-22T09:14:52Z
chunk_count: 1
---

## Key Claims

- Anthropic's engineers found that one general agent (e.g., Claude Code) can handle work across multiple fields, so building a separate agent per task is unnecessary; the missing ingredient is domain expertise, which skills supply.
- A small number of agents loaded with excellent skills outperforms a large fleet of poorly configured agents (the "100 employees vs. a small A-team" analogy).
- Skills are structurally just folders with a skill.md file; the description in the header is what the model matches requests against to decide whether to load the skill.
- Skills have become an open standard adopted by more than 70 platforms (including ChatGPT, Cursor, and GitHub Copilot), so skills are portable across tools and providers.
- Skills have evolved beyond SOPs (step lists) into shortcuts (databases, links), artifact templates, and even one-line definitions.
- Overly detailed, accumulated instructions can degrade newer, smarter models — a phenomenon called "hobbling"; the Claude Code team cut its system prompt by 80% for this reason.

## Methodology

- Analogical framing: the AI stack compared to a computer — model = chip, agent = operating system, skills = apps.
- A six-level framework for using skills, from writing skills manually (discouraged) to occasionally using no skills at all.
- Practical techniques: having Claude write skills via the bundled Skill Creator; "skillify" — performing a task once with Claude while it records corrections, then converting the session into a skill; recording screen walkthroughs for visual/browser tasks; iterative refinement with new edge cases; letting Claude recommend marketplace skills.
- Advice from Anthropic practitioners (Barry Jean, Boris Journey) is cited as evidence for claims about general-agent universality and instruction overload.

## Results

- Anthropic adopted the "fewer agents, better skills" approach internally; one general agent proved capable across domains.
- Jay maintains a single workspace ("Robo," ~600,000 files) with one "skill-maxed" agent instead of multiple workspaces.
- Skills became an open standard with 70+ platform adoptions and a marketplace of partner skills (Notion, Figma, Atlassian), plus community directories such as skills.sh (Vercel).
- Periodic skill-free runs (deleting Claude.mds, skills, hooks every six months) let newer models demonstrate capabilities that stale instructions were suppressing; the Claude Code system prompt was cut 80% accordingly.
- Definition skills (e.g., Jay's wildcard skill, BadPoka's GrillMe) produce outcomes beyond explicit instructions, such as novel animation styles.

## Concepts

AI agent, agent harness, skills, skill.md, Skill Creator, SOP (standard operating procedure), open standard, skillify, recording a skill, database skills, artifact skills, definition skills, skills marketplace, skills.sh, cross-compatibility, system prompt, Claude Code, Claude.md, memory, hobbling, instruction overload, bell-curve pattern (start simple → add complexity → simplify), A-team analogy