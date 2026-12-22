# Sage-Wiki SOTA Review: Verdict, Repairs, and the Road Ahead

Date: 2026-12-22. One consolidated replacement for three documents:
`2026-12-01-knowledge-base-approaches.md` (research), `2026-12-02-sage-wiki-trial-plan.md`
(trial), and `2026-12-20-backlog-candidates.md` (backlog). Those stay on disk for
their round-by-round execution detail; this note carries the current state of
every question they raised. Framing: the ingestion pipeline (YouTube to KB
entry, `scripts/`) and the wiki layer (sage-wiki over markdown) are separate
problems and are kept separate below.

## Verdict

Keep sage-wiki as the knowledge layer, with pattern-level fallbacks that do
not depend on it. Concretely: the corpus stays plain markdown and only the
pipeline writes it; sage-wiki compiles it into summaries, concept articles,
and an entity graph; agents use the MCP endpoint when convenient and read
`sage/wiki/` markdown directly when not; corpus-level overviews come from the
digest script (`scripts/digest.py`), which reads all community files and the
SQLite store directly, never from global-QA. Every part of the stack remains
replaceable: the compiled wiki is disposable views over the markdown corpus.

The four trial gates, scored 2026-12-22:

| Gate | Score | Basis |
|---|---|---|
| Extraction quality | pass | Concept articles carry wikilinks, aliases, evidenced triples; the triples edge gate rejects unsupported spans (2 rejected live on 2026-12-22). Weak spot: adversarial relations, see the contradicts section. |
| Agent UX | pass, wired | 19 MCP tools verified in source; OpenCode V2's remote type can't speak sage's SSE (405), so the working path is a local stdio server — wired in project config and exercised end-to-end (wiki_search round trip, 2026-12-22). |
| Extensibility | pass with caveats | Bulk analysis works via read-only SQLite (two-SELECT node/edge export, schema-gated at v15); no bulk-export route exists upstream, so schema coupling is real. |
| Multi-KB | dropped | Mechanism verified (`hub` CLI, per-KB stacks, `--workspace-root` incompatible with `--ui` at v0.2.13); end-to-end test dropped as unneeded until a second corpus exists. |

## What Changed Since the 2026-12-01/12-02 Notes

Upstream: sage-wiki has shipped nothing since v0.2.13 (2026-10-25). Main is
five commits, all Postgres-vault and dependency work; none of this repo's
defects is filed upstream. Watch items: PR #255 (serve HTTP lacks Origin and
DNS-rebinding checks; "any web page can read the whole workspace"), PR #251
(LiteLLM provider), issues #256/#257 (Gemini batch and silent model routing —
signals that upstream model-config drift is real). Posture until #255 merges:
loopback-only binding, which the stack already has.

Landscape (star counts 2026-12-22, cited at the end): GraphRAG Zero shipped
2026-11-17 but Azure-only; OSS graphrag has no MCP and no markdown source of
truth. basic-memory (5.0k stars, markdown + MCP, AGPL) is the nearest product
challenger; its pipeline is note-level, with no compile/digest/graph machinery,
so migration buys nothing at N=5. Reor is archived. The sharpest challenge is
not a product: Karpathy's LLM-wiki pattern (agent + index file + file tools,
zero infrastructure) reproduces the digest loop at ~100-source scale. The
verdict above absorbs it: the pattern conventions are adopted as the fallback
layer, sage-wiki keeps the automation.

Local inference (free-reign review): qwen3-embedding:0.6b replaces bge-m3
(higher retrieval scores in independent Ollama benchmarks, 32k context at
1024 dims, already pulled; swap executed 2026-12-22, below). Local LLM
extraction stays unadopted: 8B-class structured extraction trails GLM
materially (LLMStructBench; parity only near 27B), and this host's
gemma4:12b / qwen3.5:9b are realistic for query-time answers only. GLiNER2.5
(194M params, CPU, ~110 ms/text) is the roadmap pick for entity pre-seeding
if GLM token spend ever matters. Embedding benchmark caveat: the head-to-head
weights one Vietnamese task at 25 percent; the switch is reversible by
re-pulling bge-m3 and re-embedding.

