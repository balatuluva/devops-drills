#!/usr/bin/env bash
# trap_toy.sh - shows that an EXIT trap cleans up however the script ends.
set -euo pipefail

workdir="$(mktemp -d)"
echo "created $workdir"

cleanup() {
  rm -rf -- "$workdir"
  echo "cleanup: removed $workdir"
}
trap cleanup EXIT

echo "mock data" > "$workdir/report.txt"
echo "working... (pid $$)"
case "${1:-}" in
  fail) echo "simulating a failure"; false ;;
  wait) sleep 60 ;;
  *)    echo "finished normally" ;;
esac
