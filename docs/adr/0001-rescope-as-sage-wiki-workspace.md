# Re-scope kb-factory as a sage-wiki exploration workspace

The repo began as the video-to-entry ingest pipeline; the sage-wiki project
migrated in (2026-12-03) and the corpus it compiles over is that pipeline's
output. We re-scoped the repo: its identity is now a sage-wiki exploration
workspace, with the ingest pipeline and the corpus as supporting
infrastructure. The separation between the two information sets is internal
(relabelled in the docs), not a physical split, because the corpus couples
them: the pipeline writes it, sage-wiki reads it read-only.

## Considered Options

- **Split the pipeline material into its own repo.** Rejected: the corpus
  is shared by both sides, the sage-wiki migration into this repo was a
  deliberate recent decision a split would reverse, and for a solo project
  the broken links and split history outweigh cleaner fences.
- **Keep the pipeline as the repo's stated identity.** Rejected: the active
  goal is sage-wiki exploration, and the README's front door pointed at the
  pipeline, which had become background.
