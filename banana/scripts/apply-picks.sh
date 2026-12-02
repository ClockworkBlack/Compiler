#!/usr/bin/env bash
# Applies banana/picks.tsv and then banana/patches/*.patch to a Banana Native checkout.
# Usage: apply-picks.sh <checkout> <banana folder> <diff out>
# picks.tsv columns: <commit SHA> TAB <paths, space-separated> [TAB <ref to fetch it from>]
# Each pick takes only the listed paths of one upstream commit (its diff against its parent), applied
# with a three-way merge. Any conflict stops the build. The combined diff is written to <diff out>.
set -euo pipefail
SRC=${1:?checkout}; KIT=$(cd "${2:?banana folder}" && pwd); OUT=$(realpath -m "${3:?diff out}")
cd "$SRC"
git config user.name "banana-f7"; git config user.email "banana-f7@users.noreply.github.com"
BASE=$(git rev-parse HEAD)

while IFS=$'\t' read -r sha paths ref; do
  [[ -z "${sha// }" || "$sha" == \#* ]] && continue
  echo "== pick $sha: $paths${ref:+ (from $ref)}"
  if [ -n "${ref:-}" ] && ! git cat-file -e "$sha^{commit}" 2>/dev/null; then git fetch --quiet --depth 2 origin "$ref"; fi
  git cat-file -e "$sha^{commit}" 2>/dev/null || git fetch --quiet --depth 2 origin "$sha"
  git cat-file -e "$sha^1^{commit}" 2>/dev/null || git fetch --quiet --deepen 1 origin "$sha"
  # shellcheck disable=SC2086
  git diff --binary "$sha^1" "$sha" -- $paths > /tmp/pick.diff
  if [ ! -s /tmp/pick.diff ]; then echo "::error::pick $sha changes none of: $paths"; exit 1; fi
  git apply --3way --index /tmp/pick.diff || { echo "::error::pick $sha does not apply on $(git describe --tags --always "$BASE")"; git status --short; exit 1; }
  git commit --quiet -m "pick $(git log -1 --format='%h %s' "$sha") [$paths]"
done < "$KIT/picks.tsv"

shopt -s nullglob
for p in "$KIT"/patches/*.patch; do
  echo "== patch $(basename "$p")"
  git am --3way "$p" || { echo "::error::$(basename "$p") does not apply"; git am --abort || true; exit 1; }
done

git log --oneline "$BASE"..HEAD
git diff "$BASE" HEAD > "$OUT"
git diff --stat "$BASE" HEAD