## Repairs Executed 2026-12-22

Both ran against a consistent backup (`/tmp/opencode/backup/wiki.db-20261222`),
with the stack stopped for store writes.

Embedding repair. bge-m3 vanished from Ollama at the 2026-12-16 host cutover,
so every query-time embedding had 404'd since: search and community selection
were silently lexical-only. Fixed by switching `embed.model` to
qwen3-embedding:0.6b and running `compile --re-embed`: 642 vectors rebuilt in
8m49s, zero failures; vector-channel search restored (0 to 10 hits on the
probe battery); entry-vector coverage rose 57 to 93. The `status` route still
reports `embed_dims: 0` (probe quirk) while search demonstrably embeds.

Entity resolution. The alias table holds 36 rows, all decided, zero
pending: 26 applied, 10 rejected. Three batches this session — the original
15 (13 applied, 5 rejected... including the two decisions taken 2026-12-02),
the re-extraction's 7 (6 applied, 1 rejected), and the fresh pass's 11
(7 applied, 4 rejected). Rejections were scope mismatches where merging
would fold a crisp, sourced node into a vague one (`capex-arithmetic`,
`profit-gap`, `dark-factory`, `dot-com-collapse-analogy`, `ontology-ladder`),
wrong-direction person splits (`emily-bache`→`bache`, `matt-wynne`→`wynne`
rejected to keep bare-name fragments from canonicalizing), and false merges
(`general-agent` into `agent-skills`; the analogy claim into the
bear-phase claim). Applies are non-destructive and reversible
(`resolve --unlink`).

## The Contradicts Problem: Corpus Quality and the Predicate Fix

The 2026-12-02 extraction left ten `contradicts` edges; inspection found
seven artifacts, including one asserting the opposite of its own evidence
(`coreweave contradicts credit-stress`, evidence: the CDS spike that *is*
credit stress). Diagnosis, two causes:

1. The corpus is conversational: panel videos stage criticism, accusation,
   and counter-assertion. The builtin `contradicts` synonym list includes
   "challenges" and "disagrees with", so every critical remark could become a
   contradiction edge between whatever two entities stood nearby.
2. The config defined entity types but no relation types, leaving
   `contradicts` as the junk drawer for every adversarial relation.

Fix applied to `sage/config.yaml` (2026-12-22): `contradicts` constrained to
idea-vs-idea types (concept/claim/technique at both ends, enforced in Go
post-extraction), plus a new `criticizes` predicate (person/claim/company to
anything) so criticism has its own home. Config cannot remove builtin
synonyms (append-only), which is why the type constraint does the work.

Experiment result (2026-12-22, three compile passes, each measured): the
prompt-level half of the fix works; the config-constraint half does not, and
the reason is upstream.

- `criticizes` works. Adding the predicate changed the extraction prompt
  ({{.ValidPredicates}} feeds it), and the fresh pass immediately homed
  criticism correctly: `jack-gamble criticizes coreweave` (confidence 1.0,
  evidence "called a pump-and-dump: founders each cashed out ~$1 billion"),
  `dave-farley criticizes spec-driven-development`, `nvidia criticizes
  export-controls`.
- `valid_sources`/`valid_targets` are dead on the path that matters. They are
  enforced only in the deterministic wikilink scanner
  (`extractRelations`, `internal/compiler/write.go:858-905`) — the pass that
  also mints the zero-confidence, evidence-less contradicts edges. The LLM
  triples pass (`extract_triples.go`), which produces every cross-category
  artifact, never checks them at v0.2.13; the fresh pass emitted a new
  concept-to-tool contradicts edge right through the configured constraint.
  Constraint-based mitigation of LLM extraction needs upstream support.
- Compiles upsert and never prune. `--fresh` ("recompile from scratch")
  regenerates outputs but merges relations additively: the old artifact edges
  survived two full recompiles. Graph hygiene below the relation level is a
  store-management problem, not a compile problem.
