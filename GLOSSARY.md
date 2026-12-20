# kb-factory

A workspace for exploring **sage-wiki** as the agent-facing knowledge layer
over a corpus of video-transcript summaries (see
[ADR-0001](docs/adr/0001-rescope-as-sage-wiki-workspace.md)). The repo hosts
the **corpus**, the **pipeline** that produces it, and the sage-wiki project
that compiles over it.

## Language

**Corpus**:
The full set of **KB entries**; produced by the **pipeline**, consumed
read-only by **sage-wiki**.
_Avoid_: knowledge base, the KB, the data

**KB entry**:
One markdown file summarizing one video: a condensed transcript with a
provenance header and a "People and Artifacts Referenced" section.
_Avoid_: article, document, note

**Pipeline**:
The ingest machinery that turns a YouTube video into a **KB entry**.
_Avoid_: the factory, ingest (as a noun)

**sage-wiki**:
The agent-facing knowledge layer: a compiled wiki over the **corpus** with
an MCP endpoint for agents, run as a persistent Docker stack.
_Avoid_: sage, the wiki

**Trial**:
The staged evaluation of **sage-wiki** over the **corpus** (trial plan of
2026-12-02) whose verdict decides whether sage-wiki stays as the knowledge
layer.
_Avoid_: experiment, pilot
