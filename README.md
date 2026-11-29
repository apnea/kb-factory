# kb-factory

A small pipeline that turns YouTube videos into condensed, style-consistent
knowledge-base entries. It replaces copy-pasting transcripts into free
web tools: one command fetches the captions, condenses them, and writes a
markdown entry named after the video.

We use the [agent-style](.agent-style/RULES.md) rules in every prompt because
they make a measurable difference:

- Regenerated entries dropped all em dashes and contractions and gained
  consistent title-case headings.
- The style travels with the pipeline, so entries stay consistent across
  runs and models.
- The rules live in `AGENTS.md`, so a new agent-style version flows into
  future ingests with no maintenance.

## How it works

```
YouTube URL
   |
   v
summarize            caption fetch (published tracks first, yt-dlp fallback)
   |                 + LLM condensing (task prompt + agent-style rules)
   v
knowledge_base/<video title>.md
```

Two prompt layers steer the output, combined at runtime by `scripts/ingest.sh`:

- `scripts/kb-prompt.md` — the task: strip sponsor reads and filler, keep every
  substantive claim, and append a "People and Artifacts Referenced" section
  listing everyone the speaker names with their papers, tools, books, and repos.
- `AGENTS.md` — the [agent-style](.agent-style/RULES.md) writing ruleset,
  included verbatim so updated versions flow in automatically.

Entries carry a provenance header (title, source URL, ingest date). Names
mis-transcribed by auto-captions are marked inline as "(as heard: ...)".

## Requirements

- Node.js 24+ and [`summarize`](https://github.com/steipete/summarize):
  `npm install -g @steipete/summarize`
- An authenticated model backend. The default is the
  [OpenCode](https://opencode.ai) CLI (`--cli opencode`), which reuses your
  existing login (here: the Z.ai GLM coding plan). Alternative: a free
  OpenRouter key in the environment (`OPENROUTER_API_KEY`), then `-m free`.
- `yt-dlp` on PATH (used for title lookup and caption fallback).
- [agent-style](.agent-style/RULES.md), the writing-ruleset prompt payload.
  It is installed in this repo (`AGENTS.md` plus `.agent-style/RULES.md`), so
  a clone already contains it. It is still a requirement rather than optional
  documentation: `scripts/ingest.sh` reads `AGENTS.md` and folds it into every
  prompt, so the pipeline fails or loses its style rules without it.

## Usage

```bash
scripts/ingest.sh "https://www.youtube.com/watch?v=VIDEO_ID"
scripts/ingest.sh -m free "https://youtu.be/VIDEO_ID"   # OpenRouter free tier
```

Multiple URLs per call work. After ingesting, rebuild the semantic index for
`knowledge_base/` in your editor/agent setup (here: `/index` in OpenCode,
registered in `.opencode/codebase-index.json`).

## Layout

```
knowledge_base/    generated entries (the point of the repo)
scripts/           ingest.sh + the task prompt
AGENTS.md          style ruleset payload, combined into every ingest prompt
.agent-style/      full agent-style rule bodies (reference)
.opencode/         knowledge-base registration for semantic search
```

## Caveats

Auto-captions garble names. Entries flag suspicious ones with "(as heard:)".
Entries are grounded in the transcript only; enrichment (canonical links,
attributions the video does not state) is a separate manual pass. Generated
on this machine with `summarize` + OpenCode/GLM.
