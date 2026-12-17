#!/usr/bin/env bash
# Render a deck through PowerPoint, one at a time.
#
# render.sh drives PowerPoint's "active presentation", so two renders running at once would
# close each other's files. This wrapper takes a lock first (a directory, which mkdir creates
# atomically) and releases it afterwards, so several people or agents can call it safely.
#
# Usage: render_locked.sh deck.pptx out-dir
set -euo pipefail
LOCK=/tmp/ppt-render.lock
for _ in $(seq 1 600); do
  if mkdir "$LOCK" 2>/dev/null; then break; fi
  # a lock older than 10 minutes is stale (a crashed render): remove it
  if [ -d "$LOCK" ] && [ -n "$(find "$LOCK" -maxdepth 0 -mmin +10 2>/dev/null)" ]; then rmdir "$LOCK" 2>/dev/null || true; fi
  sleep 1
done
[ -d "$LOCK" ] || { echo "could not take the render lock" >&2; exit 1; }
trap 'rmdir "$LOCK" 2>/dev/null || true' EXIT
/Users/briandavison/WebstormProjects/Module/reference/slides/render.sh "$@"
