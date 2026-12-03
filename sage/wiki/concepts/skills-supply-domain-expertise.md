---
concept: skills-supply-domain-expertise
entity_type: claim
aliases: ["domain expertise as the missing ingredient", "skills fill the domain expertise gap"]
sources: ["Anthropic's Engineers Stopped Building AI Agents (Here's What They Build Instead).md"]
confidence: medium
created_at: 2026-12-02T18:50:34Z
---

# Supplying Domain Expertise Through Skills

## Definition

**Skills supply domain expertise** is the principle that large language model (LLM) agents do not reliably acquire specialist knowledge through autonomous reasoning alone. Instead, domain expertise must be explicitly *supplied* to the model as curated, packaged instructions — called **skills** — that are loaded into the model's context when a task requires them.

The concept captures a philosophical shift in AI engineering described in Anthropic's writing and reflected in commentary such as "Anthropic's Engineers Stopped Building AI Agents (Here's What They Build Instead)": rather than building fully autonomous agents expected to figure out domain problems on their own, engineers build systems in which human experts encode their procedural knowledge as reusable artifacts, and the model follows those procedures. The expertise lives in the context, not in the model's weights or in open-ended reasoning.

## How it works

The mechanism rests on three components: packaged expertise, selective loading, and agentic execution.

1. **Packaged expertise.** A skill is typically a directory containing a `SKILL.md` file — a markdown document with lightweight metadata (name, description) and a body containing step-by-step instructions, conventions, edge cases, and pointers to bundled resources such as scripts, templates, or reference files. Writing a skill resembles onboarding a capable new employee: the author assumes general competence (no need to explain basics) and focuses on the specifics of *how this domain does things*.

2. **Progressive disclosure.** Loading every skill into context would be prohibitively expensive and degrading to performance. Instead, systems use a tiered loading scheme:
   - At session start, only skill **names and descriptions** (a few dozen tokens each) are visible to the model.
   - When the model judges a task matches a description, it loads the **full skill body** into context.
   - Only if the instructions call for it does the model read **bundled files or execute bundled scripts**, which may themselves access external systems.
   
   This keeps token usage proportional to actual need and is a core example of context engineering.

3. **Agentic execution.** Once a skill is loaded, the model follows it in an agent loop — reading instructions, invoking tools or scripts, checking outputs, and iterating until the procedure completes. The model contributes general reasoning, instruction-following, and flexibility in the face of variation; the skill contributes the domain's hard-won specifics (formatting rules, compliance constraints, tool quirks, ordering of operations).

The division of labor is deliberate: models are strong at *following well-specified procedures* and adapting them, but weak at *rediscovering* expertise from first principles. Skills close that gap by turning expert knowledge into a context artifact rather than something the model must infer.

## Variants

- **Claude Skills / Agent Skills (Anthropic).** The canonical implementation: filesystem-based skills with `SKILL.md` files, used in Claude Code, the Claude API, and claude.ai, and published as an open format with a public repository of examples.
- **System-prompt expertise.** The precursor approach — embedding domain instructions directly in a long system prompt. Works for a single narrow domain but does not scale across many domains.
- **Retrieval-augmented generation (RAG).** Supplies domain *knowledge* (facts, documents) retrieved on demand, but generally lacks the procedural, step-by-step structure of a skill.
- **Fine-tuning.** Bakes domain behavior into model weights; an alternative channel for expertise that trades editability and transparency for deeper integration.
- **Hard-coded workflows.** Deterministic pipelines (chained LLM calls, code) that encode the procedure in software rather than in model-readable instructions; maximum reliability, minimum flexibility.
- **Skills combined with scripts and APIs.** Hybrid skills whose markdown body orchestrates executable code, effectively letting authors inject reliable computation into an otherwise generative process.
- **Community and enterprise skill libraries.** Organizations maintain internal collections of skills as a shared, versioned knowledge asset — analogous to internal documentation, but machine-consumable.

## Trade-offs

- **Curation cost.** Skills do not write themselves. Domain experts and engineers must invest sustained effort in authoring, testing, and maintaining them; this is the price of the reliability gains.
- **Coverage and combinatorics.** Expertise is long-tailed. A skill library only helps where skills exist; unanticipated domains fall back on the model's untutored reasoning, which is exactly what the approach aims to avoid.
- **Retrieval dependency.** Progressive disclosure only works if the model correctly recognizes when a skill is relevant. Poorly written descriptions cause skills to be missed (or loaded unnecessarily), so description quality is a first-class engineering concern.
- **Staleness.** Skills can drift out of date as tools, APIs, and conventions change. Unlike weights, they are cheap to update — but only if someone notices and does it.
- **Instruction-following is probabilistic.** Skills are advisory to the model, not enforced. For steps that *must* execute exactly, deterministic code or guardrails are a better fit; skills suit procedures requiring judgment.
- **Not a capability multiplier.** A skill organizes and delivers knowledge; it does not grant new capabilities beyond what the underlying model and available tools support.
- **Prompt-based vs. fine-tuned expertise.** Skills are inspectable, editable, and immediately deployable, but consume context tokens and rely on the model's adherence. Fine-tuning is invisible and costly to iterate, but persists across sessions.

## See also

- AI Agents
- Context Engineering
- Progressive Disclosure
- [[agent-skills]]
- SKILL.md
- Model Context Protocol
- [[claude-code]]
- Retrieval-Augmented Generation
- Fine-tuning
- Anthropic