- Language drift: one of five summaries came out entirely Chinese after the
  fresh pass (content accurate, language wrong), and several entity
  definitions switched languages too. Root cause found in the builtin
  summarize template — "write each heading's text in the response language" —
  plus Chinese builtin synonyms in the predicate vocabulary. Mitigated at the
  supported layer: `sage/prompts/` overrides (scaffolded via
  `init --prompts`) now pin English output in `summarize-article.md` and add
  predicate discipline to `extract-triples.md` (criticizes-vs-contradicts
  rule, no person/org contradiction endpoints, English-only fields), applied
  with `compile --force` per the upstream customizing-prompts guide.
- Entity hygiene regressed on re-extraction: bare-name person splits
  (`bache`, `wynne`) and wrong merges (`general-agent` into `agent-skills`)
  surfaced as new proposals. The review flow caught all of them; the alias
  table now holds 36 decided rows (26 applied, 10 rejected, 0 pending,
  including the direction-wrong person splits, blocked from canonicalizing
  bare names).

Final measured state after the prompt-override force pass (2026-12-22):
284 entities, 481 relations, 26 communities, zero pending proposals. The
`criticizes` home held (9 edges, all attributed criticism: Gamble/CoreWeave,
Farley/spec-driven-development, Nvidia/export-controls, hobbling/system-prompt).
The four legacy cross-category `contradicts` artifacts persist in the store
(upsert-no-prune; removal awaits upstream edge-invalidation support); the
digest script filters them by confidence and evidence, and the corpus's live
graphs keep accumulating clean edges alongside. Community files renumbered
in the rebuild; the digest section below reflects the current set.

What this section concludes: the corpus-quality hypothesis holds, with the
refinement that the failure is a vocabulary problem more than a
YouTube-text problem. The same conversational sources produce clean
cooperative edges (`implements` 50, `prerequisite_of` 35) and, after the
prompt fix, clean attributed criticism. The pipeline-side half:
`scripts/kb-prompt.md` now instructs the ingest condenser to keep claims
attached to their speaker and phrase pushback as attributed criticism
("Gamble calls X a pump-and-dump"), never as a bare contradiction between
the things themselves. Pipeline and wiki fixes are deliberately separate
layers; either alone reduces the artifact class.

## Verified Alias Table ("as heard" names)

The backlog's verification pass, executed 2026-12-22 against the live web.
Corpus files are never edited in place; this table is the reference for the
manual enrichment pass. CONFIRMED means source-verified.

| Corpus form (as heard) | Canonical | Note |
|---|---|---|
| Barry Jean | Barry Zhang | Anthropic MTS; said skills "are just folders" |
| Boris Journey | Boris Cherny | Head of Claude Code; 80 percent prompt cut |
| BadPoka | Matt Pocock | grill-me skill lives in mattpocock/skills |
| Jay | Jay E (RoboNuggets) | the skills video's creator |
| Fable, Opus 5.5 | (correct) | real Anthropic names, not garbles |
| Aolani | Aolani Cloud | $480M loan tied to ByteDance per Bloomberg |
| Ferris | Firmus | missed rent, pulled A$44B float |
| Elise | Elice | Kosdaq debut plunge — Seoul, so the corpus's "Singapore" is wrong |
| Cisorex | Sysorex (SYSX) | not Cyxtera; Magnetar's $5.5B was CoreWeave stock |
| Jenny Lorraine Neielson | Jenny Lorraine Nielsen | "The Riemann Hoax" Substack |
| Böhm/Beam | Corrado Böhm | Böhm–Jacopini, context-confirmed |
| Open Law | OpenClaw | Steinberger's project, canonical as of 2026-12 |
| SCOs/Shackle/Sparkle/Swirl/TO Explorer | SKOS/SHACL/SPARQL/SWRL/Onto Explorer | context-confirmed |
| Matt Winn / Emily Baitsch / StrongDM / Julian Garren / Jeff Hinton / Eric Bringson / Danny Conorman / Brian Venturo / George Noble / Alessandro | Wynne / Bache / StrongDM / Julien Garran / Geoffrey Hinton / Erik Brynjolfsson / Daniel Kahneman / (correct) / (correct) / Gibilaro | spelling fixes |

