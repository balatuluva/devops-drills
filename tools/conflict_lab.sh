#!/usr/bin/env bash
# conflict_lab.sh — build a throwaway repo that has a merge conflict
set -euo pipefail
lab=$(mktemp -d)
cd "$lab"
git init -q -b main
git config user.name "Lab User"; git config user.email "lab@example.invalid"
echo "colour=blue" > app.conf
git add app.conf && git commit -qm "base config"
git switch -qc feature
echo "colour=green" > app.conf && git commit -qam "feature: green"
git switch -q main
echo "colour=red" > app.conf && git commit -qam "main: red"
#git merge feature || true
git merge feature
git status --short
echo "lab repo: $lab"
