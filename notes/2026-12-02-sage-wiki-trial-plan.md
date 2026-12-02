# Sage-Wiki Trial Plan

Date: 2026-12-02. Companion to notes/2026-12-01-knowledge-base-approaches.md,
which concluded that no finished product ships this repository's goal (a
periodic one-page digest with theme clusters, ranked entities, and a term
cloud over a plain markdown corpus) and that sage-wiki is the nearest
adoptable system. This document fixes the trial's parameters so execution is
mechanical.

## Refined Requirements

1. Capture stays with the existing ingest pipeline (`ingest.sh` through
   OpenCode), extensible to other input types. Any trial tool must not take
   ownership of `knowledge_base/`.
2. The knowledge base must serve both a human (browse, search) and agents
   (MCP tools), from the same store.
3. Computational work on the artifacts (knowledge cloud, community
   analyses, graph analyses) must remain possible, ideally without coupling
   to unstable internals.

## Verified Product Facts (docs fetched 2026-12-02)

- sage-wiki (xoai/sage-wiki, MIT, Go, pre-1.0): documents compile to an
  interlinked wiki plus a typed entity graph; humans read Obsidian-native
  markdown, TUI, or web UI; agents query 19 MCP tools over stdio or SSE.
- External read-only source roots: `sources[].path` may be an absolute path
  with `read_only: true`; sage-wiki reads in place and never writes there.
- Entity resolution links surface variants review-gated and reversibly
  (`auto_apply_threshold: 1.0` queues every proposal; `--unlink` is exact).
- Community detection (opt-in) writes cached per-community markdown to
  `wiki/communities/` and answers corpus-level questions by map-reduce.
- Triple extraction (opt-in) adds one LLM call per compiled document and
  produces edges carrying evidence span, confidence, and source document.
- No bulk graph export command was found in the README, graph-memory guide,
  or configuration reference; bulk analysis means bounded query surfaces,
  the `/v1` REST API, or read-only SQLite access.
- Latest release at planning time: v0.2.13 (2026-10-25). The project is
  pre-1.0; config and tool schemas can change in any release.

## Decisions

- Runtime: Docker, image `ghcr.io/xoai/sage-wiki:v0.2.13`, pinned.
- Language models: z.ai GLM Coding Plan over the OpenAI-compatible coding
  endpoint `https://api.z.ai/api/coding/paas/v4` with `${ZAI_API_KEY}`.
  `glm-5.3-flash` for summarize, extract, and lint; `glm-5.3` reserved for
  write and query if quality demands.
- Embeddings: local Ollama container (`http://host.docker.internal:11434`,
  model `nomic-embed-text`), configured through sage-wiki's separate `embed:`
  block. z.ai's documented API serves chat models only, so vectors stay
  local.
- Trial project: `~/src/sage-trial/`, sibling to this repository, so no
  trial artifacts land in kb-factory. The corpus mounts read-only at
  `/corpus` in the container and is declared `read_only: true`.
- Multi-KB: each knowledge base is a project directory; one long-running
  container serves all of them over REST+MCP via `--workspace-root`, and
  `hub` federates cross-KB search. Graphs stay separate by design, which
  matches the plan for unrelated corpora (AI, health/nutrition).

## Steps

Status after the 2026-12-02 session: steps 1-2 complete (see Execution
Notes); step 3 is next and needs `ZAI_API_KEY` exported in the shell.

1. [x] Pull the pinned image.
2. [x] Initialize `~/src/sage-trial/`; write `config.yaml` (z.ai api block,
   Ollama embed block, `/corpus` external read-only source); validate with
   `status`/`doctor`.
3. [ ] First compile: `compile --estimate`, then compile the four current
   entries. Inspect `wiki/summaries/` and `wiki/concepts/`; specifically
   check handling of "(as heard)" alias marks.
4. [x] Graph passes incrementally: triples; resolution at threshold 1.0 with
   alias pairs fed through `resolve --review` by hand; communities.
   (2026-12-02: triples produce evidenced edges — evidence span, confidence,
   source_doc, bi-temporal validity; review workflow exercised: 2 applies,
   1 reject, 15 proposals pending user review; 3 community summaries in
   wiki/communities/. GLM did not propose the "(as heard)" person aliases —
   they stay with the sidecar alias table, as predicted.)
5. Interaction: web UI on loopback for the human; MCP (stdio through
   `docker run -i`, or SSE) wired into OpenCode; test `wiki_search`,
   `wiki_graph_query`, `wiki_query`.
6. Computational access, time-boxed: `/v1` REST from Python, bounded
   `ontology query`, read-only SQLite inspection. Verdict: is bulk export
   for own Leiden/centrality/term-cloud work practical?
7. Second KB (health/nutrition) with sample docs, both under `hub`; confirm
   cross-search with graph separation.
8. Verdict note in `notes/`, scoring four gates: extraction quality,
   agent UX, extensibility, multi-KB story.

## Decision Gates

Adopt sage-wiki as the agent-facing query layer (one rebuildable view over
the markdown corpus) if: extraction quality on transcript summaries is
usable; MCP interaction works from OpenCode; bulk analysis is feasible
without schema coupling that pre-1.0 churn would break; and the multi-KB
story holds. The sidecar alias-table plan in the 2026-12-01 note proceeds
regardless: sage-wiki's LLM-proposal resolution does not harvest the
corpus's deterministic "(as heard)" pairs.

