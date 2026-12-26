#!/usr/bin/env bash
# test_svc_check.sh - runs svc_check.sh against a fake systemctl. No real units needed.
set -uo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
script="$here/../scripts/svc_check.sh"
export SYSTEMCTL="$here/fake_systemctl.sh"
pass=0; fail=0

check() {  # check NAME EXPECTED_RC ACTUAL_RC
  if [[ "$2" == "$3" ]]; then echo "PASS $1"; pass=$((pass + 1))
  else echo "FAIL $1 (expected $2, got $3)"; fail=$((fail + 1)); fi
}

FAKE_ACTIVE="cron ssh" "$script" cron ssh >/dev/null; check "all active -> 0" 0 $?
FAKE_ACTIVE="cron" "$script" cron ssh >/dev/null; check "one inactive -> 1" 1 $?
"$script" >/dev/null 2>&1; check "no units -> 2" 2 $?
"$script" -x cron >/dev/null 2>&1; check "unknown option -> 2" 2 $?
"$script" -l >/dev/null 2>&1; check "-l without value -> 2" 2 $?
out="$(FAKE_ACTIVE="cron" "$script" -q cron ssh)"; rc=$?
check "quiet prints nothing" "" "$out"; check "quiet keeps exit code" 1 "$rc"
log="$(mktemp)"; trap 'rm -f "$log"' EXIT
FAKE_ACTIVE="" "$script" -q -l "$log" ssh; grep -q "FAIL ssh (inactive)" "$log"; check "log file written" 0 $?

echo "passed=$pass failed=$fail"
[[ "$fail" -eq 0 ]]
