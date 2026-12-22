---
source: ../corpus/Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley.md
source_type: article
source_hash: sha256:7f94b1d3660912d91eda14b45d1af248326cc939144f6eb6e2e3a6e65ecb2ff0
context_hash: a14c8f9fab6f58bb
compiled_at: 2026-12-22T09:14:53Z
chunk_count: 1
---

# Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley

## Key claims
- An LLM agent can emit a valid tool call that still violates domain rules; probabilistic models need logical constraints wrapped around them.
- The combination of neural and logical elements is "neurosymbolic AI": probabilistic reasoning on the inside, logical constraints on the outside.
- LLMs store no facts and are not databases; hallucinations are inherent to probabilistic systems, not a fixable flaw.
- Giving models control of loops (sequence, conditionals, loops suffice for Turing computability per Böhm and Jacopini) makes agents computationally powerful, which raises safety concerns.
- Guardrails should be placed inside the agent loop at defined data-flow points: input validation before a tool runs and output validation against task semantics afterward.
- Ontology building proceeds in steps: taxonomy (shared definitions) → ontology (classes and attributes) → knowledge graph (domain facts) → enforced guardrails (rules and constraints).
- Practitioners should reuse existing ontologies (schema.org, FOAF, SKOS) rather than inventing new ones; organizational expertise supplies rules top-down or bottom-up from customer terms.
- Knowledge graph relations are entities with properties, enabling provenance tracking on every relation, unlike bare entity-relationship links.

## Methodology
- Conceptual framing of the agent loop (tokenize prompt → model chooses tool with parameters → code executes tool → result fed back → model words reply) read as a data flow with guardrail insertion points between steps.
- Reference to frontier model hook systems (e.g., Claude's session start/end, prompt submit, permission, pre/post tool use events) as practical attachment points for handlers.
- Layered construction of ontologies using RDFS (domain/range typing inferring triples), OWL (transitive, inverse, functional properties, owl:sameAs merging), and knowledge graphs.
- Demonstration of a constraint toolchain: Pydantic (well-formed data, regex fields), SHACL (shape/count constraints on JSON), SPARQL (relationship queries), SWRL (logical policy rules), plus ODRL and PROV-O for policy, governance, and provenance.
- Presentation of the speaker's Onto Explorer tool (Code Supreme AI), which maps a domain description to relevant existing ontologies with term counts.

## Results
- A practical architecture for safe agents: neurosymbolic design with hooks at loop boundaries, validated inputs and outputs, and ontology-backed rules.
- A reusable pipeline: borrow ontologies, build hierarchies and typed relations, attach constraints via Pydantic/SHACL/SPARQL/SWRL, and track provenance (entities, activities, agents).
- The claim that this inverts the failed expert-systems scaling problem: expertise remains in the organization, which supplies its own rules.

## Concepts
neurosymbolic AI, guardrails, agent loop, taxonomy, ontology, knowledge graph, latent space, hallucination, Turing computability, Böhm–Jacopini theorem, Society of Mind, Gruber's definition of ontology, tool calls, hooks (pre/post tool use), schema.org, FOAF, SKOS, provenance ontology (PROV-O), RDFS, domain and range, OWL, transitive properties, inverse properties, functional properties, owl:sameAs, Pydantic, SHACL, SPARQL, SWRL, ODRL, Onto Explorer, shared conceptualization, bound-variable criterion (Quine)