---
concept: output-semantic-validation
entity_type: technique
aliases: ["tool output checked against task semantics"]
sources: ["../corpus/Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley.md"]
confidence: medium
created_at: 2026-12-02T18:22:45Z
---

# Output Semantic Validation

## Definition

**Output Semantic Validation** is the practice of checking that output produced by a language model, agent, or tool execution is *semantically* well-formed and domain-correct — not merely *syntactically* well-formed. Where syntactic validation (a JSON Schema check, a type check) confirms that a payload parses and has the right shape, semantic validation confirms that its *meaning* conforms to a formal specification of the domain: the right entity types, the right relationships between them, valid attribute values, and correct cardinalities.

In the "ontologies as guardrails for agents" framing (Frank Coyle, UC Berkeley), this check occupies a precise point in the [[agent-loop]]: *after a tool runs, examine the output against the semantics of the task before returning it to the model*. It is the complement of [[tool-call-validation]], which guards the shape of the input going *into* the tool. The ontology — a formal model of classes, properties, constraints, and axioms — serves as the machine-checkable specification. Output that fails validation is rejected, repaired, or escalated rather than passed downstream. The design is an instance of [[neurosymbolic-ai]] — "probabilistic reasoning on the inside, logical constraints on the outside" — and rests on the [[llm-not-a-database]] premise: model weights are a generative prior, not an authoritative source of truth, so meaning must be enforced by an external, curated knowledge representation rather than trusted from the model.

## How it works

### Position in the agent loop

Coyle reads the agent loop as a data flow. A wrapper tokenizes the user's prompt, feeds it to the model along with the list of available tools, and loops on the model's stop reason: finished, out of tokens, or requesting a tool use. Guardrails slot between the loop's steps. On a tool request, validate the shape of the input going into the tool; after the tool runs, examine the output against the semantics of the task before returning it. Frontier models expose these points as hooks — Claude fires session start/end, user prompt submit, permission request, pre-tool use, and post-tool use events — so validation handlers attach without editing agent code, though these hook surfaces shift over time.

Two properties make the post-execution position important:

1. **The result re-enters the model's context.** Whatever the tool returns becomes part of the prompt for the next turn. Semantically invalid output doesn't