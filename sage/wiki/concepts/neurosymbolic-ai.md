---
concept: neurosymbolic-ai
entity_type: concept
aliases: ["neuro-symbolic AI", "probabilistic reasoning on the inside, logical constraints on the outside"]
sources: ["../corpus/Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley.md"]
confidence: medium
created_at: 2026-12-02T18:21:28Z
---

# Neurosymbolic AI

## Definition

Neurosymbolic AI is an architecture that combines neural, probabilistic components (typically large language models) with symbolic, logical components (rules, ontologies, constraints) so that the strengths of each compensate for the weaknesses of the other. In the formulation Frank Coyle gives in his talk *Ontologies as Guardrails for Agents*, it is "probabilistic reasoning on the inside, logical constraints on the outside": the neural model generates behavior, while deterministic logical systems constrain and validate it.

The core motivation is that a neural model can produce output that is *locally* valid — a well-formed tool call, a fluent sentence — while still being *globally* wrong, violating the rules of the domain it operates in. An agent can emit a perfectly valid tool call and still break the domain's rules. Logical constraints wrapped around the model catch those violations that the model itself cannot, because the model stores no facts and operates probabilistically.

Coyle frames the field as the convergence of two intellectual lineages: agentic AI descending from John McCarthy (who coined "artificial intelligence") and Marvin Minsky's *Society of Mind*, and ontologies running from Aristotle's theory of being, through Quine's bound-variable criterion, to Gruber's definition of an ontology as a formal specification of a shared conceptualization. Neurosymbolic AI is the point where these traditions meet.

## How it works

### The problem: probabilistic generation without domain knowledge

An LLM is not a database — see [[llm-not-a-database]]. As Coyle puts it, it is "a brain in a box, tokens in, tokens out." Internally, a prompt becomes embedding vectors — 4,096 numbers, points in a latent space — from which the model decides what the user most plausibly wants. Because generation is probabilistic, [[llm-hallucination]] is not a bug to be eliminated but an intrinsic property of the system — "hallucinations are not a flaw, they're part of the system." This means the model cannot itself guarantee conformance to domain rules.

At the same time, the model gains enormous power when placed in an [[agent-loop]]. By the [[bohm-jacopini-theorem]], sequence, conditionals, and loops suffice for Turing computability; handing the model control over loops lets it compute anything computable. Practitioners like Boris Cherny describe their job as writing loops, and Coyle notes that people are concerned precisely because humans are the ones using the loops. That power without constraints is what motivates wrapping the model in logic.

### The solution: constraint points in the loop

In an agent system, Python code surrounds the model. A wrapper tokenizes the user's prompt, supplies the list of available tools, and asks the model what to do — the wrapper has no idea what the user means. The model returns a tool choice with parameters; the code executes it; the result feeds back; the model words the final reply. Read as a data flow, this loop exposes natural guardrail slots *between* its steps:

- **Pre-tool-use validation** — before execution, check the shape and semantics of the input going into the tool (see [[tool-call-validation]]).
- **Post-tool-use validation** — after the tool runs, examine the output against the semantics of the task before returning it (see [[output-semantic-validation]]).
- **Loop control** — the while loop keys on the model's stop reason (finished, out of tokens, requesting tool use); unless a tool is requested, exit.

Frontier models expose these points as hooks. Claude, for example, fires session start/end, user prompt submit, permission request, pre-tool use, and post-tool use events, so validation handlers attach without editing agent code — though the hook APIs shift over time.

### The symbolic layer: an ontology stack

The logical constraints are grounded in an ontology stack, built in ascending layers (see [[ontology-construction]]):

1. **Taxonomy** — agree on glossary terms and synonyms. Coyle's example: is a hot dog a sandwich? Ontology building starts with agreed definitions.
2. **Ontology** — classes and attributes that enable reasoning.
3. **Knowledge graph** — the actual facts of the domain.
4. **Guardrails** — enforced constraints and rules derived from the layers below.

At validation time, a tool call that is syntactically valid can be checked against the ontology: does this customer exist in the knowledge graph? Is this state transition permitted by the class rules? See [[ontology-guardrails]] for the full guardrail architecture.

### Knowledge reuse

Coyle advises borrowing before inventing: schema.org defines orders and customers, FOAF models social networks, and SKOS arranges concepts. This inverts the classic expert-systems failure mode — expert