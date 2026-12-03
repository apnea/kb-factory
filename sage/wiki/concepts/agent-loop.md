---
concept: agent-loop
entity_type: concept
aliases: ["model control of loops enables general computation"]
sources: ["../corpus/Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley.md"]
confidence: medium
created_at: 2026-12-02T18:22:15Z
---

# Agent Loop

*Also known as: agentic loop, model-controlled loop.*

## Definition

The **agent loop** is the programmatic control structure that surrounds a large language model and turns it from a stateless text generator into an agent capable of acting and computing. A software wrapper repeatedly feeds the model the user's request together with a list of available tools, receives either a final answer or a tool choice with parameters, executes the chosen tool, and feeds the result back — cycling until the model signals it is finished.

The loop is what gives the model its power. Per the [[bohm-jacopini-theorem]], sequence, conditionals, and loops suffice for Turing computability; by handing the model control of a loop, the wrapper gives it the power to compute anything computable. As Frank Coyle (UC Berkeley) puts it, the LLM itself is a "brain in a box, tokens in, tokens out" — the loop is what makes that brain powerful, and what makes its behavior consequential enough to warrant guardrails.

## How it works

Coyle describes the loop as a Python wrapper around the model, best read as a **data flow** with discrete steps:

1. **Tokenize and submit.** The wrapper tokenizes the user's prompt and feeds it to the model along with the list of available tools. The wrapper has no idea what the user means — deciding intent is the model's job.
2. **Model responds.** The model returns either a final answer or a tool choice with parameters.
3. **Tool execution.** The code runs the selected tool.
4. **Feedback.** The result is fed back into the model, which either requests another tool or composes the final reply.

The `while` loop keys on the model's **stop reason**, which falls into three cases:

- **finished** — the model believes the task is complete, so the loop exits;
- **out of tokens** — the budget is exhausted;
- **tool use requested** — the model wants a tool, and the cycle continues.

Unless the model requests a tool, the loop exits.

### Guardrail points

Read as a data flow, the loop exposes natural seams where guardrails slot in *between* steps:

- **Pre-tool use:** validate the shape of the input going into the tool ([[tool-call-validation]]).
- **Post-tool use:** examine the tool's output against the semantics of the task before returning it to the model ([[output-semantic-validation]]).
- **Entry and exit points:** the prompt submission, permission requests, and session boundaries.

Frontier models expose these points as **hooks**. Claude, for example, fires events for session start and end, user prompt submit, permission request, pre-tool use, and post-tool use, letting handlers attach to the loop without editing its