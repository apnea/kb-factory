# sage-trial leftovers

Runtime artifacts from the pre-migration sage-wiki trial at
`~/src/sage-trial` (the sibling directory this repo's `sage/` was migrated
from on 2026-12-03), copied 2026-12-16 before that directory is retired.

- `events/` — event-log files written at the trial project root during
  round-1/2 runs on 2026-12-02. The only pieces of the old project not
  present in the migrated tree.
- `usage.jsonl` — engine usage log from the old `.sage/` store.

Not preserved: `engine.lock` (zero bytes), `wiki.db` (the migrated store in
`sage/.sage/` is newer and was verified current), `wiki/`, `raw/`,
`config.yaml` (all byte-identical to `sage/` at copy time). A full
pre-migration backup also sits in `~/src/sage-trial-backup/`.
