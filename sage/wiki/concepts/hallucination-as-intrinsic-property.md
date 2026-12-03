---
concept: hallucination-as-intrinsic-property
entity_type: claim
aliases: ["hallucination as inherent property of LLMs", "hallucination is a property of probabilistic systems"]
sources: ["Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley.md"]
confidence: medium
created_at: 2026-12-02T18:40:53Z
---

# Hallucination as an Intrinsic Property

## Definition

**Hallucination as an intrinsic property** is the thesis that hallucination in large language models (LLMs) — the generation of fluent, confident output that is false, fabricated, or unverifiable — is not a removable defect but a structural consequence of how generative language models work. An LLM samples continuations from a learned probability distribution over token sequences; it does not consult a store of facts, and its training objective rewards plausibility rather than truth. Under this view, false-but-plausible output always has nonzero probability of being generated. Mitigations can reduce the *frequency* of hallucination, but no amount of scaling, fine-tuning, or alignment can reduce its *possibility* to zero, because the possibility is baked into the architecture and objective themselves.

This framing contrasts with the "hallucination as bug" view, which treats fabricated output as an engineering defect that more data, better training, or stronger alignment will eventually eliminate. The intrinsic-property view holds that such efforts only reshape the output distribution; they never zero out its tails.

## How it works

The argument rests on three mutually reinforcing mechanisms:

**1. Generative sampling has no ground-truth channel.**
At each step, an LLM computes a distribution over the next token conditioned on context and samples from it. Nothing in this computation performs a lookup against a verified fact store. Model weights encode statistical regularities of the training corpus as lossy, associative compression — the model *reconstructs* facts from parameters rather than *retrieving* them. When reconstruction is underdetermined (rare entities, sparse coverage, ambiguous prompts), the model fills gaps with fabricated detail that matches the distributional statistics of similar cases. This is elaborated in [[llm-not-a-database]].

**2. Plausibility and truth are different targets.**
Next-token prediction and preference tuning (RLHF) reward coherence, fluency, and plausibility. The set of fluent, contextually appropriate continuations is vastly larger than the set of true ones, so false completions are always within the model's support. Fine-tuning shifts probability mass toward preferred outputs but cannot assign exact probability 0 or 1 to any statement; tail probability on fabrication remains.

**3. The agent loop is unvalidatable from the inside.**
When an LLM is placed in a tool-using agent loop, the resulting system is effectively Turing-complete (see [[agent-loop-turing-completeness]]). By the halting problem, no general internal checker can decide in advance whether an arbitrary agent trajectory will emit a false claim or take a fabricated action. Verification of unrestricted generative output is undecidable in general; only decidable approximations — type checks, schema conformance, ontology validation — are tractable.

**Design consequence:** if hallucination cannot be engineered away at the source, the correct response is to treat the model as an *untrusted generator* and validate its outputs externally. This motivates guardrail architectures: ontologies, schemas, and semantic validators that check each emitted claim or artifact against explicit, decidable constraints, as described in [[output-semantic-validation]].

## Variants

The intrinsic-property framing appears in several related variants:

- **Confabulation framing.** Borrows the clinical term for filling memory gaps with coherent fabricated content. Emphasizes that fabrication is the model performing its *normal* function — producing statistically plausible completions — rather than malfunctioning.
- **Epistemic framing.** Argues LLMs lack truth-apt internal representations: they model distributions of *text*, not states of the *world*. Hallucination is then partly a category error on the user's side — expecting database-like behavior from a generative process.
- **Computational framing.** Grounds the claim in undecidability: because the agent loop is Turing-complete, no total internal validator exists, so verification must be external and must operate on decidable properties of outputs (shape, structure, ontology conformance) rather than on the generation process itself.
- **Contrasting "bug" framing.** The mainstream engineering position that hallucination is a defect reducible by scale, better data curation, retrieval grounding, and alignment. The intrinsic-property view does not deny frequency reduction — it denies eliminability.

**Mitigation families consistent with the intrinsic-property view:**

- *Retrieval-augmented generation (RAG)* — grounds output in retrieved documents, reducing reliance on lossy parametric memory.
- *Constrained decoding* — restricts sampling to a grammar or schema, eliminating structurally invalid outputs (though not factual falsehoods).
- *Self-consistency / ensemble checks* — sample multiple completions and compare, surfacing low-confidence regions.
- *Ontology guardrails and output validators* — post-hoc semantic validation against formal constraints, the central mechanism in the source text.
- *Sandboxed tool execution* — constrain agent actions so fabricated intent cannot cause unchecked side effects.

## Trade-offs

- **Redirects engineering effort.** Accepting the premise discourages over-investment in "solving" hallucination through scale alone, and redirects resources to verification layers — arguably a better allocation.
- **Validation cost and latency.** External validation adds runtime overhead, engineering complexity, and ongoing maintenance of ontologies and schemas. Guardrails must evolve with the agent's task domain.
- **Coverage limits.** Semantic validators only check what their ontology or schema can express. Structural and taxonomic violations are decidable and catchable; open-ended factual falsehoods largely are not. Residual hallucination surface remains.
- **False positives.** Strict guardrails can reject valid outputs, degrading agent capability. There is a genuine precision/recall tension in guardrail design.
- **Verification asymmetry.** Generation is cheap and fast; verification is comparatively expensive. The framing shifts the cost profile of agent systems from training-time to inference-time.
- **Complacency risk.** "Intrinsic" can be misread as "nothing can be done," obscuring the substantial *reducible* component of hallucination frequency that alignment, retrieval, and decoding strategies do address. The honest position is: frequency is reducible, possibility is not.
- **Ontology dependency.** The quality of guardrails is bounded by the quality of the ontology behind them — a stale or shallow ontology silently fails.

## See also

- [[agent-loop-turing-completeness]]
- [[llm-not-a-database]]
- [[output-semantic-validation]]