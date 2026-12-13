#!/usr/bin/env bash
# Accept tag content that reached main, including through a squash merge.
set -euo pipefail
tag=${1:?release commit}
main=${2:?reviewed main reference}
if git merge-base --is-ancestor "$tag" "$main"; then
  exit 0
else
  [[ $? == 1 ]] || exit 1
fi
tree=$(git rev-parse --verify "$tag^{tree}")
git log --format=%T "$main" | awk -v tree="$tree" '$0 == tree { found=1 } END { exit !found }'
