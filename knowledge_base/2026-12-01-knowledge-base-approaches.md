# Knowledge Base Capabilities: Reference Note

Date: 2026-12-01. Supersedes
knowledge_base/2026-11-29-knowledge-base-approaches.reviewed.md. Question: what can we
build on top of a corpus of transcript-summary entries, with emphasis on a
knowledge cloud digest, clustered themes, and key entities? This note maps
each goal to the current leading methods and to practical open-source tools,
and records the entity-resolution and ontology practices the corpus itself
demands.

## The Extract, Cluster, Summarize Pattern

The dominant pattern for corpus-level understanding is the GraphRAG pipeline
(Microsoft Research, Edge et al. 2024, arXiv 2404.16130). An LLM extracts
entities and relationships from every chunk of text, and merging those
extractions yields one knowledge graph. The Leiden algorithm partitions that
graph into communities, which are clusters of densely connected entities that
tend to share a theme (Traag, Waltman, and van Eck 2019, arXiv 1810.08473).
An LLM then writes a summary of each community, bottom-up. At query time,
local search retrieves the neighborhood of a matched entity, and global
search answers corpus-level questions by map-reduce over community summaries.
That global-search mechanism is the closest existing answer to the "knowledge
cloud digest" goal: a single artifact that describes the whole collection.

A 2026 practitioner guide argues that output quality depends on two things,
the extraction prompt and entity resolution, and hardly at all on the choice
of graph database (Data Aspirant GraphRAG guide, 2026). The default merge
rule in GraphRAG joins entities only on exact name and type match, so "Barry
Jean" and "Barry" land on separate nodes unless resolution intervenes.
Naming the entity types explicitly in the extraction prompt (person, tool,
project, company rather than the generic defaults) produces a tidier graph on
domain text.

## Where the Named Methods Stand

Edge et al. is a 2024 paper, and the named-method landscape has moved.
Microsoft itself shipped two newer generations: LazyGraphRAG (2025) defers
all LLM work from indexing to query time and reports answer quality
comparable to GraphRAG global search at more than 700 times lower query cost,
with near vector-RAG indexing cost (Microsoft Research blog). GraphRAG Zero
extends the same line and reports higher cluster recall and topical fidelity
than vector RAG ("The Evolution of GraphRAG", Microsoft Research, 2026).

Independent 2026 evidence points the same way. The RAGSearch benchmark
(arXiv 2604.09666) ranks HippoRAG2 first among graph methods under agentic
search, and measures classic GraphRAG as the most expensive to build and
query ($13.19 offline inference versus $2.85 for HippoRAG2 and $0 for
LinearRAG). It also shows graph methods matter mainly for multi-hop
questions (+27.2 points on average) and add little on general QA (+0.5). A
debiased re-evaluation (Zeng et al. 2025) found GraphRAG's headline wins
shrink once judge biases are corrected, and GraphRAG-Bench results reported
by Conceptualise (2026) show Microsoft GraphRAG losing to vector RAG on
medical facts (38.6 versus 54.6 percent) while keeping its edge on comparison
and corpus-sensemaking questions.

As an architectural pattern, the pipeline remains the template. The
successors named here (LightRAG, HippoRAG2, HyperGraphRAG, PathRAG, LinearRAG,
Graph-r1, EcphoryRAG) all keep the extract, cluster, and summarize backbone
and change the retrieval economics or the search policy. This repository's
goals are the digest, theme clusters, and key entities rather than question
answering, so the index half is the part we would use, and that half remains
standard practice. The expectation to carry forward: the graph helps on
corpus-level sensemaking questions and adds little on factoid QA.

## Entity Extraction: Three Tiers

Every entry ends with a "People and Artifacts Referenced" section, a
consistent bulleted list of names, roles, and artifacts. That structure gives
extraction three tiers:

