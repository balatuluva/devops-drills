#!/usr/bin/env bash
# setup_box.sh — idempotent box setup. Safe to run any number of times.
# Settings (override with environment variables):
#   PACKAGES  space-separated apt packages   (default: "jq tree")
#   APP_USER  system user to create          (default: appuser)
#   CONF_DIR  folder for app.conf            (default: /etc/setup_box)
# Output: one line per item, "OK      <item>" or "CHANGED <item>",
#         then a final line "changes=<N>".   Exit 0 on success.
set -euo pipefail
PACKAGES="${PACKAGES:-jq tree}"
APP_USER="${APP_USER:-appuser}"
CONF_DIR="${CONF_DIR:-/etc/setup_box}"
CONF_FILE="$CONF_DIR/app.conf"
changes=0

log_ok() { printf 'OK      %s\n' "$*"; }
log_changed() { printf 'CHANGED %s\n' "$*"; changes=$((changes + 1)); }

ensure_package() { # ensure_package NAME
  # Installed already (dpkg -s succeeds)  -> log_ok "package NAME"
  # Missing -> apt-get update once, install quietly -> log_changed "package NAME"
  echo "TODO ensure_package $1"
}

ensure_user() { # ensure_user NAME
  # Exists (id -u succeeds) -> log_ok "user NAME"
  # Missing -> useradd --system --shell /usr/sbin/nologin NAME -> log_changed
  echo "TODO ensure_user $1"
}

ensure_file() { # ensure_file PATH CONTENT
  # Write CONTENT to a temp file. If PATH exists and cmp -s says identical
  # -> log_ok "file PATH". Otherwise create the folder, move temp into place,
  # chmod 644 -> log_changed "file PATH".
  # Example: ensure_file /etc/setup_box/app.conf $'mode=lab\nowner=appuser\n'
  echo "TODO ensure_file $1"
}

main() {
  for p in $PACKAGES; do ensure_package "$p"; done
  ensure_user "$APP_USER"
  ensure_file "$CONF_FILE" $'mode=lab\nowner='"$APP_USER"$'\n'
  echo "changes=$changes"
}

main "$@"
