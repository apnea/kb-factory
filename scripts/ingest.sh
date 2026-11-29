#!/usr/bin/env bash
# Ingest YouTube URLs into knowledge_base/ using summarize.
# Default backend: opencode (Z.ai coding plan via the local opencode login).
# With -m free, routes through the built-in OpenRouter free-model preset
# instead — requires OPENROUTER_API_KEY (env or ~/.summarize/config.json env);
# without a key summarize silently falls back to opencode.
#
# Usage: scripts/ingest.sh [-m MODEL] URL [URL ...]
#   -m MODEL   summarize model id, e.g. "free" or "openrouter/google/gemini-2.0-flash-exp:free"
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
KB_DIR="$DIR/../knowledge_base"
PROMPT="$DIR/kb-prompt.md"
# Run summarize from the repo root so the opencode session deterministically
# loads this project's AGENTS.md (plus the global ~/.config/opencode one).
cd "$DIR/.."
mkdir -p "$KB_DIR"

# Combine the task prompt with the agent-style payload (AGENTS.md) as-is, so
# updated agent-style versions flow in without editing this script. We use
# the compact AGENTS.md adapter, not .agent-style/RULES.md (108KB, ~27k
# tokens per ingest).
COMBINED_PROMPT="$(mktemp)"
trap 'rm -f "$COMBINED_PROMPT"' EXIT
{
  cat "$PROMPT"
  printf '\n\n---\n\n# Writing Style: agent-style (from AGENTS.md, authoritative for the entry prose)\n\n'
  cat "$DIR/../AGENTS.md"
} > "$COMBINED_PROMPT"

model=""
urls=()
while [ "$#" -gt 0 ]; do
  case "$1" in
    -m|--model)
      model="${2:?missing value for $1}"
      shift 2
      ;;
    --)
      shift
      while [ "$#" -gt 0 ]; do urls+=("$1"); shift; done
      ;;
    -*)
      echo "unknown flag: $1" >&2
      exit 1
      ;;
    *)
      urls+=("$1")
      shift
      ;;
  esac
done

if [ "${#urls[@]}" -eq 0 ]; then
  echo "usage: $0 [-m MODEL] URL [URL ...]" >&2
  exit 1
fi

if [ -n "$model" ]; then
  backend=(--model "$model")
else
  backend=(--cli opencode)
fi

for url in "${urls[@]}"; do
  title="$(yt-dlp --no-playlist --skip-download --print '%(title)s' "$url")"
  slug="$(printf '%s' "$title" | sed 's@[/:*?"<>|#]@@g' | tr -s ' ' | sed 's/^ //;s/ $//' | cut -c1-120)"
  out="$KB_DIR/$slug.md"
  echo "ingesting $url"
  echo "  -> $out"
  {
    printf '# %s\n# %s\n# ingested %s via summarize + opencode\n\n' "$title" "$url" "$(date +%F)"
    summarize "$url" "${backend[@]}" --prompt-file "$COMBINED_PROMPT" --plain --timeout 10m
  } > "$out"
  echo "  done: $(grep -c . "$out") lines"
done
