#!/usr/bin/env bash
# Build every asset the profile README points at. Safe to run twice: the outputs are a
# pure function of the GitHub API plus the committed generators, so re-running after a
# rejected push is always correct.
set -euo pipefail
cd "$(dirname "$0")/.."

python3 tools/badges.py
python3 tools/render.py

# Static raster fallbacks, only if a headless browser happens to be on this machine.
CHROME=""
for c in google-chrome google-chrome-stable chromium chromium-browser; do
  if command -v "$c" >/dev/null 2>&1; then CHROME="$c"; break; fi
done
if [ -n "$CHROME" ]; then
  set -- banner 1600 360 snake 916 218 stats 880 268 languages 880 300 milestones 1208 158
  while [ "$#" -ge 3 ]; do
    n="$1"; w="$2"; h="$3"; shift 3
    "$CHROME" --headless --disable-gpu --force-prefers-reduced-motion \
      --default-background-color=151514ff --window-size="$w,$h" --hide-scrollbars \
      --screenshot="assets/$n.png" "file://$PWD/assets/$n.svg" >/dev/null 2>&1 \
      || echo "warning: could not rasterise $n, keeping the committed PNG"
  done
else
  echo "no headless browser found; keeping the committed PNG fallbacks"
fi

python3 tools/verify.py
