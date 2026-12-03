---
source: ../corpus/Anthropic's Engineers Stopped Building AI Agents (Here's What They Build Instead).md
source_type: article
source_hash: sha256:443e517e354ffd2d9daf360d414e344b70a6786c07c2bd8f19a906166b01baca
context_hash: 4ca1a0d304e9ba82
compiled_at: 2026-12-02T18:13:37Z
chunk_count: 1
---

## Key claims

- Anthropic's engineers stopped building a separate agent for every task after discovering that one general agent (e.g., Claude Code) is more universal than expected; the missing ingredient is domain expertise, which skills supply. Fewer agents loaded with excellent skills outperform a fleet of hundreds of half-trained agents.
- Speaker Jay (as heard) compares the stack to a computer: the model is the chip, the agent is the operating system, and skills are the apps — you install apps rather than buying a new computer for each capability. Managing many agents is likened to managing 100 employees instead of a small core team of top performers.
- Skills are essentially folders. The key file is skill.md, a markdown file whose header carries the skill's name and description; the description matters most because it is what Claude matches requests against to decide whether to use the skill. The rest of the folder contains plain-English steps plus optional examples, templates, or custom software.
- Skills launched in October, slightly over a year before the video, evolved from written SOPs into a much broader tool, and became an open standard adopted by more than 70 platforms, including ChatGPT, Cursor, and GitHub Copilot.
- Anthropic visualizes three layers: the model at the core, an agent harness of plain-English system prompts Anthropic pre-injects (plus user context such as Claude.md files and memory), and the skills layer plugged in on top.
- Detailed instructions that skills accumulate over time can degrade output from newer, smarter models (referred to as Fable and Opus 5.5, as heard); Anthropic engineer Boris Journey (as heard) calls this "hobbling" and recommends periodically deleting Claude.mds, skills, and hooks (every six months) to test what the model does unassisted. An SOP built on old assumptions about model capability can hold a newer model back.
- The pattern follows a bell curve: start simple, pile on knowledge, then realize much of the complexity was unnecessary. The Claude Code team cut its own system prompt by 80 percent because instructions written for older models did not apply to current models' intelligence.

## Methodology

- The video presents a six-level framework for using agent skills:
  - **Level 0:** Writing a skill yourself — never recommended.
  - **Level 1:** Having Claude write skills using Skill Creator, the free skill bundled with Claude Code and listed out of the box in the Claude app; Jay recommends using it by default for every new skill (example: turning call notes or transcripts into a one-page proposal seeded with past proposals for layout and tone).
  - **Level 2 (recommended for most people):** Do the job once, then "skillify" — perform the task with Claude, have it watch every correction, then extract the steps and corrections from the chat into a skill via Skill Creator. Repeated runs with new edge cases refine the skill (e.g., Jay's animate skill for video animations).
  - **Level 3:** Record a skill for visual tasks — in the Claude desktop app, record the task while narrating it as when training a new hire; Claude reviews the recording and audio and proposes a skill (e.g., teaching Claude to log into a non-MCP-enabled supplier website and drive the browser).
  - **Level 4:** Skills need not be steps — database skills (links to per-customer purchase history, communications, lifetime value), artifact skills (bundling brand colors, fonts, layouts to generate on-brand PDF guides), and definition skills (single-word definitions, e.g., Jay's slash wildcard skill; BadPoka's GrillMe skill, which interviews the user about a plan one question at a time). A skill can range from a library to a single sentence.
  - **Level 5:** Use skills others built — Anthropic's marketplace with partner skills from Notion, Figma, and Atlassian; skills.sh from the Vercel team, which ranks skills by installs; hand the directory to Claude for recommendations; verify sources, have the agent check before installing, and personalize external skills.
  - **Level 6:** Run Claude with no skills at all — compare a task run once with the skill and once without; Jay's wildcard definition skill deliberately lets the model propose animation styles beyond the agreed set.
- Jay operates a single workspace folder in Claude Code ("Robo," ~600,000 files) and "skill maxes" that one agent rather than maintaining multiple workspaces with separate Claude.mds and memory files.

## Results

- The skill format became an open standard adopted by 70+ platforms, making skills portable across tools (e.g., skills built for Codex or Cursor usually work in Claude), so investment in skills survives provider switches.
- One general agent plus skills was found sufficient to cover work across several fields, eliminating the need for many workspace folders and specialized agents.
- Anthropic's Claude Code team reduced its system prompt by 80 percent after finding older instructions hobbled current models.
- Jay's workflow produces consistent results across videos (animate skill), generates on-brand PDFs automatically (artifact skill), and lets the model surprise him with new animation styles via the wildcard definition skill.
- Skills expanded beyond procedural SOPs into database shortcuts, artifact generators, and single-sentence definitions.

## Concepts

Agent skills, skill.md, open standard, Skill Creator, agent harness, Claude.md, workspace folder, general agent, skillify, record a skill, database skill, artifact skill, definition skill, skills marketplace, partner skills, skills.sh, hobbling, SOP, system prompt reduction, bell-curve complexity pattern, cross-compatibility, Claude Code, Claude desktop app, MCP-enabled sites, Fable, Opus 5.5