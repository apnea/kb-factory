---
concept: ontology-guardrails
entity_type: concept
aliases: ["guardrail enforcement points inside the agent loop", "logical constraints wrapped around LLMs"]
sources: ["../corpus/Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley.md"]
confidence: medium
created_at: 2026-12-02T18:22:10Z
---

# Ontology Guardrails

**Ontology guardrails** are logical, domain-grounded constraints placed around a probabilistic [[agent-loop]] to check an agent's behavior — especially its tool calls — against the rules of a domain. The term comes from Frank Coyle (UC Berkeley), whose central claim is that an agent can emit a *syntactically valid* tool call that still *violates domain semantics*: the call may be well-formed, reference a real tool, and pass parameter validation, yet be nonsense or forbidden in context. The fix is a [[neurosymbolic-ai]] architecture Coyle summarizes as *"probabilistic reasoning on the inside, logical constraints on the outside"* — the LLM supplies flexible inference, while an ontology of agreed terms, classes, and rules supplies deterministic enforcement.

## Definition

Ontology guardrails are the top layer of an ontology stack applied to agent safety. Where an ontology is, per Gruber's definition, *a formal specification of a shared conceptualization*, guardrails are the constraints and rules derived from that conceptualization, enforced at defined checkpoints in the agent's control loop. Their purpose is to close the gap between two kinds of validity:

- **Tool-call validity** — the call matches the tool's schema, types, and required parameters (the concern of [[tool-call-validation]]).
- **Domain validity** — the call makes sense given the domain's facts, definitions, and business rules.

A model that orders 500 hot dog buns when none are needed, or moves money between accounts the domain forbids, fails the second check even when it passes the first. Ontology guardrails encode the second check formally rather than hoping the model infers it; the post-execution counterpart, checking a tool's *result* against the semantics of the task, is covered under [[output-semantic-validation]].

Coyle frames the concept as the junction of two lineages. Agentic AI descends from John McCarthy, who coined the term *artificial intelligence*, and Marvin Minsky's *Society of Mind*. Ontologies run from Aristotle's theory of being, through Quine's bound-variable criterion for what exists in a theory, to Gruber's formalization. Ontology guardrails are where the two meet — an old formal tradition applied to a new probabilistic one. (Coyle opens the talk at the 1983 West Coast Computer Faire, where the Intel 8080 and Motorola 6502 drew young hackers and Wozniak and Jobs showed the Apple II, to argue today's excitement targets what the chip ultimately gave us.)

## How it works

Coyle's argument rests on a premise about the model itself: an LLM stores no facts — it is not a database (see [[llm-not-a-database]]). Its thousands of embedding dimensions are points in a latent space where it decides what you want; it is, in his phrase, *a brain in a box, tokens in, tokens out*. Because the model is probabilistic, *"hallucinations are not a flaw — they're part of the system"* (see [[llm-hallucination]]).

The loop makes that brain powerful. By the [[bohm-jacopini-theorem]], sequence, conditionals, and loops suffice for Turing computability, so handing the model control of loops hands it the power to compute anything computable. Coyle quotes Boris Cherny ("my job is to write loops") and Peter Steinberger on designing loops that prompt agents. The concern, he says, is that humans are the ones using the loops — hence external, deterministic constraints rather than better prompting.

**Locating the enforcement points.** Coyle reads the agent loop as a **data flow**. In a typical Python-wrapped agent:

1. A wrapper tokenizes the user's prompt and feeds it to the model along with the list of available tools. The wrapper itself has no idea what the user means.
2. The model returns a tool choice with parameters.
3. The code runs the tool.
4. The result feeds back into the model, which words the reply.

The loop keys on the model's stop reason: finished, out of tokens, or requesting a tool use. Unless a tool is requested, the loop exits. This yields two natural guardrail slots:

- **Pre-tool-use validation:** before the tool runs, check the *shape* of the input — parameters, types, and whether the request is coherent under the domain ontology.
- **Post-tool-use validation:** after the tool runs, examine the output *against the semantics of the task* before returning it to the model or user.

Frontier models expose these points as **hooks**. Claude, for example, fires session start and session end, user prompt submit, permission request, pre-tool use, and post-tool use events, letting handlers attach without editing the agent's core code — though the source notes the API surface shifts over time.

**Where the logic comes from.** The guardrail rules are derived from an ontology stack built in four rungs (the construction process itself is covered in [[ontology-construction]]):

1. **Taxonomy** — agree on glossary terms and synonyms. Coyle's running example: is a hot dog a sandwich? His barbecue anecdote, in which missing buns nearly ended a marriage, illustrates that even trivial-seeming terms need agreed definitions before rules can reference them.
2. **Ontology** — classes and attributes that enable reasoning over the terms.
3. **Knowledge graph** — the actual facts of the domain, instantiated from the ontology.
4. **Guardrails** — constraints and rules enforced at the loop's checkpoints.

## Variants

- **Borrowed vocabularies.** Coyle's "jump start" advice is *borrow before you invent*: schema.org defines orders and customers, FOAF models social networks, and SKOS arranges concepts. Reusing established schemas avoids re-deriving common domain terms.
- **Top-down construction.** An expert supplies the rules of the organization's processes, which are then formalized as constraints.
- **Bottom-up construction.** Terms are harvested from what customers and users actually say, then organized into the taxonomy ladder.
- **The "ontology pick and roll."** Coyle's basketball analogy: *pick* from established terms and vocabularies rather than inventing, and *roll* toward the domain-specific rules you actually need enforced.
- **Hook-based enforcement vs. inline validation.** Enforcement may attach via platform hooks (as with Claude's event model) or via explicit validation code inside the loop's steps. Hooks require no edits to agent code but depend on a shifting API surface; inline validation is portable but invasive.

## Trade-offs

- **Expert-systems inversion, not resurrection.** Classic expert systems faded because they could not scale the acquisition of expertise. Coyle argues ontology guardrails invert this: the expertise stays in the organization, which supplies rules for its own processes rather than exporting them to a knowledge engineer. The bottleneck moves from knowledge engineering to consensus.
- **Definitional overhead.** Everything rests on agreed definitions; the hot dog/sandwich debate shows how much negotiation even a simple domain can require before a single rule can be written.
- **API drift.** Frontier-model hook surfaces change over time, so hook-based guardrails carry ongoing maintenance cost.
- **Placement cost.** Validation runs on every tool call, adding latency and code complexity inside a loop designed for speed of iteration.
- **Partial coverage.** Pre-call shape validation and post-call semantic checking bound the failure modes but do not make the model itself factual; the probabilistic core and its hallucination behavior remain — only their downstream effects are filtered (see [[llm-hallucination]], [[llm-not-a-database]]).
- **Human-in-the-loop remains.** Because humans are the ones using the loops, guardrails constrain blast radius rather than eliminating the need for judgment about what agents should be permitted to do.

## See also

- [[agent-loop]]
- [[bohm-jacopini-theorem]]
- [[llm-hallucination]]
- [[llm-not-a-database]]
- [[neurosymbolic-ai]]
- [[ontology-construction]]
- [[output-semantic-validation]]
- [[tool-call-validation]]