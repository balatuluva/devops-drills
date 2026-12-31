#!/usr/bin/env bash
# lab-heartbeat.sh - mock service: prints a heartbeat every 10 seconds.
# FAIL_AFTER=N makes it exit 1 after N beats (for the restart drill).
set -euo pipefail
n=0
while true; do
  n=$((n + 1))
  echo "heartbeat $n from mock-service"
  if [[ -n "${FAIL_AFTER:-}" && "$n" -ge "$FAIL_AFTER" ]]; then
    echo "mock failure after $n beats" >&2
    exit 1
  fi
  sleep 10
done
