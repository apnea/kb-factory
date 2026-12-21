# Backlog candidates (from PLANNING.md, dissolved 2026-12-20)

Candidate work items distilled from the former PLANNING.md. None are filed
on GitHub yet. Review each, then promote survivors to `apnea/kb-factory`
issues in one pass (suggested labels in parentheses). The corpus-era ideas
are deliberately `needs-triage`: judge them under the sage-first focus
before they become work.

## Sage-wiki trial

**Wire the MCP endpoint into OpenCode (ready-for-agent)**
Add http://localhost:3444/sse to the OpenCode config, run agent tool calls
against sage-wiki, and record the results in the trial plan's round notes.
Source: PLANNING.md next step (a).

**Probe the /v1 routes for computational access (ready-for-agent)**
v0.2.13 exposes entities, ontology, graph, provenance, and query routes on
port 3333. Assess which routes support bulk analysis; read-only SQLite
remains the fallback. See the round-3 findings in the trial plan. Source:
PLANNING.md next step (c).

**Review the 15 pending entity-resolution proposals (ready-for-human)**
Run `ontology resolve --review` in the stack and judge each proposed merge.
Human judgment on what names refer to the same person. Source: PLANNING.md
next step (b).

**Second knowledge base under `hub` (needs-triage)**
Decide whether to add a second knowledge base under sage-wiki's hub, and
what goes in it. Source: PLANNING.md next step (d); trial plan step 7.

**Write the trial verdict (ready-for-human)**
Close out the trial plan with a verdict on sage-wiki's role as the
knowledge layer. Carry the known deficiency: global-query community
selection collapses to one community on corpus-overview questions; the
digest script reading all community files directly is the robust end-user
artifact. Source: PLANNING.md Current State.

**Keep the alias table manual (ready-for-human)**
GLM entity resolution does not propose person-alias pairs, so "(as heard)"
aliases stay a hand-maintained table. Ongoing maintenance; shares surface
with entity resolution; Splink is the candidate tool if probabilistic
matching is ever needed at scale. Source: PLANNING.md pending note.

## Corpus-era enhancements (proposed needs-triage)

**Knowledge graph view**
Parse the "People and Artifacts Referenced" sections of all entries into an
entity graph (person to artifact to video) and render it as an interactive
HTML force-directed graph with pyvis, fed by per-entry entity sidecars
(JSON or YAML) written at ingest. Stage 1 of
knowledge_base/2026-12-01-knowledge-base-approaches.md.

**Knowledge cloud digest**
Periodic one-page distillation of the whole corpus: theme clusters from
Leiden communities while the corpus is small, key entities ranked by degree,
a term cloud from YAKE or KeyBERT, and one LLM summary pass. Note: this is
already the robust artifact for the community-collapse deficiency, so it
overlaps with the verdict work above.

**Corpus ask script (scripts/ask.sh)**
Retrieve relevant entries through sage-wiki's hybrid search (BM25 plus
vectors; /v1 API on port 3333 or the MCP search tools) and answer questions
with citations back to specific entries. The OpenCode semantic index is not
a candidate here: since 2026-12-21 it covers the notes, not the corpus.

**Overlap detection**
Before ingesting a new video, search sage-wiki for semantically similar
existing entries to flag duplicate coverage or merge candidates.
Entry-to-entry similarity over sage-wiki's bge-m3 embeddings covers this
without topic modeling.

**Channel and playlist ingest**
Bulk mode for a channel or playlist, with per-channel digests and
incremental skipping of already-ingested videos.

**Verification pass for "(as heard)" names**
Automatically verify flagged names against the web and patch entries with
confirmed canonical names and links. Shares the alias table with entity
resolution.

**Static-site export**
Publish `corpus/` as a browsable site with search, for example via
GitHub Pages.
