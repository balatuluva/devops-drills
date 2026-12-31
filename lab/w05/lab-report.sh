#!/usr/bin/env bash
# lab-report.sh - oneshot job: writes a tiny mock disk report to the journal.
set -euo pipefail
echo "lab-report: $(date -Is) root fs use $(df --output=pcent / | tail -1 | tr -d '')"
