---
concept: agent-stack-computer-analogy
entity_type: claim
aliases: ["model is the chip, agent is the operating system, skills are the apps", "skills as apps you install rather than buying a new computer"]
sources: ["../corpus/Anthropic's Engineers Stopped Building AI Agents (Here's What They Build Instead).md"]
confidence: high
created_at: 2026-12-02T18:20:01Z
---

# Agent Stack Computer Analogy

## Definition

The Agent Stack Computer Analogy is a conceptual framework, popularized in Jay's breakdown of Anthropic's engineering philosophy, that maps the layers of an AI agent system onto the layers of a personal computer:

- **The chip / CPU** → the underlying AI model (e.g., Claude)
- **The operating system** → the agent harness that wraps the model (e.g., Claude Code)
- **The installed apps** → the agent skills layered on top

The analogy's central claim: just as you do not buy a new computer for every new capability but instead install an app, you should not build a new agent for every task but instead load skills onto one general agent. It is the core rhetorical device behind the argument that fewer agents equipped with excellent skills beat a fleet of hundreds of half-trained ones.

## How it works

The analogy rests on Anthropic's three-layer visualization of the agent stack:

**Layer 1 — The model (the chip).** The AI model provides raw general-purpose capability. Anthropic's engineers found this generality more universal than expected: one general agent, such as Claude Code, can already do work across several fields. What the raw model lacks is domain expertise — which is exactly what the upper layers supply.

**Layer 2 — The agent harness (the operating system).** The harness is a set of plain-English system prompts Anthropic pre-injects whenever you use Claude Code, plus your own context such as `CLAUDE.md` files and the agent's memory. Like an OS, it manages the model's resources — routing context, maintaining state, and presenting a consistent working environment.

**Layer 3 — The skills (the apps).** Skills are folders whose key file is [[skill-md-file]], a markdown file whose header carries the skill's name and description. That description is what Claude matches your request against to decide whether to "open the app" at all (see [[skill-description-matching]]). The rest of the folder holds the job's steps in plain English, plus optional examples, templates, or custom software specific to that skill (see [[skill-folder-structure]]).

The practical consequence of "don't make many agents" is workspace consolidation. You do not need many workspace folders in Claude Code's sidebar, each with separate `CLAUDE.md` files and memory stores. Jay, for example, keeps a single workspace folder (called Robo, holding roughly 600,000 files) and "skill maxes" that one agent rather than retraining fresh workspaces — the equivalent of keeping one well-tuned computer and installing new software on it.

The analogy also explains Anthropic's internal shift. Engineer Barry Jean (as heard) notes the team once believed in many agents, until they observed that the general agent underneath was sufficient across domains — the missing piece was expertise, supplied by the skill layer rather than by new "machines."

## Variants

- **Anthropic's three-layer diagram** — the canonical version: model → agent harness → skills, used in Anthropic's official materials on skills.
- **The employee-management analogy** — a parallel framing used in the same talk: managing many agents is like managing 100 employees instead of a small core team of A-plus people. It conveys the same conclusion through an organizational rather than a computational lens.
- **The agent-fleet architecture** — the alternative the analogy argues against: many specialized agents, each with its own workspace, context files, and memory. See [[general-agent-over-agent-fleet]] for the comparison.
- **The open-standard extension** — since skills became an open standard adopted by more than 70 platforms (including ChatGPT, Cursor, and GitHub Copilot), the analogy gains a cross-platform dimension: a "skill app" built for one "computer" runs on other machines that share the format, paying dividends even if you switch providers. See [[agent-skills-open-standard]].
- **SOP-origins framing** — skills began as written standard operating procedures (lists of steps for an agent to follow) before evolving into a broader tool; this history slightly stretches the "app" metaphor, since modern skills can bundle executable software, not just instructions.

## Trade-offs

**Strengths of the analogy:**
- Offers immediate conceptual clarity for newcomers: model = hardware, harness = OS, skills = software.
- Justifies durable investment in skills — they are the portability layer that survives model or provider changes under the open standard.
- Encourages memory consolidation: one workspace with deep accumulated context (Jay's ~600,000-file Robo folder) instead of fragmented agent-specific memories.

**Limitations and considerations:**
- **Skills are prose, not binaries.** Unlike compiled apps, skills are plain-English instructions plus optional assets; their "execution" depends entirely on the model's ability to interpret them.
- **Routing is fragile.** The "app store" only opens if the skill's description matches the request, so a poorly written description renders a skill invisible regardless of its quality.
- **Layer boundaries blur.** User context (`CLAUDE.md`, memory) sits in the harness layer even though it often encodes domain expertise — the same thing skills provide — making the OS/apps split less clean than in a real computer.
- **Single point of dependency.** One general agent concentrates capability in one model and one workspace; the analogy downplays that a weaker chip still limits everything above it.
- **Maintenance shifts, not disappears.** Fewer agents means fewer `CLAUDE.md` files to maintain, but skills require continuous refinement — Jay's animate skill is repeatedly re-run with new edge cases to keep results consistent across videos.

## See also

- [[agent-skills]]
- [[agent-skills-open-standard]]
- [[claude-code]]
- [[general-agent-over-agent-fleet]]
- [[skill-description-matching]]
- [[skill-folder-structure]]
- [[skill-md-file]]