---
concept: skill-description-matching
entity_type: claim
aliases: ["description-driven skill invocation", "skill header description drives selection"]
sources: ["../corpus/Anthropic's Engineers Stopped Building AI Agents (Here's What They Build Instead).md"]
confidence: medium
created_at: 2026-12-02T18:20:18Z
---

# Skill Description Matching

## Definition

Skill description matching is the selection mechanism by which an AI agent decides whether to invoke a particular skill: the agent compares the user's request against the **description** field in the header of the skill's [[skill-md-file]], and only "opens the toolbox" — loading the skill's full contents — if the description matches. Because the description is essentially the only part of a skill that is visible to the agent before invocation, it acts as the routing signal that determines whether a skill is used at all. As Anthropic engineer Barry (in the source talk) puts it, that description "matters most."

## How it works

Skills are, in Barry's words, "essentially just folders" (see [[skill-folder-structure]]). The key file is `skill.md`, a markdown file whose header carries the skill's **name** and **description**. The rest of the folder holds the steps for the job in plain English, plus optional examples, templates, or custom software specific to that skill.

The matching flow works as follows:

1. **Metadata exposure.** The agent — for example [[claude-code]] — is exposed to the name and description of each installed skill, but not the full folder contents. This is a progressive-disclosure design: descriptions are cheap to keep in context; full skill bodies are not.
2. **Request comparison.** When the user issues a request, the model judges whether that request is covered by any skill's description. In Claude Code this judgment is made by the model itself within the agent harness, rather than by a separate hardcoded router.
3. **Conditional loading.** If a description matches, the agent opens the skill folder, reads the steps and bundled resources, and follows them. If no description matches, the skill stays dormant — no matter how good its contents are.
4. **Execution and refinement.** Subsequent runs with new edge cases can be folded back into the skill, sharpening both the steps and (implicitly) the description's coverage.

This sits within Anthropic's three-layer visualization (see [[agent-stack-computer-analogy]]): the model is the chip, the agent harness (pre-injected plain-English system prompts, `Claude.md` files, and agent memory) is the operating system, and skills are the apps. Description matching is how the "operating system" decides which "app" to launch — the direct analogue of not buying a new computer for every new capability.

The practical consequence for authoring: descriptions must be written in the terms a user would actually use when making a request, since a description that doesn't anticipate real phrasing will never trigger. This is why the source strongly recommends having Claude write skills via **Skill Creator** — the free skill bundled with Claude Code and listed out of the box in the Claude app — which applies Anthropic's best practices, rather than writing skills by hand (the discouraged "level zero").

## Variants

- **Claude Code native matching.** The model, prompted by the harness, compares incoming requests against the frontmatter descriptions of installed skills in-context. The source does not specify the exact retrieval internals (e.g., whether all descriptions are always in context or pre-filtered), so implement details may vary by version.
- **Open-standard implementations.** Since skills became an open standard led by Anthropic and adopted by more than 70 platforms — including ChatGPT, Cursor, and GitHub Copilot (see [[agent-skills-open-standard]]) — the same `skill.md` format can be matched by each platform's own logic. The standard guarantees portability of the description format, not a single shared matching algorithm.
- **Explicit invocation.** A user can bypass matching by naming a skill directly — e.g., telling Claude to use Skill Creator by default for every new skill. This is deterministic where description matching is probabilistic.
- **Per-task agent routing (the predecessor pattern).** Before skills, the alternative to description matching was building a separate agent per task. Anthropic's engineers moved away from this after finding the general agent underneath was more universal than expected — the shift captured in [[general-agent-over-agent-fleet]].

## Trade-offs

- **The description is the gate.** A mediocre description silently disables an excellent skill: the agent never opens the toolbox, so the quality of the steps, templates, and scripts inside is irrelevant. This asymmetry is why description quality dominates skill authoring.
- **Narrow vs. broad descriptions.** Too narrow, and legitimate requests go unmatched; too broad, and the skill loads in situations where it shouldn't, consuming context and misdirecting behavior. Finding the right coverage is an iterative act.
- **Matching is probabilistic.** Because the model performs the judgment, there is no deterministic trigger guarantee. Edge cases surface over repeat runs, which is why the "do the job once, then skillify it" workflow (correcting Claude like an intern, then extracting steps and corrections from the chat) is recommended — each run refines the skill.
- **Context cost at scale.** Every installed skill contributes at least its description to the routing surface. With hundreds of skills, descriptions compete for attention, which reinforces the "fewer agents, better skills" philosophy: one skill-maxed general agent (the source speaker keeps a single workspace, "Robo", holding about 600,000 files) beats a fleet of hundreds of half-trained agents with separate workspaces, `Claude.md` files, and memories.
- **Portability dividend.** Because the description format is shared across 70+ platforms, a well-written description pays off even if you switch providers — the matching investment transfers.
- **Skill-writing is itself a skill.** Hand-writing descriptions (level zero) is the one approach the source never recommends; delegating to Skill Creator with Anthropic's best practices yields descriptions more likely to match real request phrasing.

## See also

- [[agent-skills]]
- [[agent-skills-open-standard]]
- [[agent-stack-computer-analogy]]
- [[claude-code]]
- [[general-agent-over-agent-fleet]]
- [[skill-folder-structure]]
- [[skill-md-file]]