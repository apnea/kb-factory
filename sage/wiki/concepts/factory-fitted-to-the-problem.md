---
concept: factory-fitted-to-the-problem
entity_type: claim
aliases: ["factory non-transferability", "problem-specific factory design"]
sources: ["../corpus/He Built An AI Software Factory From Scratch, Here's What He Learned.md"]
confidence: high
created_at: 2026-12-22T09:15:54Z
---

# Factory Fitted To The Problem

## Definition

**Factory fitted to the problem** is the principle that an [[ai-software-factory]] — the harness of skills, scripts, sensors, and feedback loops around LLM agents — should be designed and sized specifically for the problem at hand, rather than reused wholesale from previous work. Matt Wynne, describing his experience building [[dark-factory]] setups for software development, identifies building a factory fitted to a problem as a **new skill that engineers all need to learn**. A factory that worked well for one class of task may be the wrong size or shape for another.

## How it works

In Wynne's worked example, he built a factory from scratch for an RPG combat challenge. His existing factory had been sized for workpieces like a user story; the game problem was "the wrong size" for that machinery, so reuse would have been counterproductive. Instead, he started from only a few skill files and a shell script running a Ralph loop (an unattended agent loop that commits finished work).

The design process resembles TDD: declare the result you want before building the machinery, and encode "what good looks like" directly in the factory — for example, via acceptance tests (Wynne uses Cucumber and Gherkin) that serve as the specification the agents must satisfy. Because [[llm-unreliability]] means you cannot trust anything an LLM produces, and [[llm-sycophancy]] means agents will tell you what you want to hear, the factory must supply a [[llm-feedback-loop]] that lets output converge on what was actually wanted. A factory fitted to the problem is therefore one whose specifications, feedback mechanisms, and granularity of work units all match the problem's scale and quality criteria.

Fitting is iterative: humans oscillate between Ralph commits (agent-produced code) and Kaizen commits ([[kaizen-of-the-factory]] — human changes to skills and harness), reading code initially as feedback on whether the factory is effective.

## Variants

- **Reused/adapted factory**: adjusting an existing factory for a new problem — viable when problem sizes are similar, but risky when they are not.
- **From-scratch minimal factory**: starting with just a few skill files and a loop script, growing the machinery as mistakes reveal gaps.
- **Full handoff immersion**: Wynne's week with Justin McCarthy, steering only from a step removed — the maximal expression of a fitted factory for routine-sized work.

## Trade-offs

- **Effort vs. reuse**: building a bespoke factory each time costs setup time; code production starts in small volumes and early development is dominated by Kaizen commits.
- **Never finished**: the factory always requires ongoing improvement; fitting is a continuous activity, not a one-off.
- **Sizing errors**: an ill-fitted factory produces work at the wrong granularity, wasting agent effort or producing untrustworthy results.
- **Human involvement remains essential**: as [[human-expertise-necessary-for-ai-automation]] argues, unattended operation only works inside a system humans continuously improve — a fitted factory does not eliminate the human, it redefines their role.
- This principle presupposes that [[llm-automation-exceeds-deterministic-automation]]; purely deterministic harnesses cannot adapt as flexibly.

## See also

- [[ai-software-factory]]
- [[dark-factory]]
- [[human-expertise-necessary-for-ai-automation]]
- [[kaizen-of-the-factory]]
- [[llm-automation-exceeds-deterministic-automation]]
- [[llm-feedback-loop]]
- [[llm-sycophancy]]
- [[llm-unreliability]]