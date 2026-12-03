---
concept: tool-call-validation
entity_type: technique
aliases: ["tool input shape validation before execution"]
sources: ["../corpus/Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley.md"]
confidence: high
created_at: 2026-12-02T18:22:15Z
---

# Tool Call Validation

## Definition

Tool call validation is the practice of checking a large language model agent's proposed tool invocation before the tool executes — and checking the tool's result after it runs — against both structural and semantic constraints. The motivating insight, articulated by Frank Coyle of UC Berkeley, is that an agent can emit a *perfectly valid* tool call and still violate the rules of a domain: syntactic correctness at the API level does not imply conformance to business logic, domain rules, or organizational policy.

Tool call validation is therefore the enforcement layer wrapped around a probabilistic model, which Coyle characterizes as [[neurosymbolic-ai]]: "probabilistic reasoning on the inside, logical constraints on the outside." It is the operative mechanism of [[ontology-guardrails]] — the stage of the ontology stack where constraints are actually enforced rather than merely described.

Two distinct levels of checking are implied:

- **Structural validation** — verifying the *shape* of the input going into the tool: correct parameters, types, and well-formedness.
- **Semantic validation** — verifying the *meaning* of the call and its result: does this action make sense for the task, and does the output conform to the semantics of the domain? The post-execution half of this is treated in depth at [[output-semantic-validation]].

## How it works

Tool call validation is located inside the [[agent-loop]], read as a data flow rather than as code. In Coyle's description, the loop works as follows:

1. A Python wrapper tokenizes the user's prompt and feeds it to the model along with the list of available tools, asking what to do — the wrapper itself has no idea what the user means.
2. The model returns a tool choice with parameters.
3. The code runs the tool.
4. The result feeds back into the model, which words the reply.

The `while` loop keys on the model's **stop reason**: finished, out of tokens, or requesting a tool use. Unless the model requests a tool, the loop exits. When a tool use is requested, validation slots between the loop's steps at two points:

- **Pre-tool use**: validate the shape of the input going into the tool before executing it.
- **Post-tool use**: examine the output against the semantics of the task before returning it to the model.

### Hook-based attachment

Frontier models expose these points as hooks. Coyle cites Claude's event system, which fires:

- session start
- session end
- user prompt submit
- permission request
- pre-tool use
- post-tool use

Handlers attach at these points without editing the agent's code. Coyle notes, however, that the API shifts over time, so hook-based validators carry a maintenance burden as provider interfaces evolve.

### The validation logic layer

What the handlers check is supplied by an ontology stack built in stages, from weakest to strongest:

1. **Taxonomy** — agreeing on glossary terms and synonyms (Coyle's example: is a hot dog a sandwich?).
2. **Ontology** — classes and attributes that enable reasoning.
3. **Knowledge graph** — the actual facts of the domain.
4. **Guardrails** — enforced constraints and rules, the layer that tool call validation actually applies.

The process of building these layers is covered at [[ontology-construction]]. Rules can be developed top down from an expert or bottom up from the terms customers use. Coyle advises borrowing before inventing: schema.org defines orders and customers, FOAF models social networks, and SKOS arranges concepts. His basketball analogy — the "ontology pick and roll" — says to pick from established terms and roll them into your own ontology.

### Why validation is necessary

Because an LLM stores no facts — it is a point in a latent space of embedding numbers, not a database — its outputs cannot be trusted by construction (see [[llm-not-a-database]]). Coyle's framing: [[llm-hallucination]] is not a flaw but part of the system, intrinsic to a probabilistic model.

Meanwhile, by the [[bohm-jacopini-theorem]], sequence, conditionals, and loops suffice for Turing computability, so handing the model control of loops gives it the power to compute anything computable. Coyle quotes Boris Cherny that his job is to write loops, and cites Peter Steinberger on designing loops that prompt agents. That combination — unreliability plus arbitrary computational power — is exactly what makes an unvalidated tool call dangerous, and what tool call validation exists to constrain.

## Variants

- **Schema/shape validation (pre-execution).** The minimal form: checking that the tool call's parameters conform to expected types and structure before invoking the tool. Necessary but insufficient — a well-shaped call can still be a domain violation.
- **Semantic output validation (post-execution).** Checking the tool's result against the semantics of the task before it is fed back to the model or surfaced to the user. See [[output-semantic-validation]].
- **Hook/event-based validation.** Attaching handlers at the model provider's lifecycle events (session start/end, prompt submit, permission request, pre-tool use, post-tool use) rather than modifying the agent's source code. Coyle identifies this as the frontier-model approach, with Claude as his example.
- **Permission-request gating.** A coarser variant: intercepting the permission request event to approve or deny a tool use, without deeper semantic analysis.
- **Ontology-driven constraint enforcement.** The strongest form, in which the validation logic is derived from a taxonomy, ontology, and knowledge graph, so that rules are grounded in formally specified shared conceptualizations (per Gruber's definition of an ontology) rather than ad hoc conditionals.
- **Borrowed-vocabulary validation.** Building the constraint layer from existing public vocabularies — schema.org, FOAF, SKOS — instead of authoring one from scratch.

## Trade-offs

- **Shape vs. semantics.** Structural validation is cheap and mechanical but catches only malformed calls; semantic validation catches domain violations but requires an actual ontology, which is a significant modeling effort.
- **Probabilistic core, deterministic shell.** Validation constrains but does not cure the underlying model. Hallucination is intrinsic to a probabilistic system; the guardrail contains its effects at the tool boundary, and the quality of the guardrail is bounded by the quality of the ontology behind it.
- **API instability.** Hook-based validators depend on provider event interfaces that shift over time, creating maintenance burden independent of the validation logic itself.
- **The expert-systems failure mode, inverted.** Earlier knowledge-based systems faded because they could not scale the expertise. Coyle argues the situation is inverted here: the expertise stays inside the organization, which supplies rules for its own processes — but this only works if the ontology-building effort is kept tractable.
- **Ontology construction cost vs. borrowing.** Defining terms is genuinely hard (even "hot dog" requires negotiation). Borrowing from schema.org, FOAF, and SKOS mitigates cost but risks importing vocabularies that fit the domain imperfectly.
- **Latency and expressiveness.** Every pre- and post-tool check adds steps to a loop the model drives; overly strict constraints can block legitimate actions, while loose ones merely rubber-stamp. The design question is where between the two to sit.

## See also

- [[agent-loop]]
- [[bohm-jacopini-theorem]]
- [[llm-hallucination]]
- [[llm-not-a-database]]
- [[neurosymbolic-ai]]
- [[ontology-construction]]
- [[ontology-guardrails]]
- [[output-semantic-validation]]