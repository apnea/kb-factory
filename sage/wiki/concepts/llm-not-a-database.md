---
concept: llm-not-a-database
entity_type: claim
aliases: ["LLMs store no facts", "embeddings as points in latent space"]
sources: ["../corpus/Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley.md"]
confidence: medium
created_at: 2026-12-02T18:21:51Z
---

# LLM Is Not a Database

## Definition

**LLM is not a database** is a design principle stating that a large language model (LLM) must not be treated as an authoritative store of facts or structured data. Frank Coyle (UC Berkeley, "Ontologies as Guardrails for Agents") states it bluntly: an LLM stores no facts; it is not a database. Its embeddings — the thousands of numbers (4,096 in his telling) that locate a prompt in a latent space — are points used to *decide what the user wants*, not records of *what is true*. The model is, in Coyle's phrase, a brain in a box: tokens in, tokens out.

The principle assigns the LLM a different role: a semantic engine for interpretation, reasoning, planning, and expression, while responsibility for fact storage, lookup, and consistency belongs to external systems — databases, knowledge graphs, and ontologies. In agent architectures this grounds the argument for external guardrails: the ontology or knowledge base supplies ground truth and the valid "shape" of data, and the LLM serves as the interface and reasoning layer over that truth.

## How it works

The principle follows from how LLMs encode knowledge versus how databases store it:

- **Parametric, not record-based.** Facts observed during training are folded into weights as statistical associations. There is no row-level fidelity: the same query can yield different answers across runs, and there is no way to point to "where" a fact lives.
- **Latent space is similarity, not lookup.** An embedding places text in a high-dimensional space where nearby points mean roughly similar things. This is what makes the model good at inferring intent — and useless for guaranteeing a value. There is no key, no index, no transaction, no cursor pointing at a record.
- **No integrity model.** Databases enforce schema constraints, uniqueness, and referential integrity. An LLM will cheerfully generate a duplicate entity, an impossible date, or a relation that violates domain rules — unless something external checks it.
- **No updates or deletion.** Facts change after training. Correcting the model reliably requires retraining or fine-tuning: expensive, imprecise, and prone to catastrophic interference with other knowledge.
- **No provenance.** A generated statement cannot cite its source, so it cannot be audited.
- **Hallucination is intrinsic, not a bug.** Because generation is probabilistic sampling, "hallucinations are not a flaw. They're part of the system" (Coyle) — see [[llm-hallucination]]. A database that invented rows would be broken; an LLM that invents tokens is functioning normally.

The problem compounds in agents. By the [[bohm-jacopini-theorem]], sequence, conditionals, and loops suffice for Turing computability — and the [[agent-loop]] hands the model control of exactly those constructs. A component that cannot guarantee facts thereby gains the power to compute anything computable. The remedy is not to restrict the loop but to insert checks between its steps:

1. **Externalize the facts.** Domain knowledge lives in a knowledge graph or ontology-anchored store, built up the ladder described in [[ontology-construction]]: first the taxonomy (agreed glossary terms and synonyms), then the ontology (classes and attributes that enable reasoning), then the knowledge graph (the actual facts of the domain), then guardrails enforcing constraints and rules. Borrow before inventing — schema.org for orders and customers, FOAF for social networks, SKOS for concepts.
2. **Let the LLM translate, not recall.** The model maps natural-language requests into structured queries (SPARQL, Cypher, SQL) or tool calls; the store executes and returns authoritative results.
3. **Guardrail the loop.** Read the agent loop as a data flow and the guardrails slot between its steps: validate the shape of the input going into a tool before it runs, and examine the output against the semantics of the task after it runs. Frontier models expose these points as hooks (session start/end, user prompt submit, permission request, pre-tool use, post-tool use), so handlers attach without editing the model code. See [[tool-call-validation]] and [[ontology-guardrails]].
4. **Ground and validate the response.** Generation is conditioned on retrieved facts so every claim traces back to a queryable record. Then, because the model can still distort grounded facts — omit a value, invent an entity, misuse a relation — the output is checked against the ontology's vocabulary and constraints before acceptance. This is the role of [[output-semantic-validation]].

This division of labor is what Coyle names [[neurosymbolic-ai]]: "probabilistic reasoning on the inside, logical constraints on the outside." The LLM contributes fluency and inference; the ontology contributes correctness.

## Variants

Several architectural patterns implement the principle to varying degrees:

- **Retrieval-augmented generation (RAG).** The most common variant: fetch relevant passages from an external corpus and condition generation on them. Addresses staleness and provenance, though without a formal schema it does not enforce semantic constraints.
- **Ontology- or knowledge-graph-backed agents.** The LLM queries a structured graph (e.g., via GraphRAG or SPARQL generation) whose schema is an ontology. The strongest form of the principle, since validation can be logical, not merely lexical.
- **Tool use / function calling.** The agent calls out to databases, APIs, or