## Execution Notes (2026-12-02, steps 1-2 done)

- Image `ghcr.io/xoai/sage-wiki:v0.2.13` pulled (digest sha256:bcb24bbe).
- Host is SELinux-enforcing; all volume mounts need `:Z` relabel (this
  relabeled `~/src/sage-trial` and `kb-factory/knowledge_base`; contents
  untouched).
- v0.2.13's Ollama embedder probes hardcoded `localhost:11434` from inside
  the container, and the explicit `embed:` config path requires an API key
  (source: internal/embed/embed.go, Tier 0/Tier 2 cascade). Fix: run with
  `--network host`, which also exposes serve port 3333 directly.
- Validated state: config loads, both source roots seen, embedding resolves
  as `ollama/nomic-embed-text (768-dim)`; the only remaining doctor error
  is the empty `ZAI_API_KEY`, expected until compile.
- `compiler.auto_commit` disabled for the trial.
- Post-compile fix (2026-12-02): once `ZAI_API_KEY` is exported, an
  `embed:` block naming a model activates the Tier-0 APIEmbedder, which
  posts to OpenAI-style `/embeddings` and 404s against Ollama. The block
  was removed; Tier-2 auto-detection (built-in OllamaEmbedder) is the
  supported path. Re-run compile after this fix to build vectors.
- Round-2 fixes (2026-12-02, first full compile with graph passes):
  - Concept extraction truncated: GLM structured output hit the 8,192-token
    cap; fixed with `compiler.extract_max_tokens: 16384` and
    `extract_batch_size: 2` (23 concepts, 23 articles after).
  - Triples failed on all 5 docs: glm-5.3-flash is a reasoning model and its
    chain-of-thought consumed the 4,096-token `ontology.triples.max_tokens`
    default; raised to 16,384.
  - Embed overflow root cause: the Ollama library build of
    nomic-embed-text is capped at 2,048 context (model metadata), so
    doc-level embeds of ~3k-token sources fail regardless of chunk size,
    and sage-wiki's Tier-2 embedder hardcodes the model name. Fix: pulled
    bge-m3 (8,192 context, 1,024 dims) into the ollama container and
    aliased it as `nomic-embed-text` (`ollama cp bge-m3 nomic-embed-text`);
    compose gained `OLLAMA_CONTEXT_LENGTH=8192`. Caveat: any other tool
    calling ollama for `nomic-embed-text` now gets bge-m3's 1,024 dims.
    All vectors must be rebuilt (`reindex --drop-chunk-vectors`) because
    of the dimension change.
  - Embed cap persisted via Tier 2's legacy `/api/embeddings` endpoint
    (capped ~2k tokens despite model serving 8192); final fix routes
    embeddings through Ollama's OpenAI-compatible endpoint
    (`embed:` block, provider openai-compatible, base_url
    http://localhost:11434/v1, placeholder api_key). 520 entries
    re-embedded with zero failures.
  - Triples then timed out: sage-wiki v0.2.13's http.Client carries a hard
    120-second Timeout that no config raises, and non-streaming z.ai calls
    return headers only when generation finishes, so long GLM reasoning can
    never complete. `limits.provider_timeout` does not lift it (it adjusts
    a context deadline, not the client Timeout — confirmed in source).
    z.ai rejects `enable_thinking: false` on GLM-5.3 (error 1210: always
    thinks). Working fix: `api.extra_params.reasoning_effort: low` —
    probe call answered in 2.4s with 1 reasoning token.
  - Final graph state: 193 entities, 266 relations, 60 concepts, 3
    community summaries, evidenced triples verified in the store (e.g.
    agent-skills --[implements]--> skill-md, confidence 0.95, evidence span
    quoted from the summary, source_doc on the corpus entry). The triples
    edge gate rejected hallucinated evidence spans and unmapped predicates
    during extraction — working as documented. 18 resolution proposals
    surfaced; 2 high-confidence synonym merges applied, 1 wrong proposal
    rejected, 15 left for user review (`ontology resolve --review`).
  - Known cosmetic issue: status reports "768-dim" provider label and a
    dimension-mismatch warning; stored vectors are uniformly 1024-dim and
    search works.

Step 3 command template:

```bash
docker run --rm --network host \
  -e ZAI_API_KEY \
  -u $(id -u):$(id -g) \
  -v ~/src/sage-trial:/wiki:Z \
  -v /home/pete/src/kb-factory/knowledge_base:/corpus:Z \
  ghcr.io/xoai/sage-wiki:v0.2.13 compile --estimate
```

(`ZAI_API_KEY` must be exported in the shell running the command; it is
read from the environment, never stored in config.)

## Risks and Cautions

- Pre-1.0 churn: pin v0.2.13; expect to re-pin after updates.
- The coding endpoint is documented for coding tools; pipeline use consumes
  coding-plan quota (trivial at N=4).
- `compiler.auto_commit` expects git; disable it for the trial.
- Structured-output extraction falls back to a validating fence-strip if
  GLM's `response_format` support is incomplete; watch extraction logs.
- Container runs as UID 1000; match ownership on the trial directory.
- Keep `${ZAI_API_KEY}` in the environment only; never in config files or
  the repository.
