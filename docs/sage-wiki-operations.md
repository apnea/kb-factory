# sage-wiki operations — how to work with the engine and its ecosystem

Canonical operational reference for running any sage-wiki project on this
machine. Date: 2026-12-22. Pinned version: v0.2.13 (2026-10-25). Every
claim here was verified live against the running stack or the upstream
source checkout at `~/src/sage-wiki` — nothing is documentation-echo.
Update this file when the pin moves; consumers reference the version in
this header. Self-contained by design: no pointers into any project's
planning narrative.

## 1. Engine facts

- Go binary, MIT, pre-1.0. Pin releases; config and tool schemas can
  change in any release. Nothing shipped since v0.2.13 as of this header's
  date; main is five commits (Postgres-vault fix, dependency bumps).
- 19 MCP tools (`wiki_search`, `wiki_read`, `wiki_status`,
  `wiki_ontology_query`, `wiki_graph_query`, `wiki_list`, `wiki_provenance`,
  `wiki_compile_diff`, `wiki_compile`, `wiki_lint`, `wiki_query`,
  `wiki_capture`, `wiki_commit`, `wiki_add_source`, `wiki_write_summary`,
  `wiki_write_article`, `wiki_add_ontology`, `wiki_learn`,
  `wiki_compile_topic`). Source of truth:
  `internal/mcp/server.go:176-196`.
- Text models run through one OpenAI-compatible `api` block. This
  deployment: z.ai coding endpoint with GLM-5.3-flash everywhere and
  `extra_params.reasoning_effort: low`. GLM-5.3 cannot disable thinking
  (z.ai error 1210); `low` keeps generations inside the timeout walls.
- Embeddings: local Ollama via the Tier-0 path (see §4). qwen3-embedding:0.6b
  (1024 dims, 32k ctx) for sage projects. nomic-embed-text:latest (768 dims)
  serves OpenCode project indexes — point sage at dedicated model names,
  never shared aliases: an alias collision once silently mismatched every
  index consumer on the host.

### 1.1 Defect register (all observed live at v0.2.13)

