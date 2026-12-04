#!/usr/bin/env bash
# Clone the upstream source trees this knowledge base was checked against.
#
#   expert/tools/fetch_sources.sh [DEST] [--pinned|--latest]
#
# DEST      where the trees go (default: $EXPERT_SRC or ~/.cache/expert-src)
# --pinned  check out the exact commits in pins.json (default): use this to read
#           the files next to the code they describe, or to re-run the checker
# --latest  check out each project's newest commit: use this to see what has
#           moved since the pin (then run tools/check_anchors.py --all)
#
# Nothing is written into the repository. About 1 GB of disk with history.
set -euo pipefail

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
pins="$here/../pins.json"
dest="${EXPERT_SRC:-$HOME/.cache/expert-src}"
mode="--pinned"
for arg in "$@"; do
  case "$arg" in
    --pinned|--latest) mode="$arg" ;;
    *) dest="$arg" ;;
  esac
done
mkdir -p "$dest"

python3 -I - "$pins" <<'PY' | while IFS=$'\t' read -r dir url commit since subs; do
import json, sys
for name, p in json.load(open(sys.argv[1]))["projects"].items():
    print(p["dir"], p["clone_url"], p["commit"], p.get("history_since") or "-", " ".join(p.get("submodules", [])) or "-", sep="\t")
PY
  echo "== $dir  ($url)"
  if [ ! -d "$dest/$dir/.git" ]; then
    if [ "$since" = "-" ]; then
      git clone -q "$url" "$dest/$dir"
    else
      # History from this date on is enough for the commits the files cite.
      git clone -q --shallow-since="$since" "$url" "$dest/$dir"
    fi
  else
    git -C "$dest/$dir" fetch -q origin
  fi
  if [ "$mode" = "--pinned" ]; then
    git -C "$dest/$dir" checkout -q --detach "$commit"
  else
    git -C "$dest/$dir" checkout -q --detach origin/HEAD
  fi
  if [ "$subs" != "-" ]; then
    # shellcheck disable=SC2086
    git -C "$dest/$dir" submodule update -q --init --depth 1 $subs
  fi
  git -C "$dest/$dir" log -1 --format='   at %h  %cd  %s' --date=short
done

echo
echo "Sources are in $dest"
echo "Check the knowledge base:  EXPERT_SRC=$dest python3 -I expert/tools/check_anchors.py --all"
