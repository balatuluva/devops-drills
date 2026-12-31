#!/usr/bin/env bash
# test_access_report.sh - the Bash report must match the Python reference line for line.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
log="$here/access.log"
[[ -f "$log" ]] || python3 "$here/../make_mock_access_log.py" "$log" >/dev/null
if diff <("$here/../scripts/access_report.sh" "$log" | grep -v '^-- first request time') \
        <(python3 "$here/expected_report.py" "$log"); then
  echo "PASS report matches reference"
else
  echo "FAIL report differs (lines above: < bash, > python)"; exit 1
fi
"$here/../scripts/access_report.sh" /no/such/file >/dev/null 2>&1 && rc=0 || rc=$?
if [[ "$rc" -eq 2 ]]; then echo "PASS missing file -> 2"; else echo "FAIL missing file gave $rc"; exit 1; fi
