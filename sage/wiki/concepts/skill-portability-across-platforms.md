---
concept: skill-portability-across-platforms
entity_type: claim
aliases: ["skills as portable open standard"]
sources: ["Anthropic's Engineers Stopped Building AI Agents (Here's What They Build Instead).md"]
confidence: medium
created_at: 2026-12-22T09:06:28Z
---

# Skill Portability Across Platforms

## Definition

Skill portability across platforms is the practice of encoding agent capabilities as self-contained, platform-agnostic artifacts — written instructions, procedures, examples, and tool-use recipes — rather than as hard-coded logic bound to a specific framework, runtime, or orchestration system. Because a skill is essentially structured natural-language knowledge (often packaged with scripts or references), it can be loaded by any sufficiently capable model or agent harness without rewriting. Portability treats the skill, not the agent scaffold, as the durable unit of investment.

The concept gained prominence when Anthropic's engineering teams reported that they largely stopped building bespoke "AI agents" as software artifacts and instead invested in portable skills — see [[general-agent-over-agent-fleet]].

## How it works

A portable skill typically consists of:

1. **A natural-language specification** — instructions, decision rules, and edge-case handling written in prose or Markdown. Because modern models consume natural language directly, this specification requires no framework-specific compilation step.
2. **Optional executable helpers** — small scripts or tool definitions the agent can invoke, kept thin so they don't encode model-dependent reasoning.
3. **A loading convention** — metadata (name, description, trigger conditions) that lets any host platform decide when to surface the skill into the model's context.

Portability works because the reasoning itself is delegated to the model at runtime; the skill only supplies domain knowledge and procedure. As long as the target platform (a) supports arbitrary context injection and (b) exposes comparable tools, the same skill file produces similar behavior across runtimes. This also means skills evolve independently of scaffolding code: they can be versioned, diffed, and improved without redeploying an application — see [[skills-evolved-beyond-sops]].

Key engineering practices that preserve portability:

- **Avoid embedding orchestration logic** (loops, control flow, retries) inside the skill; let the host agent supply that.
- **Keep instructions model-agnostic** — describe *what* to do and *why*, not quirks of a particular model version, since stale model-specific instructions degrade as models improve ([[stale-instructions-hobble-newer-models]]).
- **Express expertise, not process trivia** — skills that capture genuine domain expertise port best, because expertise is stable while tooling churns ([[skills-supply-domain-expertise]]).

## Variants

- **Skills as context files** — plain Markdown documents loaded on demand (the pattern behind Claude's Agent Skills / SKILL.md convention).
- **Prompt-template libraries** — parameterized prompt snippets in a registry; portable but weaker at encoding multi-step procedures.
- **Tool/dependency manifests** — declarative lists of tools plus usage guidance; portable where tool APIs match.
- **Framework-specific plugins** — the opposite pole: capabilities bound to a framework's plugin API. Highly integrated, poorly portable.
- **Fleet-distributed skills** — shared skill repositories consumed by many agents simultaneously, in contrast to per-agent customization ([[general-agent-over-agent-fleet]]).

## Trade-offs

- **Least-common-denominator risk.** To remain portable, skills must avoid leveraging platform-specific features (hosted execution, proprietary retrieval), which can cap performance on any single platform.
- **Tool-interface drift.** Skills referencing concrete tool schemas break when the target platform exposes different tools; portability degrades to the degree that skills depend on external APIs.
- **Weaker guarantees.** Natural-language skills are interpreted, not executed — behavior varies across models and even model versions, so portable skills trade determinism for flexibility.
- **Testing complexity.** Validating a skill requires testing against multiple hosts and models, not just one runtime.
- **Maintenance discipline.** Portability requires periodically pruning instructions that no longer help (or actively hurt) newer models — practices like a [[periodic-skill-ablation-baseline]] keep skills from accumulating dead weight.

## See also

- [[general-agent-over-agent-fleet]]
- [[periodic-skill-ablation-baseline]]
- [[skills-evolved-beyond-sops]]
- [[skills-supply-domain-expertise]]
- [[stale-instructions-hobble-newer-models]]