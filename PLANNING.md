# Planning

## Current State

2026-12-16 host cutover: the machine install moved off the old nvme disk
(now udisks-mounted at /run/media/pete/fedora) onto the current LUKS /home.
This repo now lives canonically at /home/pete/src/kb-factory (rsync-verified
copy; the old-disk copy is renamed kb-factory.pre-cutover-20261216 as a cold
snapshot). The sage-wiki stack definition was copied to
/home/pete/docker/stacks/sage-wiki and restarted; compose mounts resolve to
/home/pete/src/kb-factory/{sage,knowledge_base} (verified via docker inspect).
Serving verified: UI 200 at localhost:3333, MCP SSE at localhost:3444/sse,
/v1 API on the UI port returns 60 concepts — note the /v1 routes live on
3333, not the MCP port. sage-trial's unique leftovers (events/, usage.jsonl)
are archived in-repo at sage/archive/sage-trial/. The old disk is cold
storage: sage-trial, sage-trial-backup, the entire old docker tree, and the
retired arr/dash/jelly/qbit stacks.

Sage-wiki runs as a persistent Docker stack (Dockge:
/home/pete/docker/stacks/sage-wiki): web UI at http://localhost:3333 (UI +
compile worker), MCP for agents at http://localhost:3444/sse. The
sage-wiki project now lives IN this repo at sage/ (config.yaml, wiki/
compiled output, raw/; .sage store gitignored) — migrated 2026-12-03
from ~/src/sage-trial (that dir and the apnea/sage-trial GitHub repo are
archived; a full pre-migration backup sits in
~/src/sage-trial-backup/ — that is /run/media/pete/fedora/home/pete/src/sage-trial-backup/
on the old (cold-storage) disk). Source reference:
~/src/upstream/xoai/sage-wiki@v0.2.13. Embedding
isolation restored 2026-12-03 (user-approved repair): ollama serves
nomic-embed-text (768/2048, the original build — used by the user's 26
OpenCode project indexes) and bge-m3 (8192/1024, sage-wiki's embed model
under its own name); stack volumes use `:z` shared labels — see trial doc
round-3 notes for the MCS relabel race. Steps 1-4
done 2026-12-02 (triples produce evidenced edges; see
notes/2026-12-02-sage-wiki-trial-plan.md for round-2 findings). Next
steps: (a) wire the MCP endpoint into OpenCode's config and test agent
tool calls; (b) user reviews the 15 pending entity-resolution proposals
(`ontology resolve --review`); (c) step 6 computational-access probe —
v0.2.13 /v1 has entities/ontology/graph/provenance/query routes (see
round-3 findings in the trial doc); SQLite read-only remains the
bulk-analysis fallback; (d) step 7 second KB under `hub`. Known
deficiency to carry into the verdict: global-query community selection
collapses to one community on corpus-overview questions — the digest
script reading all community files directly is the robust end-user
artifact. Also
pending: the "(as heard)" alias table stays manual — GLM resolution does
not propose person-alias pairs. Run commands with the Docker template in
the plan doc (`--network host`, `:Z` mounts, key in `~/.zai_api_key`).
One-shot `compile` containers must not run while the stack is up (writer
contention) — drop sources and let the worker compile. Never write into
`knowledge_base/` from sage-wiki; it is mounted read-only. Corpus
context: notes/2026-12-01-knowledge-base-approaches.md.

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
- **Sage-wiki trial.** Evaluate sage-wiki as the agent-facing knowledge
  layer over the corpus, per
  notes/2026-12-02-sage-wiki-trial-plan.md. Trial project lives at
  `~/src/sage-trial/` (Docker image v0.2.13, z.ai coding endpoint for
  language models, local Ollama for embeddings, this repo's
  `knowledge_base/` mounted read-only). Steps 1-2 (install, project setup)
  are done; step 3 is the first compile and needs `ZAI_API_KEY` exported.

## Done

### 2026-12-02

- Wrote notes/2026-12-02-sage-wiki-trial-plan.md and executed its steps 1-2:
  pulled ghcr.io/xoai/sage-wiki:v0.2.13, initialized ~/src/sage-trial/ with
  config validated via doctor (embedding resolves to
  ollama/nomic-embed-text over --network host; SELinux :Z relabels required
  on both mounts).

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
