# Planning

## Future Enhancements

- **Knowledge graph view.** Parse the "People and Artifacts Referenced"
  sections of all entries into an entity graph (person to artifact to video)
  and render it as an interactive HTML force-directed graph with pyvis, fed
  by per-entry entity sidecars (JSON or YAML) written at ingest. Stage 1 in
  notes/2026-11-29-knowledge-base-approaches.reviewed.md.
- **Knowledge cloud digest.** Periodically generate a one-page distillation of
  the whole knowledge base: theme clusters from Leiden communities while the
  corpus is small, key entities ranked by degree, a term cloud from YAKE or
  KeyBERT, and one LLM summary pass through the OpenCode backend, so the
  collection has a single overview artifact.
- **Index-powered queries.** A `scripts/ask.sh` that retrieves relevant
  entries from the semantic index (`.opencode/index`) and answers questions
  with citations back to specific entries.
- **Overlap detection.** Before ingesting a new video, query the index for
  semantically similar existing entries to flag duplicate coverage or merge
  candidates. Entry-to-entry similarity over the existing embeddings covers
  this without topic modeling.
- **Channel and playlist ingest.** Bulk mode for a channel or playlist, with
  per-channel digests and incremental skipping of already-ingested videos.
- **Verification pass.** Automatically verify "(as heard)" names against the
  web and patch entries with confirmed canonical names and links. Shares the
  alias table with entity resolution; Splink is the candidate tool if
  probabilistic matching is needed at scale.
- **Static-site export.** Publish `knowledge_base/` as a browsable site with
  search, for example via GitHub Pages.

## Done

### 2026-11-30

- Researched knowledge-base capabilities (knowledge cloud, clustered themes,
  key entities) and wrote
  notes/2026-11-29-knowledge-base-approaches.reviewed.md: the GraphRAG
  pipeline as the template, a currency check finding GraphRAG no longer the
  leading method (LazyGraphRAG and LightRAG are the stage-three candidates),
  verified tool tables, and a staged plan keyed to corpus size.
- Ran the style-review audit and polish pass on the research note (21
  findings; 3 remain as deliberate departures), producing the reviewed
  version, which supersedes the unreviewed note.

### 2026-11-29

- Replaced the tactiq web-tool workflow with `scripts/ingest.sh`:
  summarize for caption fetch and condensing, OpenCode (Z.ai GLM coding plan)
  as the model backend.
- Added the runtime prompt combination of the task prompt
  (`scripts/kb-prompt.md`) with the agent-style payload (`AGENTS.md`), so
  rule updates flow into future ingests automatically.
- Regenerated both entries through the combined prompt; verified the style
  rules took hold (no em dashes or contractions, title-case headings).
- Published the repo as github.com/apnea/kb-factory (public).
- Registered `knowledge_base/` for semantic search and indexed it
  (8 files, 15 chunks).
