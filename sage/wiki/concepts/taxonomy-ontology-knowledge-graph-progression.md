---
concept: taxonomy-ontology-knowledge-graph-progression
entity_type: concept
aliases: ["ontology building steps"]
sources: ["Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley.md"]
confidence: high
created_at: 2026-12-22T09:16:48Z
---

# Taxonomy → Ontology → Knowledge Graph: A Progression of Structured Knowledge

## Definition

The **taxonomy–ontology–knowledge-graph progression** describes an increasing hierarchy of expressive power in how knowledge can be formally structured:

1. **Taxonomy** — a hierarchical classification of entities into parent–child categories ("is-a" relationships). It answers the question *what kinds of things exist?*
2. **Ontology** — a formal, explicit specification of a shared conceptualization: entity types (classes), relationships, properties, and axioms that constrain how they may be combined. It answers *what can exist and how can it relate?*
3. **Knowledge Graph** — a concrete, populated instance of such a schema: a network of entities (nodes) connected by typed, labeled relationships (edges), often grounded in real-world data. It answers *what actually exists and how is it connected?*

The progression is one of increasing structure, expressiveness, and computability: a taxonomy constrains classification, an ontology adds relational logic and constraints, and a knowledge graph instantiates both with actual data.

## How it works

**Taxonomies** are typically trees or DAGs. Each node is a class; edges are specialization relations. Examples include biological taxonomies and product category trees. Their key property is *subsumption*: a child class inherits the properties of its parent.

**Ontologies** generalize taxonomies by adding:

- **Classes and instances** — types of things and their members.
- **Properties** — datatype properties (attributes, e.g. `hasAge`) and object properties (relations, e.g. `worksFor`).
- **Axioms and constraints** — logical rules such as domain/range restrictions, cardinality constraints, disjointness, and transitivity.
- Standard formalisms include RDF/RDFS, OWL (Web Ontology Language), and description logics. OWL ontologies are machine-interpretable, enabling automated reasoning (classification, consistency checking, subsumption inference).

**Knowledge graphs** populate the ontological schema with triples — `(subject, predicate, object)` statements — forming a labeled graph queryable via SPARQL or graph databases. Reasoners can then derive implicit facts from explicit ones (e.g., if `Alice worksFor ACME` and `ACME` `isA` `Company`, the ontology may license further inferences).

In the context of LLM-based systems, this progression provides the semantic scaffolding that turns free-form model output into *validated, structured knowledge*. An LLM may generate plausible text, but only a formal schema can determine whether that output is *well-formed and consistent* — see [[output-semantic-validation]] and [[input-validation-before-tool-execution]].

## Variants

- **Lightweight ontologies**: SKOS (thesauri, controlled vocabularies), RDFS-only schemas — closer to rich taxonomies.
- **Expressive ontologies**: OWL 2 DL with description-logic reasoning; SHACL or OWL constraints for validation.
- **Property graphs**: Neo4j-style graphs with properties on nodes/edges, trading formal semantics for developer ergonomics.
- **Enterprise knowledge graphs**: schema.org, Wikidata, Google Knowledge Graph — large-scale, population-driven graphs with partial ontological rigor.
- **Ontologies-as-guardrails for agents**: in agentic LLM systems, an ontology acts as a schema contract that agent actions and tool calls must satisfy — constraining the otherwise unbounded agent loop (see [[agent-loop-turing-completeness]]).

## Trade-offs

- **Expressiveness vs. tractability**: highly expressive OWL profiles make reasoning computationally expensive or undecidable; lightweight schemas scale better but infer less.
- **Modeling cost**: building and maintaining a good ontology requires domain expertise and ongoing governance; graphs drift if the schema is not enforced.
- **Rigidity vs. flexibility**: strict constraints catch errors (crucial when [[hallucination-as-intrinsic-property]] means an LLM may confidently emit invalid facts), but can reject legitimate novel cases.
- **A knowledge graph is not a substitute for a database**: like the distinction captured in [[llm-not-a-database]], graphs optimize for relationship traversal and semantics, not transactional storage; choosing the wrong abstraction yields poor guarantees.
- **The progression is cumulative but not automatic**: a knowledge graph without an ontology is just data; an ontology without validation logic cannot act as a guardrail for [[agents-require-logical-constraints]].

## See also

- [[agent-loop-turing-completeness]]
- [[agents-require-logical-constraints]]
- [[hallucination-as-intrinsic-property]]
- [[input-validation-before-tool-execution]]
- [[llm-not-a-database]]
- [[output-semantic-validation]]