## Defect Register (v0.2.13, tested live 2026-12-22)

| # | Defect | State |
|---|---|---|
| 1 | Global-QA community selection unreliable: broad questions spread, focused ones select 1, and after the embedding fix, sometimes 0 of 23 | open; digest script is the workaround |
| 2 | Local-mode graph QA fails with GLM ("no JSON found in text", 3/3) | open; global mode unaffected |
| 3 | `/v1/entities?type=` rejects the ontology-config types (person/tool/project/company) | open |
| 4 | Search indexes community markdown but it never surfaces (loses RRF fusion to chunk-backed docs) | open |
| 5 | Entity by-id route 404s (list+filter only) | open |
| 6 | No bulk graph-export route; SQLite is the export path | open upstream; handled schema-gated |
| 7 | Builtin `contradicts` synonyms pull criticism into contradiction edges | mitigated by relation_types config; residual: synonyms cannot be removed, only constrained |
| 8 | `--re-extract` upserts without pruning: re-extraction can add near-duplicate entities instead of merging | open; handled by resolve proposals |
| 9 | Status probe reports `embed_dims: 0` while vector search works | cosmetic |
| 10 | serve HTTP lacks Origin/DNS-rebinding checks (upstream PR #255) | open; loopback-only posture |
| 11 | `valid_sources`/`valid_targets` constraints enforced only in the wikilink scanner, not the LLM triples path (write.go vs extract_triples.go) | open; prompt-side discipline is the working mitigation |
| 12 | Compiles upsert without pruning; `--fresh` does not remove stale edges | open; store management is manual |
| 13 | `init --prompts` scaffolds resolve-entities.md with variables `ResolveData` lacks; every resolution-arbitration call fails until the header is fixed | open; fixed locally in sage/prompts/ |
| 14 | Summarize template's "response language" phrasing lets GLM drift to Chinese mid-store | fixed locally (English-only override); upstream template wording unchanged |

## MCP Wiring

v0.2.13 offers only stdio and SSE transports; OpenCode V2 remote MCP speaks
streamable HTTP, so the SSE endpoint can never connect (POST → 405). The
working wiring is a local stdio server: repo-root `opencode.json` spawns
`sage-wiki serve --transport stdio` in Docker per OpenCode session, mounting
`sage/` read-write for query tools. Verified end-to-end 2026-12-22: an
OpenCode agent called `wiki_search` through the server and consumed results
(5 hits for "entity resolution", first hit `concept:llm-as-token-machine`).
The persistent SSE container on 3444 stays for non-OpenCode consumers.

## Digest Script

`scripts/digest.py` (stdlib only) reads `wiki/communities/*.md` and the
SQLite store read-only, gates on `schema_version` 15 (append-log MAX),
filters contradicts edges that lack confidence or evidence, and writes a
one-page digest (themes from every community file — 26 after the rebuild —
degree-ranked entities, cross-document hubs, keyword frequencies) to
`sage/wiki/outputs/`. This is the repo's
founding deliverable — the one-page corpus distillation — built on the robust
substrate rather than the selection path that defect 1 breaks. It exists in
place of the 2026-12-01 note's Stage-1 pyvis plan: sage-wiki's web UI already
renders the graph, so the script covers only what the UI cannot do.

## Multi-KB: Dropped

Trial step 7 is dropped by decision, not failure. The mechanism is verified:
`hub add/search/status` federates project directories, each KB is a project
with its own graph, and a second KB would need its own stack (or a
non-`--ui` container) because `--workspace-root` and `--ui` are incompatible
at v0.2.13. Trigger for revisiting: a second corpus actually existing.

## Backlog Dispositions (2026-12-20 list, closed out)

Pipeline domain: channel/playlist ingest — deferred until the corpus grows
(trivial: yt-dlp loop around the existing script). Overlap detection —
deferred (search-before-ingest recipe suffices at N=5). "(as heard)"
verification — done for the current corpus (table above); new entries keep
flagging inline and the enrichment pass stays manual. Attribution guidance —
done (prompt updated 2026-12-22).

Wiki domain: knowledge cloud digest — done (digest script). /v1 computational
access — done (audit + SQLite export). Resolution review — done (22/22
decided). MCP wiring — done. Graph view — dropped (web UI renders the graph;
SQLite recipe covers offline analysis). Static-site export — dropped (the
local wiki UI covers browsing; revisit only if publishing is wanted). Second
KB — dropped (see above). Trial verdict — this note.

## Target Architecture and Roadmap

Standing state: markdown corpus (pipeline's output, read-only to everyone
else) → sage-wiki v0.2.13 pinned, Docker stack loopback-only, GLM-5.3-flash
via the ZAI coding endpoint for all text models, qwen3-embedding:0.6b local
for vectors → MCP into OpenCode for agents, digest script for corpus-level
views, SQLite export for bulk analysis.

Near-term, in order:
1. File the defect register upstream (defects 1-8 are unfiled as of today);
   watch PR #255 before ever exposing ports beyond loopback.
2. Grow the corpus; each new entry exercises the taxonomy fix and the
   attribution guidance; re-run `resolve --review` per compile.
3. Add GLiNER2.5 entity pre-seeding if GLM extraction token spend matters.
4. Revisit local query-time answering (gemma4:12b / qwen3.5:9b are already
   pulled) when quota or latency makes it attractive; extraction stays GLM.
5. When the corpus passes ~50 entries, re-score global-QA selection and the
   embedding choice; consider Splink if alias volume outgrows the manual table.

Not adopted, with reasons kept: GraphRAG OSS line (no MCP, no markdown
source of truth, new generations Azure-only), basic-memory (no compile
pipeline), local-LLM extraction (quality), Reor (archived).

## Sources

Upstream: github.com/xoai/sage-wiki (repo API, releases, compare
v0.2.13...main, PR #255, PR #251, issues #256/#257, docs at main:
http-api.md, team-setup.md, agent-memory-layer.md) and the pinned clone at
`~/src/upstream/xoai/sage-wiki@v0.2.13` (internal/api/router.go,
internal/embed/embed.go, internal/limits/limits.go, internal/ontology/relations.go,
internal/compiler/extract_triples.go, internal/compiler/reextract.go,
internal/config/config.go). Landscape: microsoft/graphrag releases and the
Microsoft Research "Evolution of GraphRAG" story (2026-11-17); Pinakes
LazyGraphRAG tracker; HKUDS/LightRAG, topoteretes/cognee, getzep/graphiti,
mem0ai/mem0, khoj-ai/khoj, reorproject/reor, basicmachines-co/basic-memory
(GitHub API, 2026-12-22); Karpathy LLM-wiki gist; Dexio multi-agent wiki
guide; RAGSearch arXiv 2604.09666; KDD '26 RAG-vs-GraphRAG comparison; ACL
GEM 2026 context-engineering paper. Local inference: ollama.com/library/
qwen3-embedding; QwenLM/Qwen3-Embedding; RTIC 17-model Ollama benchmark
(2026-10-26); LLMStructBench arXiv 2602.14743; SOB arXiv 2604.25359; VAREX
arXiv 2603.15118; urchade/GLiNER; Fastino GLiNER2.5 release. Alias
verification: aietalks.com and claude.com (Barry Zhang), ycombinator.com
library (Boris Cherny), github.com/mattpocock/skills (grill-me),
youtube.com IMSYKloMFrE (Jay E), anthropic.com claude-fable-and-mythos-5-2,
businesstimes.com.sg (Aolani Cloud), afr.com and theguardian.com (Firmus),
cnbc.com (Elice), renaissancecapitalist.beehiiv.com (Sysorex),
jennylorrainenielsen.substack.com, analysis.org (Venturo),
macrostrategy.co.uk, mattwynne.net, coding-is-like-cooking.info,
openclaw.ai, georgenoble.substack.com. Live evidence this session:
`/tmp/opencode/audit/` (baseline, after-embed, contradicts before/after,
re-extract and fresh logs).
