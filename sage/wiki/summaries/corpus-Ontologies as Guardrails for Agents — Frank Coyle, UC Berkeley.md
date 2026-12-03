---
source: ../corpus/Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley.md
source_type: article
source_hash: sha256:7f94b1d3660912d91eda14b45d1af248326cc939144f6eb6e2e3a6e65ecb2ff0
context_hash: 4ca1a0d304e9ba82
compiled_at: 2026-12-02T18:13:37Z
chunk_count: 1
---

## Key claims

- An agent can emit a syntactically valid tool call that still violates the rules of its domain, so probabilistic LLMs require logical constraints wrapped around them. Coyle calls this combination neurosymbolic AI: "probabilistic reasoning on the inside, logical constraints on the outside."
- LLMs store no facts and are not databases; their embeddings are points in a latent space. Hallucinations are not a flaw but a property of the probabilistic system ("a brain in a box, tokens in, tokens out").
- By the Böhm–Jacopini theorem, sequence, conditionals, and loops suffice for Turing computability; giving a model control of loops therefore gives it the power to compute anything computable, which is why agent loops are powerful and why guardrails matter.
- Guardrail enforcement points exist inside the agent loop itself: validate the shape of tool inputs before execution and examine tool outputs against task semantics before returning them.
- Ontology construction follows a ladder: taxonomy (agreed glossary terms and synonyms) → ontology (classes and attributes enabling reasoning) → knowledge graph (the domain's actual facts) → guardrails (enforced constraints and rules).
- Existing ontologies should be borrowed before inventing (schema.org, FOAF, SKOS). This inverts the old expert-systems scaling problem: the expertise stays in the organization, which supplies rules for its own processes, built top down from experts or bottom up from customer vocabulary.
- Unlike entity-relationship diagrams, knowledge graph relations are themselves entities with properties (creator, time, source), yielding provenance for every relation.

## Methodology

- Reading the agent loop as a data flow: a Python wrapper tokenizes the prompt, submits it with the list of available tools, the model returns a tool choice with parameters, the code executes it, the result feeds back, and the model words the reply. The while loop keys on the model's stop reason (finished, out of tokens, or requesting tool use). Guardrails slot between loop steps.
- Using frontier-model hook points: Claude exposes session start/end, user prompt submit, permission request, pre-tool use, and post-tool use events, letting handlers attach without editing code (though the API shifts over time).
- Building the ontology incrementally: RDFS assigns domains and ranges to relations (e.g., "orders" has domain customer, range product), so every order infers new triples; OWL adds transitive properties (Denver in Colorado, Colorado in the USA → Denver in the USA), inverse properties ("orders" flips to "ordered by"), and functional properties, with owl:sameAs merging two names into one entity.
- Layered constraint tooling: Pydantic validates well-formed data (e.g., regex-constrained refund fields); SHACL checks JSON shape with per-field minimum/maximum counts; SPARQL queries relationships against the knowledge base; SWRL encodes logical rules defining policy; ODRL and PROV-O address policy, governance, and provenance.
- Onto Explorer (on the Code Supreme AI website, an homage to Coltrane's A Love Supreme) takes a domain description or documents and returns relevant existing ontologies with descriptions and term counts (e.g., 12 related FOAF terms). The PROV ontology contributes three core ideas: entities, activities that generate them, and human or software agents that validate them.

## Results

- A concrete guardrail architecture: input-shape validation before tool execution and semantic output validation after, attachable via model hook events rather than code edits.
- A repeatable ontology-building process: start from agreed definitions (illustrated by the hot-dog-as-sandwich question), borrow established vocabularies, define hierarchies object-oriented style (a customer is a kind of person; an elite customer a kind of both), then enforce constraints with the tool stack above.
- Provenance-bearing relations: because graph relations carry properties, every relation records creator, time, and source.
- Historical framing: agentic AI descends from McCarthy (who coined "artificial intelligence") and Minsky's Society of Mind; ontologies run from Aristotle through Quine's bound-variable criterion to Gruber's definition of an ontology as a formal specification of a shared conceptualization.

## Concepts

neurosymbolic AI, guardrails, agent loop, LLM, hallucination, latent space, embeddings, tool use, stop reason, Böhm–Jacopini theorem, Turing computability, Society of Mind, artificial intelligence (McCarthy), ontology, taxonomy, knowledge graph, Gruber's formal specification of a shared conceptualization, Quine's bound-variable criterion, Aristotle's theory of being, schema.org, FOAF, SKOS, RDFS, domain and range, triple inference, OWL, transitive properties, inverse properties, functional properties, owl:sameAs, entity-relationship diagram vs. knowledge graph relation, provenance, Pydantic, SHACL, SPARQL, SWRL, ODRL, PROV-O, entities/activities/agents (PROV), Onto Explorer, Code Supreme AI, Claude hook events, pre-tool use, post-tool use, expert systems, ontology pick and roll