---
question: "What are the main themes across the whole corpus?"
sources: ["wiki/concepts/agent-loop-turing-completeness.md", "wiki/concepts/output-semantic-validation.md", "wiki/concepts/hallucination-as-intrinsic-property.md", "wiki/concepts/llm-not-a-database.md"]
state: new
created_at: 2026-12-03T08:45:10Z
---

## Main Themes Across the Corpus

The corpus (drawn from "Ontologies as Guardrails for Agents" — Frank Coyle, UC Berkeley) centers on why LLM agents need external, ontology-based guardrails:

**1. Agents are computationally unbounded**
- The agent loop (prompt → generate → tool call → observe) is effectively Turing-complete, making behavior undecidable — halting, correctness, and semantic properties can't be statically verified [[agent-loop-turing-completeness]].
- Testing only samples a measure-zero slice of possible executions.

**2. Hallucination is structural, not a bug**
- LLMs sample from probability distributions rewarding *plausibility*, not truth; fabrication can be reduced in frequency but never eliminated [[hallucination-as-intrinsic-property]].
- Framings include confabulation, epistemic, and computational (undecidability) variants.

**3. LLMs are not databases**
- Models encode statistical associations, not records — no integrity, updates, provenance, or guaranteed recall. They should be *semantic engines* (interpretation, planning, translation), not fact stores [[llm-not-a-database]].

**4. External validation is the remedy**
- Check tool inputs (shape) and outputs (semantics) against ontologies at runtime via loop hooks — treating the model as an *untrusted generator* [[output-semantic-validation]].
- Ontologies act as a semantic type system: declaring legal entities, relations, and transitions, making each step machine-checkable.

**5. Neurosymbolic architecture**
- The unifying design: "probabilistic reasoning on the inside, logical constraints on the outside" — LLM fluency + ontology correctness [[llm-not-a-database]].

**6. Recurring trade-offs**
- Expressiveness vs. verifiability (no free lunch — constraints restore guarantees by removing universality).
- Validation cost, latency, and ontology-maintenance burden.
- Guardrails ensure well-formed states but not correct *sequences*; residual hallucination surface remains.

**Cross-cutting conclusion:** Since neither scaling nor internal checks can guarantee correctness, safety must come from shrinking and structuring the semantic state space the agent loop operates over — with curated, decidable, external constraints.