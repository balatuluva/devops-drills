#!/usr/bin/env bash
# access_report.sh - summary of a web access log using grep, awk, sort, uniq and sed.
# Usage: access_report.sh LOGFILE   Exit: 0 ok, 2 usage or missing file.
set -euo pipefail

if [[ $# -ne 1 || ! -r "$1" ]]; then
  echo "usage: $(basename "$0") LOGFILE" >&2
  exit 2
fi
log="$1"
# Keep only well-formed lines: IP, then a quoted request, then a 3-digit status.
valid="$(grep -E '^[0-9.]+ .* "[A-Z]+ [^ ]+ HTTP/[0-9.]+" [0-9]{3} ' "$log" || true)"

total="$(printf '%s\n' "$valid" | grep -c . || true)"
echo "requests: $total"

echo "-- status codes"
# TODO 1: one line per status code, lowest code first: "200 227"
printf '%s\n' "$valid" | awk '{print $9}' | sort | uniq -c | awk '{printf "%s %d\n", $2, $1}' | sort -k1,1n

echo "-- top 5 client IPs"
# TODO 2: five lines, most requests first, ties by IP: "77 198.51.100.5"
printf '%s\n' "$valid" | awk '{print $1}' | sort | uniq -c | awk '{printf "%d %s\n", $1, $2}' | sort -k1,1nr -k2,2 | head -n 5

echo "-- top 3 paths returning 404"
# TODO 3: three lines, most first, ties by path: "59 /old-page"
printf '%s\n' "$valid" | awk '$9 == "404" {print $7}' | sort | uniq -c | awk '{printf "%d %s\n", $1, $2}' | sort -k1,1nr -k2,2 | head -n 3

echo "-- 5xx rate"
# TODO 4: one line, one decimal place: "10.0%"
printf '%s\n' "$valid" | awk '$9 ~ /^5/ {bad++} END {printf "%.1f%%\n", (NR ? 100 * bad / NR : 0)}'

echo "-- skipped malformed lines: $(( $(wc -l < "$log") - total ))"
echo "-- first request time: $(printf '%s\n' "$valid" | head -n 1 | sed -E 's/.*\[([^]]+)\].*/\1/')"
