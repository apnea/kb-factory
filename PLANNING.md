# Planning

## Future Enhancements

- **Knowledge graph view.** Parse the "People and Artifacts Referenced"
  sections of all entries into an entity graph (person to artifact to video)
  and render it, for example as an interactive HTML force-directed graph or a
  generated Mermaid diagram, so connections across videos become visible.
- **Knowledge cloud digest.** Periodically generate a one-page distillation of
  the whole knowledge base: clustered themes, key entities, and a term cloud
  derived from the entries, so the collection has a single overview artifact.
- **Index-powered queries.** A `scripts/ask.sh` that retrieves relevant
  entries from the semantic index (`.opencode/index`) and answers questions
  with citations back to specific entries.
- **Overlap detection.** Before ingesting a new video, query the index for
  semantically similar existing entries to flag duplicate coverage or merge
  candidates.
- **Channel and playlist ingest.** Bulk mode for a channel or playlist, with
  per-channel digests and incremental skipping of already-ingested videos.
- **Verification pass.** Automatically verify "(as heard)" names against the
  web and patch entries with confirmed canonical names and links.
- **Static-site export.** Publish `knowledge_base/` as a browsable site with
  search, for example via GitHub Pages.

## Done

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
