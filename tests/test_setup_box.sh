#!/usr/bin/env bash
# tests/test_setup_box.sh — run as root inside a throwaway container.
# Usage: bash tests/test_setup_box.sh scripts/setup_box.sh
set -u
script="${1:?usage: test_setup_box.sh PATH_TO_SCRIPT}"
conf="${CONF_DIR:-/etc/setup_box}/app.conf"
pass=0
fail=0

check() { # check NAME ACTUAL EXPECTED
  if [ "$2" = "$3" ]; then
    echo "PASS $1"; pass=$((pass + 1))
  else
    echo "FAIL $1 (expected '$3', got '$2')"; fail=$((fail + 1))
  fi
}

out=$(bash "$script"); rc=$?
check test_first_run_exits_0 "$rc" 0
check test_first_run_reports_changes "$( [ "$(tail -n 1 <<<"$out")" != "changes=0" ] && echo yes || echo no)" yes

out=$(bash "$script"); rc=$?
check test_second_run_exits_0 "$rc" 0
check test_second_run_changes_0 "$(tail -n 1 <<<"$out")" "changes=0"

rm -f "$conf"
out=$(bash "$script"); rc=$?
check test_deleted_config_repaired "$(tail -n 1 <<<"$out")" "changes=1"

echo "passed=$pass failed=$fail"
[ "$fail" -eq 0 ]