| # | Defect | Status / workaround |
|---|---|---|
| 1 | Global-QA community selection unreliable: broad questions spread, focused questions select 1, sometimes 0 of N communities | open; use the digest pattern (§8), never global mode for corpus overviews |
| 2 | Local-mode `wiki_graph_query` fails with GLM ("no JSON found in text") | open; global mode unaffected |
| 3 | `/v1/entities?type=` rejects ontology-config types (person/tool/project/company); only the 5 builtin types filter | open |
| 4 | Community markdown is indexed but never surfaces in search (loses RRF fusion to chunk-backed docs) | open; read `wiki/communities/` from disk |
| 5 | Entity by-id route 404s; only list+filter exists | open |
| 6 | No bulk graph-export route | open; SQLite export is the path (§8) |
| 7 | Builtin `contradicts` synonyms include "challenges"/"disagrees with" — criticism became contradiction edges | mitigated: `relation_types` constraint + `criticizes` predicate + prompt discipline (§7); constraints do NOT reach the LLM triples path (see #11) |
| 8 | Compiles upsert without pruning; `--fresh` does not remove stale edges | open; store hygiene is manual |
| 9 | Status probe reports `embed_dims: 0` while vector search works | cosmetic |
| 10 | serve HTTP mode lacks Origin/DNS-rebinding checks (upstream PR #255): any web page can read the workspace | open; keep loopback-only until it merges |
| 11 | `valid_sources`/`valid_targets` enforced only in the wikilink scanner (`internal/compiler/write.go:858`), not the LLM triples path | open; prompt-side discipline is the working mitigation |
| 12 | `init --prompts` scaffold for resolve-entities lists variables `ResolveData` lacks; every resolution-arbitration call fails until the header is fixed | fix the scaffolded header locally (`.Members` is the only field); re-check on any new scaffold |
| 13 | Builtin summarize template says "response language" — GLM drifts mid-store (one summary came out fully Chinese) | fixed locally: English-only instruction in `summarize-article.md` |
| 14 | Re-extraction can regress entity hygiene (bare-name person splits, wrong-direction proposals) | open; resolution review catches them — triage every proposal, direction matters (§5) |

None of these is filed upstream as of the header date. Filing them is the
first roadmap item if upstream engagement is wanted.

## 2. Compile mechanics

- Compile keys = source hash + prompt-template hash (+ config inputs).
  Plain `compile` skips unchanged docs. The summary CACHE is
  source-hash-keyed: after editing a prompt template, a plain compile
  serves the OLD summary (upstream #219). Consequences:
  - Prompt/template changed → `compile --force` (re-bills every document).
  - Want re-extraction from existing summaries → `compile --re-extract`
    (Pass 2+3 + triples, no re-summarizing).
  - Want embeddings only → `compile --re-embed` (no LLM calls).
  - Changed chunk_size/overlap → `reindex` (rechunks; `--drop-chunk-vectors`
    leaves vector search dead until the next `--re-embed`).
- Compiles UPSERT and never prune. Stale edges survive `--fresh`. Graph
  hygiene below the relation level is manual.
- `compile --batch` halves token cost via the async API; checkpointing
  resumes interrupted batch runs.
- The webui container's serve.worker auto-compiles on source changes.
  NEVER run one-shot compile containers while the stack is up — SQLite
  writer contention wedges silently. Reads and queries in parallel are
  fine. Stop the stack for any store-mutating one-shot.

## 3. Provider and model settings that matter

- `api.extra_params.reasoning_effort: low` — required for GLM-5.3; without
  it, reasoning tokens blow the extraction and triple budgets.
- `compiler.extract_max_tokens: 16384`, `ontology.triples.max_tokens:
  16384` — GLM structured output truncated at the 8192 defaults.
- `limits.provider_timeout` does NOT lift v0.2.13's hard 120s
  `http.Client` timeouts (`internal/limits/limits.go:26`, three clients in
  `internal/llm/batch.go`) — it adjusts a context deadline. The working
  answer is `reasoning_effort: low`, not a bigger timeout.
- Structured output falls back to a validating fence-strip when
  `response_format` support is incomplete; watch extraction logs for
  rejected-evidence warnings — that gate is working as designed when it
  fires.
- Language drift: pin output language in prompt templates (see §7);
  builtin templates phrase section headings as "response language".

## 4. Embedder setup (the three-tier story)

- Tier 0 (used here): `embed:` block, `provider: openai-compatible`,
  `base_url: http://localhost:11434/v1`, non-empty placeholder `api_key`
  ("ollama"). Posts to OpenAI-style `/v1/embeddings` — the path that
  respects model context.
- Tier 2 (avoid): builtin OllamaEmbedder posts to legacy `/api/embeddings`,
  capped ~2k tokens, and hardcodes model names.
- Ollama model builds cap context in metadata (nomic ships 2048); a model
  can serve less than its card claims. Check with a probe against
  `/v1/embeddings` and count dims.
- After ANY host change or ollama rebuild: verify the configured embedder
  still exists (`ollama list`) and that vector search returns hits on the
  `channels=vector` route. bge-m3 vanished at the 2026-12-16 cutover and
  every query embedding 404'd for days, silently degrading search to
  lexical-only. `status.embed_dims: 0` is a probe quirk; the functional
  test is a vector-channel search.
- Shared infra is ask-first. Reference dedicated model names, never
  shared aliases. Check the GPU story: stacks may carry a `compose.cpu.yaml`
  override that strips the NVIDIA reservation (`deploy: !reset null`);
  `ollama ps` shows the processor split — "100% CPU" means the override
  is active.

## 5. Store discipline

- Backup before ANY store mutation:
  `python3 -c "import sqlite3; s=sqlite3.connect('file:<db>?mode=ro',uri=True); d=sqlite3.connect('<dest>'); s.backup(d)"`
  Plain `cp` only when the WAL is 0 bytes.
- Inspect read-only via `file:...wiki.db?mode=ro`. `schema_version` is an
  append-log — read `MAX(version)`, not row 1. Gate any export script on
  the expected version. `invalidated_by` is `''` when live, never NULL.
- Bulk export (nodes + edges) is a two-SELECT job over `entities` and
  `relations` + `derived_relations` (columns: source_id, relation,
  target_id, confidence, evidence, source_doc, valid_from, valid_to,
  invalidated_by). Routes cannot do this: `/v1/entities` is nodes-only,
  `traverse` drops edge attributes.
- Entity resolution: proposals queue when `auto_apply_threshold: 1.0`.
  CLI: `ontology resolve --review | --apply <alias> | --reject <alias> |
  --unlink <alias> | --sweep`. Applies are non-destructive (both entity
  rows survive; edges copied to canonical) and reversible. Triage
  protocol: read BOTH definitions; apply only true duplicates; reject
  scope mismatches (instance vs general, definition-rich alias into
  definition-less canonical); reject wrong-direction person splits
  (`emily-bache`→`bache` canonicalizes a fragment). `--sweep` copies
  edges that landed on aliases since the last compile — run it after
  compiles that mint new proposals, and after `--fresh`.
- Expect proposal waves after every extraction pass. Triage them the same
  session; the review gate holds auto-invalidation but nothing else
  prunes.

## 6. Container patterns

- One-shot template (matches UID, host network for ollama, shared
  SELinux label, env-file for the key — never inline secrets):
  ```
  docker run --rm --network host -u $(id -u):$(id -g) \
    --env-file /home/pete/docker/stacks/sage-wiki/sage.env \
    -v <project>:/wiki:z -v <sources>:/corpus:z \
    ghcr.io/xoai/sage-wiki:v0.2.13 <command>
  ```
- Mount EVERY configured source directory. A missing source path makes
  stdio instances spin "source directory not found" every ~3ms at 60-70%
  CPU (observed; fixed by adding the corpus mount).
- Persistent stack pattern: two services from one image, `serve --ui`
  (web + `/v1` facade) and `serve --transport sse --port <n>`, host
  network, `:z` shared labels (two `:Z` volumes on one tree = MCS
  relabel race that locks a container out). Loopback bindings only —
  see defect 10.
- OpenCode MCP: remote type speaks streamable HTTP; sage v0.2.13 offers
  only stdio/SSE, so remote entries 405. Use a LOCAL entry that runs the
  one-shot template with `serve --transport stdio` and `-i`. Verified
  working end-to-end with this pattern.
- Half-written fresh DBs wedge serve silently before any log output —
  keep DB backups; restore beats debugging.

## 7. Prompt override system

- `sage-wiki init --prompts` scaffolds nine templates into
  `<project>/prompts/`. Template hash is part of compile keys; edits
  require `compile --force` to take effect on existing docs (#219).
- The fixed set must contain: English-only instruction in
  `summarize-article.md`; predicate discipline in `extract-triples.md`
  (criticizes-vs-contradicts rule, no person/org contradiction
  endpoints, English-only fields); the resolve-entities header fix
  (`ResolveData` has only `.Members`).
- Scaffold headers may list variables the data type lacks — executing a
  `{{.Field}}` in a comment still fails the render. Check each scaffold
  against `internal/prompts/prompts.go` data structs on first use.
- Available data: summarize gets SourcePath/SourceType/MaxTokens;
  extract-triples gets ValidTypes/ValidPredicates/Summary; write-article
  gets ConceptName/Sources/Aliases/Learnings/Confidence; resolve gets
  Members only.

## 8. Data-flow architecture

- Sources are read-only truth (the pipeline is the only writer); the
  wiki, graph, communities, and digests are rebuildable views. Never
  hand-edit compiled output; recompile instead.
- Corpus-level overview: NEVER trust global-mode QA (defect 1). The
  robust artifact is a digest built from ALL `wiki/communities/*.md`
  plus the SQLite graph — requirements: stdlib-only, gate on
  `MAX(schema_version)`, filter
  contradicts edges lacking confidence/evidence).
- Route notes: `/v1/query` does not exist; graph QA is
  `POST /v1/graph/query` (`mode` local|global; local is broken with GLM,
  defect 2); the web UI's own QA is `/api/query`. Search wants `query=`,
  not `q=`. `/v1/articles/{path}` is output-dir-relative
  (`concepts/x.md`). `/v1/summaries` and `/v1/sources` are write-only.
- Multi-KB: one project per directory; `hub add/search/status`
  federates via `~/.sage-hub.yaml` (pass `--config` to place it
  deliberately). `--workspace-root` is incompatible with `--ui` —
  per-KB stacks, not one big container.

## 9. Security posture

- Loopback-only bindings for every sage surface, until upstream PR #255
  (Origin/DNS-rebinding hardening) merges. `${ZAI_API_KEY}` lives in
  env files (0600) or the environment — never in config files, repos,
  or command lines.

## 10. Pointers

- Upstream: github.com/xoai/sage-wiki · source checkout:
  `~/src/sage-wiki` (indexed, main; v0.2.13-5-g63c9d7b as of 2026-12-22).
- Watch: PR #255 (security), PR #251 (litellm), issues #256/#257 (model
  drift signals).
