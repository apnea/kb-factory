---
concept: input-validation-before-tool-execution
entity_type: technique
aliases: []
sources: ["Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley.md"]
confidence: high
created_at: 2026-12-22T09:16:49Z
---

# Input Validation Before Tool Execution

## Definition

**Input validation before tool execution** is a defensive design pattern in agentic LLM systems: before an agent's chosen tool call is dispatched, its arguments are programmatically checked against a formal schema or ontology (types, ranges, required fields, semantic constraints). Invalid inputs are rejected before execution, so malformed or hallucinated parameters can never reach real systems — databases, APIs, file systems, or payment services.

## How it works

An agent loop typically proceeds: user request → LLM reasoning → tool call → execution → observation. Validation is inserted between "tool call" and "execution":

1. **Schema declaration.** Every tool exposes a machine-readable contract, e.g. a JSON Schema or an ontology-derived specification, defining parameter names, datatypes, cardinalities, value ranges, and inter-field constraints (e.g., `endDate >= startDate`).
2. **Interception.** The runtime parses the LLM's emitted tool call. LLMs emit text; the harness is responsible for parsing arguments (often JSON) and may need to handle truncated or malformed payloads.
3. **Syntactic checks.** Types, required fields, enum membership, format checks (dates, URIs), numeric bounds.
4. **Semantic checks.** Cross-field consistency, referential integrity (does this record ID exist?), and business rules — the layer where ontologies shine, since shared vocabularies make constraints explicit and reusable.
5. **Fail closed.** On violation, execution is blocked; a structured error is fed back to the LLM as an observation so it can correct and retry (bounded retries recommended to avoid loops).

This grounds the loop: even though the LLM's output is probabilistic, the boundary into side-effecting systems remains deterministic and rule-governed.

## Variants

- **JSON Schema / OpenAPI validation** — standard structural contracts for function calling.
- **Ontology- and SHACL-based validation** — constraints expressed over a shared vocabulary (OWL/RDF + SHACL shapes), enabling richer semantic checks than flat schemas. See [[taxonomy-ontology-knowledge-graph-progression]].
- **Type-checked SDKs** — tool wrappers in strongly typed languages (Pydantic models, Zod schemas) that reject invalid arguments at construction time.
- **Allowlists and enumerations** — restricting parameters to known-good sets (e.g., whitelisted table names) rather than open strings.
- **Staged execution** — dry-run or sandboxed execution to validate effects before committing.
- **Paired output validation** — the symmetric pattern of checking tool *results* before they re-enter the model context; see [[output-semantic-validation]].

## Trade-offs

- **Retry loops.** Invalid calls consume tokens and latency; LLMs may fail repeatedly on the same constraint. Cap retries and provide informative error messages.
- **Coverage limits.** Structural validation catches malformed arguments but not semantically wrong-but-well-formed ones (a valid ID for the wrong customer). Deeper checks require domain knowledge and data lookups.
- **Rigidity vs. flexibility.** Overly strict schemas can block legitimate but unusual tasks; evolving tools means maintaining contracts.
- **Not a substitute for authorization.** Input validation complements, but does not replace, permission checks, parameterized queries, and sandboxing at execution time.
- **Parsing fragility.** LLM output may need repair (JSON fixing) before validation can even run.

Fundamentally, this pattern reflects a core insight: because hallucination is an intrinsic property of generative models, systems that act on their outputs must impose logical constraints at the boundary — the LLM proposes, the validator disposes.

## See also

- [[agent-loop-turing-completeness]]
- [[agents-require-logical-constraints]]
- [[hallucination-as-intrinsic-property]]
- [[llm-not-a-database]]
- [[output-semantic-validation]]
- [[taxonomy-ontology-knowledge-graph-progression]]