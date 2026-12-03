---
concept: llm-hallucination
entity_type: claim
aliases: ["brain in a box, tokens in tokens out", "hallucination as property of probabilistic systems"]
sources: ["../corpus/Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley.md"]
confidence: high
created_at: 2026-12-02T18:21:39Z
---

# LLM Hallucination

## Definition

An LLM hallucination is output from a large language model that is fluent, confident, and plausible but ungrounded in fact — fabricated statements, citations, entity attributes, or, in agentic settings, fabricated tool names and parameters. The critical framing from Frank Coyle's UC Berkeley talk on [[ontology-guardrails]] is that hallucination is not a bug to be patched: *"Hallucinations are not a flaw. They're part of the system."* Because an LLM is a probabilistic sequence generator rather than a database (see [[llm-not-a-database]]), it produces the most likely continuation of a prompt, not the most truthful one. Coyle characterizes the model as a "brain in a box" — tokens in, tokens out — that stores no facts and instead decides what you want based on points in a latent space (he cites 4,096 embedding numbers per representation).

Hallucination therefore cannot be separated from how LLMs work; it can only be bounded by external logical constraints. That architectural conclusion — probabilistic reasoning on the inside, logical constraints on the outside — is the core motivation for [[neurosymbolic-ai]].

## How it works

An autoregressive LLM computes a probability distribution over the next token given the preceding context and samples from it. There is no lookup table of facts behind the output. When the training distribution rewards plausible-sounding continuations, the model will happily generate a plausible-sounding citation, statistic, or API parameter with no grounding. Within Coyle's framing:

- **No fact store.** The model's internal state is a point in embedding space, not a database row. Anything resembling a "fact" in the output is a reconstruction from learned patterns, which can be correct, approximate, or confabulated. The model does not retrieve; it *generates*.
- **Amplified by the agent loop.** The [[bohm-jacopini-theorem]] shows that sequence, selection, and loops suffice for Turing-complete computation. When a wrapper hands the model control of a while loop, a hallucinating component gains the power to compute anything computable — including confidently executing long chains of wrong actions. Coyle quotes Boris Cherny's observation that his job is "to write loops," and cites Peter Steinberger's work on designing loops that prompt agents; the concern is precisely that this computational power sits atop a probabilistic core, operated by humans.
- **Hallucination in tool calls.** In the [[agent-loop]], a wrapper tokenizes the user's prompt, feeds it in with the list of available tools, and asks what to do — the wrapper has no idea what the user means. The model returns a tool choice with parameters, the code runs it, the result feeds back, and the model words the reply. A hallucination here is not merely a wrong sentence — it is a *syntactically valid* call that violates domain semantics: ordering a product that doesn't exist, booking a date in the past, or invoking a tool with a parameter the schema permits but the business forbids. Coyle's central example: an agent can emit a perfectly valid tool call and still violate the rules of the domain.
- **Detection points.** Reading the loop as a data flow exposes two checkpoints. Before the tool runs, validate the *shape* of the input — the domain of [[tool-call-validation]]. After the tool runs, examine the output against the *semantics* of the task before returning it — the domain of [[output-semantic-validation]]. The loop itself keys on the model's stop reason: finished, out of tokens, or requesting a tool use; unless it wants a tool, exit. Frontier models expose these points as hooks — Claude fires session start/end, user prompt submit, permission request, pre-tool-use, and post-tool-use events — letting handlers attach without editing the agent code, though the API shifts over time.

## Variants

- **Factuality hallucinations** — output contradicts verifiable world knowledge (a fabricated paper, date, or statistic).
- **Faithfulness hallucinations** — output contradicts the source context supplied to the model (misquoting a retrieved document).
- **Extrinsic vs. intrinsic** — hallucinated content that adds unsupported new information versus content that directly contradicts given input.
- **Confabulation** — clinical term sometimes borrowed to emphasize that the model is not lying; it is filling gaps with plausible material, with no intent or fact-checking faculty.
- **Agentic / tool-call hallucinations** — invented tool names, fabricated parameter values, or hallucinated tool outputs fed back into the loop; these are the variant that most directly motivates ontology-based guardrails, because schema-level validation alone cannot catch them.
- **Mitigation approaches** — retrieval-augmented generation (grounding answers in retrieved text), self-consistency and verification passes, and constrained decoding. Coyle's preferred route is architectural: wrap the model in an ontology stack — taxonomy → ontology → knowledge graph → enforced rules — so that [[ontology-guardrails]] validate every tool call against the domain's actual classes, facts, and constraints.

## Trade-offs

- **Inherent, not fixable by scale.** Since hallucination follows from probabilistic generation, bigger models reduce but do not eliminate it. Coyle's conclusion is architectural: put *"probabilistic reasoning on the inside, logical constraints on the outside"* rather than expecting the model to police itself.
- **Correctness vs. flexibility.** Strict validation rejects unusual-but-legitimate calls; overly loose schemas admit semantic violations. Deciding where the boundary sits requires contested definitional agreement — Coyle's "is a hot dog a sandwich?" example shows that even the first step of [[ontology-construction]] means resolving disputes, and his barbecue story about missing hot dog buns nearly ending a marriage shows such disputes have real stakes.
- **Knowledge acquisition cost.** Guardrail knowledge must be authored and maintained. Coyle argues this inverts the classic expert-systems failure: rather than scaling scarce expertise outward, the expertise stays in the organization, which supplies rules for its own processes, working top-down from an expert or bottom-up from the terms customers use. Borrowing before inventing — schema.org for orders and customers, FOAF for social networks, SKOS for concept arrangement — lowers the cost. Still, the ontology and knowledge graph can drift stale.
- **Latency and compute.** Pre- and post-tool-use validation adds steps to every loop iteration; hook-based APIs (which shift over time) add integration maintenance.
- **Grounding sources can be wrong.** Retrieved documents and knowledge-graph facts are themselves fallible inputs; grounding moves the failure point rather than removing it.
- **Coverage vs. brittleness.** Guardrails only constrain what they encode. A domain rule absent from the ontology is unenforced, so semantic violations slip through exactly where modeling effort was skimped — the flip side of the knowledge-acquisition cost above.

## See also

- [[agent-loop]]
- [[bohm-jacopini-theorem]]
- [[llm-not-a-database]]
- [[neurosymbolic-ai]]
- [[ontology-construction]]
- [[ontology-guardrails]]
- [[output-semantic-validation]]
- [[tool-call-validation]]