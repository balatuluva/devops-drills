#!/usr/bin/env bash
# fake_systemctl.sh - stands in for systemctl in tests.
# Units listed in FAKE_ACTIVE (space separated) are "active"; others "inactive".
if [[ "${1:-}" != "is-active" ]]; then echo "fake: only is-active" >&2; exit 99; fi
for u in ${FAKE_ACTIVE:-}; do
  if [[ "$u" == "${2:-}" ]]; then echo "active"; exit 0; fi
done
echo "inactive"
exit 3
