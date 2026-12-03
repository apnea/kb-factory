---
concept: llm-as-token-machine
entity_type: claim
aliases: ["autoregressive token generation", "brain in a box", "tokens in tokens out"]
sources: ["../corpus/Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley.md"]
confidence: high
created_at: 2026-12-02T18:50:26Z
---

# LLM as Token Machine

## Definition

The "LLM as token machine" is a mental model of large language models, articulated by Frank Coyle of UC Berkeley in his talk *Ontologies as Guardrails for Agents*. Under this view, an LLM is a probabilistic device that converts a stream of input tokens into a stream of output tokens — Coyle calls it "a brain in a box, tokens in, tokens out." Critically, the machine stores no facts: it is not a database, and its internal state consists of points in a latent space (Coyle cites a figure of 4,096 embedding numbers) where the model "decides what you want." Because generation is probabilistic, hallucinations are not a bug to be patched but a structural property — in Coyle's words, "hallucinations are not a flaw. They're part of the system."

The framing's purpose is architectural: if the box itself is fact-free and probabilistic, then all grounding, memory, and rule-enforcement must be supplied from outside the box. The model's real power emerges only when a control loop wraps around it.

## How it works

**Inside the box.** The model receives a tokenized sequence — in the agentic case, the user's prompt plus a list of available tools — and produces a next-token prediction conditioned on that sequence. The wrapper code has no idea what the user means; it merely tokenizes and forwards. Coyle locates the model's "understanding" in its embedding space: the input is mapped to a point in latent space, and the model's decision about what the user wants is geometric, not factual lookup.

**Outside the box.** Python code surrounds the model with a loop:

1. The wrapper tokenizes the user prompt and feeds it in with the tool list.
2. The model returns a tool choice with parameters.
3. The code runs the tool.
4. The result feeds back into the model.
5. The model words the final reply.

The `while` loop keys on the model's stop reason: finished, out of tokens, or requesting a tool use. Unless a tool is requested, the loop exits.

**Why the loop matters.** By the Böhm–Jacopini theorem, sequence, conditionals, and loops suffice for Turing computability. Handing the model control of loops therefore gives it the power to compute anything computable — this is what transforms a token machine into an agent. Coyle quotes Boris Cherny ("my job is to write loops") and Peter Steinberger of OpenClaw on designing loops that prompt agents. His concern is not the machinery but that humans are the ones using the loops.

**Where guardrails attach.** Read as a data flow, the loop exposes natural intervention points: validate the shape of input going into a tool, and examine the tool's output against the semantics of the task before returning it. Frontier models expose these points as hooks — Claude fires session start and end, user prompt submit, permission request, pre-tool use, and post-tool use events — so handlers attach without editing the loop's code.

## Variants

- **Brain in a box.** Coyle's shorthand for the isolated, stateless core of the model prior to any scaffolding.
- **LLM as database (rejected).** The contrasting and incorrect mental model, in which the model is assumed to store and retrieve facts. Coyle explicitly denies this; see [[llm-not-a-database]].
- **Neurosymbolic complement.** Coyle's proposed resolution: probabilistic reasoning on the inside, logical constraints on the outside. The token machine stays probabilistic; an ontology stack supplies the deterministic rules. See [[neurosymbolic-ai]].
- **Historical contrast: expert systems.** Rule-based systems faded because they could not scale the knowledge-engineering effort. The token machine inverts this: expertise stays in the organization, which supplies rules for its own processes, while the model provides the flexible natural-language surface.
- **Broader discourse.** Related framings in the wider literature treat the LLM as a stochastic pattern-completer or "stochastic parrot" — consistent with Coyle's probabilistic characterization, though his talk does not use that term.

## Trade-offs

- **Hallucination is intrinsic.** No amount of prompting removes the probabilistic nature of generation; grounding must come from external constraints. See [[llm-hallucination]].
- **Valid syntax, invalid semantics.** An agent can emit a perfectly valid tool call — well-formed parameters, correct schema — and still violate the rules of the domain. Grammar-level validation inside the loop is insufficient; semantic constraints (guardrails built from an ontology) are required. See [[ontology-guardrails]] and [[ontology-construction]].
- **Unbounded power via loops.** Because loop control grants Turing-completeness, the same mechanism that makes agents useful makes them capable of arbitrary computation, including unbounded or unintended action — the source of Coyle's concern that "humans are the ones using the loops."
- **Wrapper opacity.** The surrounding code has no idea what the user means; meaning is deferred entirely to the probabilistic box, so misinterpretation at the embedding level propagates through the entire loop.
- **API instability.** Hook-based guardrails depend on frontier-model APIs that shift over time; validation logic coupled to specific events (pre-tool use, post-tool use, etc.) requires maintenance as interfaces evolve.
- **Cost of constraints.** Every validation step inserted between loop stages adds latency and engineering surface, trading raw model flexibility for correctness.

## See also

- [[agent-loop]]
- [[bohm-jacopini-theorem]]
- [[latent-space-embeddings]]
- [[llm-hallucination]]
- [[llm-not-a-database]]
- [[neurosymbolic-ai]]
- [[ontology-construction]]
- [[ontology-guardrails]]