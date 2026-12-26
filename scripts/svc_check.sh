#!/usr/bin/env bash
# svc_check.sh - report whether systemd units are active.
# Usage: svc_check.sh [-l LOGFILE] [-q] [-h] UNIT...
# Exit codes: 0 all active, 1 at least one not active, 2 usage error.
set -euo pipefail

SYSTEMCTL="${SYSTEMCTL:-systemctl}"   # tests point this at a fake
logfile=""
quiet=0

usage() {
  echo "usage: $(basename "$0") [-l LOGFILE] [-q] [-h] UNIT..." >&2
}

say() {
  if [[ "$quiet" -eq 0 ]]; then
    echo "$1"
  fi
  if [[ -n "$logfile" ]]; then
    echo "$(date -Is) $1" >> "$logfile"
  fi
}

while getopts ":l:qh" opt; do
  case "$opt" in
    l)
      logfile="$OPTARG"
      ;;
    q)
      quiet=1
      ;;
    h)
      usage
      exit 0
      ;;
    :)
      echo "error: -$OPTARG requires an argument" >&2
      usage
      exit 2
      ;;
    \?)
      echo "error: unknown option -$OPTARG" >&2
      usage
      exit 2
      ;;
  esac
done

shift $((OPTIND - 1))
if [[ $# -eq 0 ]]; then
  usage
  exit 2
fi

failed=0
for unit in "$@"; do
  state="$("$SYSTEMCTL" is-active "$unit" 2>/dev/null || true)"
  if [[ "$state" == "active" ]]; then
    say "OK   $unit"
  else
    say "FAIL $unit ($state)"
    failed=1
  fi
done

exit "$failed"