1. Parsing the existing structure. A parser over the reference sections
   costs no model calls and produces exact entities, each traceable to its
   entry. Entries ingested since 2026-11-30 also mark uncertain names inline,
   in the form Böhm (as heard: "Beam"), which hands the parser a canonical
   and heard spelling as a ready-made alias pair; harvesting those pairs into
   the alias table belongs to the same pass. Bare "(as heard)" marks, the
   older format still present in the Anthropic entry, are the queue for web
   verification. This is the right first deliverable.
2. Zero-shot NER over the prose. GLiNER (NAACL 2024, arXiv 2311.08526) is a
   small encoder model that extracts any label types you name, such as
   person, tool, or project, without retraining, and runs on CPU. It catches
   entities mentioned in body text that the reference sections omit. Its
   multi-task variant (arXiv 2406.12925) extends the same architecture to
   relation extraction.
3. LLM extraction at ingest time. This is what GraphRAG and LightRAG do.
   Quality is highest and cost is highest, but ingest here already runs
   through OpenCode, so the marginal cost is one added prompt instruction and
   a structured sidecar file (a small JSON or YAML companion stored next to
   each markdown entry).

## Entity Resolution and the Ontology Layer

The real problem for this corpus is entity resolution, not detection.
Variant names are everywhere: the same person appears under "Jay", "Barry
Jean (as heard)", "Boris Journey (as heard)", and the Coyle entry contributes
seven more pairs, most of them tools and standards rather than people:
Böhm/"Beam",
OpenClaw/"Open Law", SKOS/"SCOs", SHACL/"Shackle", SPARQL/"Sparkle",
SWRL/"Swirl", and Onto Explorer/"TO Explorer". Alias coverage therefore has
to span tool and standard names as well as people, and confirming a tool's
canonical name is a different lookup from confirming a person's spelling. OpenClaw in particular is not yet confirmed as the canonical name.
An alias table mapping variants to canonical identities is the first
component worth building, and it doubles as the data structure for the
verification pass already planned in
knowledge_base/2026-12-20-backlog-candidates.md, since verifying a name and
resolving its variants are the same lookup.

The corpus's ontology talk (Coyle, "Ontologies as Guardrails for Agents",
ingested 2026-11-30) supplies the standard vocabulary for this stage. Its
ladder runs from taxonomy (agreed glossary terms and synonyms) through
ontology (classes and attributes that enable reasoning) to knowledge graph
(the actual facts of the domain) to guardrails (enforced constraints and
rules). Two of its practices apply here directly. The first is borrow before
you invent: schema.org defines orders and customers, FOAF models social
networks, and SKOS arranges concepts, and Coyle's Onto Explorer tool returns
relevant existing ontologies with descriptions and term counts, so the
homegrown person, tool, project, company type list is worth checking against
established vocabularies before it freezes into the sidecar schema. Second,
record where each relation came from: in a knowledge graph a relation is
itself an entity with properties, so creator, time, and source attach to
each edge, and the trio of entities, activities, and validating agents gives
every claim an owner (PROV-O and ODRL are the named schemas for source
tracking, policy, and governance). Concretely, each sidecar entity and edge
edge should carry a source field from birth: the entry it came from and the
step that produced it.

At the graph layer, a declarative toolkit complements the alias table. OWL
functional properties let owl:sameAs merge two names into one entity.
Pydantic validates well-formed data, which is the sidecar payload itself.
SHACL checks shape constraints such as minimum and maximum counts per field,
SPARQL queries relationships against the knowledge base, and SWRL encodes
logical rules that define policy. Resolution still scales from the explicit
alias table to Splink's probabilistic matching as entries accumulate.

