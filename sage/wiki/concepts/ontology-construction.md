---
concept: ontology-construction
entity_type: technique
aliases: ["ontology development methodology"]
sources: ["../corpus/Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley.md"]
confidence: medium
created_at: 2026-12-02T18:22:52Z
---

# Ontology Construction

## Definition

Ontology construction is the disciplined process of building a formal, shared model of a domain. Following Tom Gruber's canonical definition — an ontology is a "formal specification of a shared conceptualization" — construction proceeds by climbing a ladder of increasing formality: first a **taxonomy** (agreed glossary terms and synonyms), then an **ontology** (classes and attributes that enable reasoning), then a **knowledge graph** (the actual facts of the domain), and finally **guardrails** (enforced constraints and rules).

In the context of agentic AI, as argued by Frank Coyle of UC Berkeley in "Ontologies as Guardrails for Agents," the constructed artifact serves a specific purpose: providing the logical constraints wrapped around probabilistic LLMs. Coyle's formulation of this combination — [[neurosymbolic-ai]] — is "probabilistic reasoning on the inside, logical constraints on the outside." The motivation is that an agent can emit a perfectly valid tool call and still violate the rules of a domain, so something beyond statistical pattern-matching must define and enforce those rules.

## How it works

### The lineage

Coyle frames ontology construction as the convergence of two traditions. The agentic lineage runs from John McCarthy (who coined "artificial intelligence") through Marvin Minsky's *Society of Mind*. The ontological lineage runs from Aristotle's theory of being, through Quine's bound-variable criterion of ontological commitment, to Gruber's modern definition. Contemporary practice sits where these lines meet.

### The construction ladder

Construction proceeds through four layers, each building on the previous:

1. **Taxonomy.** The first step is negotiating agreed definitions. Coyle's running example — "Is a hot dog a sandwich?" — illustrates that even trivial categories are contested: his barbecue story, in which missing hot dog buns nearly ended a marriage, shows that shared vocabulary cannot be assumed. This stage fixes glossary terms and their synonyms.
2. **Ontology.** With terms agreed, the next step defines classes and attributes. This is the layer that enables *reasoning* — relationships and constraints that support inference, not just lookup.
3. **Knowledge graph.** The ontology is populated with the actual facts of the domain, instantiated as typed entities and relations.
4. **Guardrails.** Finally, constraints and rules are derived and *enforced*, transforming the model from a passive reference into an active control mechanism.

### Jump-starting the process

Coyle's practical advice is "borrow before you invent." Established vocabularies cover large portions of common domains:

- **schema.org** — defines standard concepts like orders and customers
- **FOAF** — models social networks and people
- **SKOS** — arranges concepts in hierarchies and relationship structures

His basketball analogy — the "ontology pick and roll" — captures the strategy: *pick* from established terms and roll them into your own structure rather than inventing definitions from scratch.

### Sourcing the expertise

Two directions of construction are available:

- **Top-down:** derive terms and rules from a domain expert
- **Bottom-up:** extract them from the terms customers and users actually employ

This inverts the classic expert-systems failure mode. Expert systems faded because they could not scale the acquisition of expertise — knowledge engineers had to extract it externally. In Coyle's model, the expertise *stays in the organization*, which supplies rules for its own processes; the ontology is the vehicle for expressing them.

### Deployment in the agent loop

Once constructed, the guardrail layer attaches at specific points inside the [[agent-loop]]. Read as a data flow, the loop tokenizes the user's prompt, presents the model with available tools, receives a tool choice with parameters, executes it, and feeds the result back. Guardrails slot between these steps: **before** a tool runs, validate the shape of the input; **after** it runs, examine the output against the semantics of the task before returning it (see [[tool-call-validation]] and [[output-semantic-validation]]). Frontier models expose these points natively — Claude fires session start/end, user prompt submit, permission request, pre-tool use, and post-tool use events, so handlers attach without editing the loop's code.

The urgency comes from the power of the loop itself: per the [[bohm-jacopini-theorem]], sequence, conditionals, and loops suffice for Turing computability, so a model given control of loops can compute anything computable. And because [[llm-not-a-database]] — the model stores no facts, only positions in a latent space of 4,096 embedding numbers — [[llm-hallucination]] is not a flaw but a structural property: "part of the system." Logical constraints constructed externally are the corrective.

## Variants

- **Top-down construction.** An expert articulates the domain's classes, attributes, and rules; the builder formalizes them. Precise but expensive and dependent on expert availability.
- **Bottom-up construction.** Terms are mined from actual usage — customer language, logs, documentation — and organized into the ladder. Grounded in practice but noisier and harder to converge.
- **Vocabulary reuse.** Adopting schema.org, FOAF, or SKOS wholesale or in part, per the "pick and roll" strategy. Fast but risks poor fit to the specific domain.
- **Full-stack construction vs. partial.** Building stops at different rungs depending on purpose: a taxonomy suffices for a glossary; an ontology suffices for reasoning; the full ladder through knowledge graph and guardrails is needed when the artifact must *enforce* behavior in an agent (see [[ontology-guardrails]]).
- **Historical/philosophical tradition.** The Aristotelian-to-Gruber lineage treats ontology construction as a theory-of-being enterprise generalized into knowledge engineering; contrasted with the McCarthy–Minsky agentic lineage that consumes the result.

## Trade-offs

- **The agreement problem.** Every layer depends on negotiated consensus, and negotiation is expensive. The hot-dog/sandwich question is deliberately trivial — real domains (orders, customers, entitlements) involve stakeholders with materially conflicting definitions.
- **Coverage vs. rigidity.** Guardrails only enforce what the ontology encodes. Rules that are missing, stale, or too coarse let invalid-but-well-formed agent behavior through; rules that are too tight block legitimate actions.
- **Maintenance burden.** Domain rules and shared vocabularies drift. Even the enforcement surface itself shifts — the hook APIs that Claude exposes for pre- and post-tool-use validation change over time, so the guardrail integration requires ongoing upkeep.
- **Borrowing risk.** Reusing schema.org/FOAF/SKOS accelerates construction, but established vocabularies embed other people's conceptualizations; forcing a domain into them can distort the model.
- **The expertise paradox, mitigated but not eliminated.** Coyle's inversion of the expert-systems problem — expertise staying in the organization rather than being extracted into a brittle external system — removes the old scaling bottleneck, but the organization must still codify its own rules, which is a recurring human effort, not a one-time engineering task.
- **Cost of validation latency.** Attaching ontology checks at every pre-tool-use and post-tool-use point in the agent loop adds logical checks to a hot path, trading speed for semantic safety.

## See also

- [[agent-loop]]
- [[bohm-jacopini-theorem]]
- [[llm-hallucination]]
- [[llm-not-a-database]]
- [[neurosymbolic-ai]]
- [[ontology-guardrails]]
- [[output-semantic-validation]]
- [[tool-call-validation]]