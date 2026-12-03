---
concept: bohm-jacopini-theorem
entity_type: concept
aliases: ["sequence conditionals loops suffice for Turing computability", "structured program theorem"]
sources: ["../corpus/Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley.md"]
confidence: high
created_at: 2026-12-02T18:22:00Z
---

# Böhm–Jacopini Theorem

## Definition

The **Böhm–Jacopini theorem** (Corrado Böhm and Giuseppe Jacopini, 1966) states that any computable function can be expressed using only three control structures:

1. **Sequence** — statements executed one after another,
2. **Selection** — conditionals (`if`/`then`/`else`),
3. **Iteration** — loops (`while`).

Equivalently, any program written with arbitrary jumps (`goto`) or an arbitrary flowchart can be mechanically transformed into a *structured* program using only these three constructs. The result is the theoretical foundation of structured programming and is also known as the **structured program theorem**.

In the context of LLM agents — notably in Frank Coyle's UC Berkeley talk "Ontologies as Guardrails for Agents" — the theorem explains why the [[agent-loop]] is so consequential: because sequence, conditionals, and loops are sufficient for Turing computability, an agent framework that hands the model control over loop decisions gives the model *the power to compute anything computable*. Since the model is a probabilistic component that stores no facts ([[llm-not-a-database]]), that power is precisely why logical guardrails are needed around it (see [[neurosymbolic-ai]]).

## How it works

### Original proof

Böhm and Jacopini's 1966 paper, *"Flow diagrams, Turing machines and languages with only two formation rules"* (Communications of the ACM), works on a flowchart language. The proof is constructive: an arbitrary flowchart is simulated by introducing auxiliary boolean/integer variables ("flags") that record which edge the original program *would have* followed. The structured equivalent takes the shape of an outer `while` loop containing a multi-way conditional that dispatches on the current flag state to execute the corresponding block. In effect, the program counter becomes an ordinary data variable, and control flow becomes data flow.

An earlier result by Böhm (1964) is even stronger: a single loop equipped with a single conditional jump — a language with only two formation rules — suffices to compute any computable function.

### Connection to the agent loop

Coyle applies the theorem directly to modern agent architectures. A typical agent wrapper is a Python `while` loop keyed on the model's stop reason — finished, out of tokens, or requesting a tool use. Each iteration the model chooses a tool and its parameters, the code executes the tool, and the result is fed back for the model to word a reply. Because the LLM decides the branch and loop behavior, the model is not merely a text generator but the control logic of a Turing-complete machine.

This reframes the guardrail problem:

- A tool call can be **syntactically valid** while still **semantically violating the domain** (a well-formed call with a nonsensical parameter combination).
- Since the loop grants universal compute power, errors in a probabilistic component (see [[llm-hallucination]]) propagate through arbitrary control flow rather than terminating in a single bad answer.
- Guardrails therefore slot into the data flow between loop steps: validate the *shape* of tool inputs before execution ([[tool-call-validation]]), and check tool *outputs* against the semantics of the task before returning them to the model ([[output-semantic-validation]]). Frontier models expose these as hook points — e.g., Claude fires session start/end, user prompt submit, permission request, pre-tool use, and post-tool use events.

Coyle also cites practitioners (Boris Cherny: "my job is to write loops"; Peter Steinberger of OpenClaw on designing loops that prompt agents) to underline that the loop is now the primary unit of software engineering work. His concern is anthropocentric: people worry about agents because *humans* are the ones using the loops.

## Variants

- **Structured program theorem** — the common synonym, often attributed jointly to Böhm–Jacopini and popularized by Dijkstra's 1968 letter *"Go To Statement Considered Harmful."*
- **Böhm's 1964 result** — an even more minimal formulation: one loop plus one conditional jump suffices ("two formation rules").
- **Ashcroft–Manna (1971) and Kosaraju (1974)** — refinements showing under what conditions `goto` can be eliminated *without* adding auxiliary variables, addressing the inelegance of the original constructive proof.
- **LOOP and WHILE program formalisms** (Meyer–Ritchie) — related theoretical models: LOOP programs compute exactly the primitive recursive functions; adding a WHILE construct yields Turing completeness, mirroring the theorem's insight that iteration is the decisive ingredient.
- **Broader control primitives** — recursion, coroutines, and exceptions extend the basic three but are reducible to them (or to each other); functional-programming formulations replace loops with recursion, which is equivalent in expressive power.
- **Minimal instruction-set machines** (e.g., one-instruction set computers, OISC) — a different line of work achieving universality through even more radical minimality.

## Trade-offs

- **Expressiveness ≠ clarity.** The constructive transformation preserves behavior but can introduce flag variables, code duplication, and deeply nested dispatch that is harder to read than the original unstructured flow. Donald Knuth's 1974 critique ("Structured Programming with `go to` Statements") documented cases where `goto` is genuinely clearer — the theorem guarantees *possibility*, not *quality*.
- **Expressiveness ≠ efficiency.** The flag-simulation encoding adds runtime overhead and obscures optimization opportunities; structured form is a representational choice, not a performance guarantee.
- **Turing completeness is double-edged for agents.** Because the theorem implies the agent loop can compute anything computable, no pre-deployed validator can fully certify an arbitrary agent run: the halting problem and undecidability of general semantic properties bound what global proofs can guarantee. Guardrails such as ontology-based constraints (see [[ontology-guardrails]]) are therefore *point-wise* — enforced per tool call at pre-tool-use and post-tool-use hooks — rather than proofs over entire executions.
- **Guardrails presuppose construction work.** Point-wise constraints only work if the domain's rules exist in machine-readable form. Coyle's remedy is the ontology ladder — taxonomy, ontology, knowledge graph, enforced rules — built by [[ontology-construction]] (borrowing from schema.org, FOAF, SKOS, and the organization's own process knowledge), so the guardrail's strength is bounded by the quality of that constructed specification.
- **Probabilistic core, deterministic harness.** The theorem's promise assumes a correct controller. When the controller is an LLM with no stored facts — Coyle's "brain in a box" whose outputs are inherently probabilistic — the universal loop amplifies stochastic error, which is the core argument for the neurosymbolic design: probabilistic reasoning on the inside, logical constraints on the outside.
- **Human factors.** As Coyle notes, concern about agents stems from humans being the ones using the loops; structured control flow concentrates discretionary power at each iteration boundary, which is exactly where validation hooks are placed.

## See also

- [[agent-loop]]
- [[llm-hallucination]]
- [[llm-not-a-database]]
- [[neurosymbolic-ai]]
- [[ontology-construction]]
- [[ontology-guardrails]]
- [[output-semantic-validation]]
- [[tool-call-validation]]