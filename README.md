# kb-factory

A workspace for exploring **sage-wiki** as the agent-facing knowledge layer
over a corpus of video-transcript summaries. The repo began as a pipeline
that turns YouTube videos into KB entries; that pipeline is now
background machinery. ADR-0001 records the re-scope, and `GLOSSARY.md`
defines the terms used below.

## Layout

- `sage/` — the sage-wiki project: `config.yaml`, `raw/` sources, `wiki/`
  compiled output
- `corpus/` — the corpus: five KB entries produced during the
  sage-wiki trial; mounted read-only into the stack
- `scripts/` — the corpus pipeline (`ingest.sh`, `kb-prompt.md`), parked but
  runnable
- `knowledge_base/` — dated research and trial notes. The OpenCode
  knowledge-base registration (`.opencode/codebase-index.json`) covers
  this directory, not the corpus; the project-wide `/index` indexes the
  whole repo, corpus included
- `GLOSSARY.md` — domain terms; `docs/adr/` — decisions; `docs/agents/` —
  skill configuration

## Sage-wiki

sage-wiki runs as a persistent Docker stack managed by Dockge at
`/home/pete/docker/stacks/sage-wiki`:

- Web UI: http://localhost:3333 (UI and compile worker)
- MCP for agents: http://localhost:3444/sse
- `/v1` API: served on 3333 (the UI port), not on the MCP port

The upstream source reference is `~/src/upstream/xoai/sage-wiki@v0.2.13`.
Embeddings come from local ollama: nomic-embed-text (768 dims, context 2048)
for the OpenCode project indexes, and bge-m3 (8192/1024) for sage-wiki under
its own model name. Stack volumes carry `:z` shared labels; see the round-3
notes in the trial plan for the MCS relabel race.

## Operations

- Run one-off sage commands with the Docker template in the trial plan
  (`--network host`, `:z` mount labels, `ZAI_API_KEY` from
  `~/.zai_api_key`).
- Never write into `corpus/` from sage-wiki: the mount is read-only,
  and the pipeline is the only writer.
- Never run one-shot compile containers while the stack is up (writer
  contention). Drop sources into `sage/raw/` and let the worker compile.
- The "(as heard)" alias table stays manual: GLM entity resolution does not
  propose person-alias pairs.

Known deficiency carried toward the trial verdict: global-query community
selection collapses to one community on corpus-overview questions, so the
digest script that reads all community files directly is the robust
end-user artifact.

## Background: the corpus pipeline

The pipeline turns a YouTube URL into a KB entry: `scripts/ingest.sh` fetches
captions (published tracks first, yt-dlp fallback), condenses them through
the task prompt (`scripts/kb-prompt.md`) combined with the agent-style
payload (`AGENTS.md`), and writes `corpus/<video title>.md` with a
provenance header. The five current entries exist because of the sage-wiki
trial; the pipeline is parked but runnable, and it remains the only way to
grow the corpus.

Requirements: Node.js 24+ with the summarize CLI
(`npm install -g @steipete/summarize`), an authenticated model backend (the
OpenCode CLI by default; a free `OPENROUTER_API_KEY` with `-m free` works
too), and yt-dlp on PATH.

Usage:

```bash
scripts/ingest.sh "https://www.youtube.com/watch?v=VIDEO_ID"
scripts/ingest.sh -m free "https://youtu.be/VIDEO_ID"   # OpenRouter free tier
```

Entries are grounded in the transcript only; names garbled by
auto-captions are flagged
inline as "(as heard: ...)", and enrichment (canonical links, attributions
the video does not state) is a separate manual pass. Pending corpus ideas
live in `knowledge_base/2026-12-20-backlog-candidates.md` for review.

## Notes

- `knowledge_base/2026-12-02-sage-wiki-trial-plan.md`: the trial plan and round
  findings
- `knowledge_base/2026-12-01-knowledge-base-approaches.md`: corpus-capabilities
  research (supersedes the 2026-11-29 reviewed note)
- `knowledge_base/2026-12-20-backlog-candidates.md`: candidate work items distilled
  from the former PLANNING.md, awaiting review
- The 2026-12-16 host cutover moved this repo to `/home/pete/src/kb-factory`;
  the old disk is cold storage, and git history holds the details
