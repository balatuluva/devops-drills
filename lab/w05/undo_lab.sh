#!/usr/bin/env bash
# undo_lab.sh - builds a throwaway repo with 3 commits for the revert/reset/stash lab.
set -euo pipefail
lab="${1:-/tmp/undo-lab}"
rm -rf -- "$lab"
git init -q -b main "$lab"
cd "$lab"
git config user.name "Lab User"
git config user.email "lab@example.invalid"
for n in 1 2 3; do
  echo "line $n" >> notes.txt
  git add notes.txt
  git commit -q -m "add line $n"
done
git log --oneline
echo "lab ready in $lab"