Two limits stay in view. Practitioners identify entity resolution and
ontology alignment as the expensive unsolved stage, in contrast to
extraction, which current LLMs made cheap (Atlan, "Knowledge Graph
Construction for AI", 2026). And the variant-to-canonical table has no
off-the-shelf substitute: its correct entries depend on this corpus and on
web verification.

## Clustered Themes: Two Families

Embedding topic modeling. BERTopic (MaartenGr/BERTopic, 8.0k stars, active)
is the standard open-source choice: document embeddings, UMAP reduction,
HDBSCAN clustering, and class-based TF-IDF to label each topic. It also
ships visualizations. The caveat is corpus size. Topic models are unstable on
small collections and become meaningful only in the dozens to hundreds of
documents. With three entries, this family is premature. A working
substitute today is entry-to-entry nearest-neighbor similarity over the
embeddings already in `.opencode/index`, which also serves the
overlap-detection item on the planning list.

Graph community detection. Run Leiden over the entity graph instead of over
document embeddings. A community then means "people and tools that co-occur
across videos", which is exactly a theme for this corpus. This approach
works at small scale, aligns with the GraphRAG pattern, and produces theme
summaries for the digest at no extra modeling cost. Tools: networkx plus
igraph or leidenalg.

## Knowledge Cloud Digest: Composition

A one-page distillation decomposes into four buildable pieces:

- Theme clusters, from Leiden communities (small corpora) or BERTopic topics
  (large corpora).
- Key entities, ranked by degree centrality in the entity graph. The GraphRAG
  documentation itself recommends sorting entities by degree and eyeballing
  the top fifty as a sanity check, which is the same ranking a digest needs.
- A term cloud, from YAKE (statistical, no model, INESCTEC/yake, 1.9k stars)
  or KeyBERT (embedding-based, MaartenGr/KeyBERT, 4.2k stars), rendered with
  wordcloud-python or d3-cloud.
- A prose distillation, generated by LLM map-reduce over per-entry summaries,
  which is GraphRAG global search scaled down to a corpus that fits in one
  pass.

## Visualization

pyvis turns a networkx graph into a self-contained interactive HTML
force-directed page in a few lines, which fits the `scripts/` convention
here. Mermaid diagrams render natively on GitHub and suit per-entry or
per-cluster static views. Two zero-code options exist if entries adopt
`[[wikilinks]]`: Obsidian's graph view and the VS Code Knowledge Graph
Visualizer extension, which renders markdown link graphs as d3-force pages.
Adding wikilinks is a cheap decision to defer, but it would buy the Obsidian
graph view for free.

## Verified Tools

Stats from the GitHub API on 2026-11-29.

| Repo | Stars | Activity | Role |
| --- | --- | --- | --- |
| HKUDS/LightRAG | 40.9k | active | graph RAG library, incremental inserts, web UI |
| microsoft/graphrag | 36.8k | active | reference implementation, full pipeline |
| MaartenGr/BERTopic | 8.0k | active | topic clustering and visualization |
| urchade/GLiNER | 4.3k | active | zero-shot NER, small model |
| MaartenGr/KeyBERT | 4.2k | active | embedding-based keyword extraction |
| gusye1234/nano-graphrag | 4.0k | last push 2026-01 | readable GraphRAG to adapt |
| INESCTEC/yake | 1.9k | active | statistical keyword extraction |

LightRAG (EMNLP 2025, arXiv 2410.05779) is the practical middle ground: it
keeps the extract, cluster, summarize pipeline, adds incremental inserts (no
full reindex per new video) and a web UI, and started as a fork of
nano-graphrag, which remains the codebase to read if we want to own the
pipeline rather than install it.

## Existing Projects That Already Do Parts of This

Star counts from the GitHub API on 2026-11-29.

| Repo | Stars | Activity | What it gives you |
| --- | --- | --- | --- |
| infiniflow/ragflow | 94.9k | active | RAG engine with a GraphRAG mode |
| Mintplex-Labs/anything-llm | 68.8k | active | local-first RAG chat application |
| siyuan-note/siyuan | 47.5k | active | note workspace with graph view |
| logseq/logseq | 45.8k | active | outliner with built-in graph view |
| khoj-ai/khoj | 38.3k | last push 2026-08 | second brain over markdown notes, automations |
| topoteretes/cognee | 33.7k | active | documents to knowledge graph plus vector memory |
| getzep/graphiti | 33.2k | active | real-time and temporal knowledge graphs |
| Cinnamon/kotaemon | 25.9k | last push 2026-07 | document chat with a GraphRAG UI |
| reorproject/reor | 8.5k | stale since 2025-05 | local-AI markdown knowledge base |
| neo4j-labs/llm-graph-builder | 5.3k | active | documents to Neo4j graph, visualized in Bloom |
| brianpetro/obsidian-smart-connections | 5.6k | active | related-note graph from local embeddings |

Three categories, none a complete match. The large-star applications
(RAGFlow, AnythingLLM, Khoj, kotaemon) solve the query half: chat and
retrieval over a document collection, sometimes with graph-based retrieval
behind a toggle. The graph builders (cognee, Graphiti, llm-graph-builder,
TrustGraph) solve the index half: documents in, entity graph out, with
varying ontology support. The note applications (Logseq, SiYuan, Obsidian)
render graph views from wikilink topology, which shows the file structure
rather than extracted entities.

What nobody ships as a finished tool is this repository's actual goal: a
periodic one-page digest with theme clusters, ranked entities, and a term
cloud over a plain markdown corpus. Practitioners assemble that from the
library tier, which is what the staged plan in this note does. The closest
adoptable pieces are cognee for the extraction pipeline and
llm-graph-builder if a hosted Neo4j plus Bloom visualization is acceptable,
at the cost of leaving plain markdown as the single source of truth.

## The Index Half: Layers and Coherence

Measured by star mass and activity, the index side is at least as well
supported as the query half, possibly better. The asymmetry is coherence:
the query half consolidated under one brand (RAG), with ready-to-run
applications and end-to-end benchmarks, while support for the index half is
spread across four communities that share no label, no benchmark, and no
product category.

Verified stats (GitHub API, 2026-11-29):

| Layer | Repo | Stars | Activity |
| --- | --- | --- | --- |
| Document ETL | opendatalab/MinerU | 84.5k | active |
| Document ETL | docling-project/docling | 71.2k | active |
| Document ETL | datalab-to/marker | 41.1k | active |
| Document ETL | Unstructured-IO/unstructured | 15.8k | active |
| Schema-guided extraction | pydantic/pydantic-ai | 21.5k | active |
| Schema-guided extraction | dottxt-ai/outlines | 16.0k | active |
| Schema-guided extraction | 567-labs/instructor | 14.2k | active |
| Schema-guided extraction | zjunlp/DeepKE | 4.5k | active |
| Graph and memory construction | topoteretes/cognee | 33.7k | active |
| Graph and memory construction | getzep/graphiti | 33.2k | active |
| Graph and memory construction | OpenSPG/KAG | 9.2k | active |
| Entity resolution | dedupeio/dedupe | 4.5k | last push 2025-07 |
| Entity resolution | moj-analytical-services/splink | 2.6k | active |
| Entity resolution | zinggAI/zingg | 1.3k | active |

Research activity also concentrates on the index half. The field has its own
survey genre (LLM-empowered knowledge graph construction, arXiv 2510.20345),
ontology-guided industrial extraction (ODKE+, arXiv 2509.04696), schema
induction (AutoSchemaKG), and construction-cost engineering (KAG's 2025
release reports an 89 percent token-cost cut for knowledge construction).
Index-half systems also win benchmarks in their own genre: the Zep paper
(arXiv 2501.13956) reports its Graphiti temporal graph beating MemGPT on Deep
Memory Retrieval (94.8 versus 93.4 percent) and holding up on LongMemEval.

End-to-end index quality (right entities, resolved identities, faithful
relations) is still scored only indirectly, through downstream QA.

## A Staged Plan for This Repository

Stage 1, now (N=3). Parse the reference sections into an entity sidecar
(JSON or YAML) per entry, harvesting inline alias pairs of the form
Böhm (as heard: "Beam") into the alias table in the same pass. Build the
person, artifact, and video edge list, with a source field (entry and
ingest step) on every entity and edge. Render a pyvis HTML graph. Generate
the digest as YAKE terms plus top entities by degree plus one LLM summary
call through the OpenCode backend that ingest.sh already uses. Everything
except that one call is offline and deterministic.

Stage 2, tens of entries. Add a GLiNER pass over full text to backfill
prose-level entities. Complete the canonical alias table for "(as heard)"
names, shared with the verification pass and covering people plus tool and
standard names. Compute entry similarity from the existing semantic index to
power overlap detection at ingest.

Stage 3, hundreds of entries. Adopt LightRAG, evaluate LazyGraphRAG-style
lazy indexing, or hand-roll Leiden with networkx and leidenalg and keep
community summaries in the repository, for community reports and
corpus-level questions. If the graph carries real traffic, add the
declarative layer the ontology talk names: SHACL shapes, SPARQL queries, and
SWRL rules on the graph itself.

The one architectural decision to make early: extract entities at ingest
time into sidecar files, and treat the graph, the digest, and the cloud as
rebuildable views over those sidecars. Markdown stays the corpus format, and
every downstream feature becomes incremental.

## Sources

- Edge et al. 2024, "From Local to Global: A Graph RAG Approach to
  Query-Focused Summarization", arXiv 2404.16130; docs at
  https://microsoft.github.io/graphrag/
- Traag, Waltman, and van Eck 2019, "From Louvain to Leiden", arXiv 1810.08473
- Guo et al. 2024, "LightRAG: Simple and Fast Retrieval-Augmented Generation",
  EMNLP 2025, arXiv 2410.05779; https://github.com/HKUDS/LightRAG
- Zaratiana et al. 2023, "GLiNER", NAACL 2024, arXiv 2311.08526;
  https://github.com/urchade/GLiNER
- Stepanov and Shtopko 2024, "GLiNER multi-task", arXiv 2406.12925
- https://github.com/MaartenGr/BERTopic and https://maartengr.github.io/KeyBERT/
- https://github.com/INESCTEC/yake, https://github.com/gusye1234/nano-graphrag
- Data Aspirant, "GraphRAG: When Your RAG Needs to Connect the Dots", 2026,
  https://dataaspirant.com/blog/graphrag/
- LazyGraphRAG: https://microsoft.github.io/graphrag/ and
  https://www.microsoft.com/en-us/research/blog/lazygraphrag-setting-a-new-standard-for-quality-and-cost/
- "The Evolution of GraphRAG", Microsoft Research, 2026:
  https://www.microsoft.com/en-us/research/story/the-evolution-of-graphrag-advancing-systems-and-evaluation-together/
- RAGSearch, "Do We Still Need GraphRAG?", arXiv 2604.09666 (2026)
- Zeng et al. 2025, unbiased GraphRAG evaluation; GraphRAG-Bench, ICLR 2026,
  as summarized at https://www.conceptualise.de/en/blog/graphrag-vs-vector-rag-vs-agentic-retrieval
- "LLM-empowered knowledge graph construction: A survey", arXiv 2510.20345
- Khorshidi et al. 2025, "ODKE+: Ontology-Guided Open-Domain Knowledge
  Extraction with LLMs", arXiv 2509.04696
- Rasmussen et al. 2025, "Zep: A Temporal Knowledge Graph Architecture for
  Agent Memory", arXiv 2501.13956
- Atlan, "Knowledge Graph Construction for AI: The Enterprise Data Graph",
  2026; Splink, Zingg, and dedupe documentation via the Awesome Entity
  Resolution list
- Coyle, "Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley",
  corpus/ entry ingested 2026-11-30; source of the taxonomy,
  ontology, knowledge graph, guardrails ladder, the borrow list (schema.org,
  FOAF, SKOS), Onto Explorer, owl:sameAs identity merging, and the Pydantic,
  SHACL, SPARQL, SWRL, ODRL, and PROV-O toolkit
- Corpus format evidence: inline alias pairs of the form (as heard: "Beam")
  in the Coyle and "He Built An AI Software Factory" entries (2026-11-30);
  bare "(as heard)" marks in the Anthropic entry
- Repo statistics: GitHub API, retrieved 2026-11-29
