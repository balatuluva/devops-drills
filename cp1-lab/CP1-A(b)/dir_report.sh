#!/usr/bin/env bash
set -euo pipefail

# Bash script that takes a directory argument, exits 2 if the directory is missing, prints the 5 largest files and the total size, logs to a file, and passes ShellCheck
if [ "$#" -lt 1 ] || [ ! -d "$1" ]; then
    echo "Usage: $0 <directory>" >&2
    exit 2
fi

TARGET_DIR="$1"
LOG_FILE="${LOG_FILE:-$HOME/cp1-lab/dir_report.log}"
mkdir -p "$(dirname "$LOG_FILE")"

TOTAL_SIZE="$(du -sh "$TARGET_DIR" | awk '{print $1}')"
TOP_FILES="$(find "$TARGET_DIR" -type f -exec du -ab {} + 2>/dev/null | sort -nr | head -n 5 || true)"

{
    echo "=== Directory Report: $(date -u '+%Y-%m-%dT%H:%M:%SZ') ==="
    echo "Target: $TARGET_DIR"
    echo "Total size: $TOTAL_SIZE"
    echo "Top 5 largest files (bytes path):"
    if [ -n "$TOP_FILES" ]; then
        printf '%s\n' "$TOP_FILES"
    else
        echo "  (no files found)"
    fi
    echo ""
} | tee -a "$LOG_FILE"
