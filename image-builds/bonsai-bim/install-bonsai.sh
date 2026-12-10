#!/bin/sh
set -eu

marker=/config/.kiunit-bonsai-0.9.0-post1-installed
log=/config/.kiunit-bonsai-install.log
[ -f "$marker" ] && exit 0

command -v blender >/dev/null 2>&1 || {
  echo "blender executable not found" >&2
  exit 1
}

mkdir -p /config
chown -R "${PUID:-1000}:${PGID:-1000}" /config 2>/dev/null || true

# Blender 5.1+ supports extension installation through the CLI.
# Install from Blender Extensions and enable it for the persisted /config profile.
if command -v s6-setuidgid >/dev/null 2>&1; then
  HOME=/config s6-setuidgid abc blender --background --command extension install bonsai -s -e >>"$log" 2>&1
  HOME=/config s6-setuidgid abc blender --background --command extension list >>"$log" 2>&1
else
  HOME=/config blender --background --command extension install bonsai -s -e >>"$log" 2>&1
  HOME=/config blender --background --command extension list >>"$log" 2>&1
fi

grep -qi 'bonsai' "$log" || {
  echo "Bonsai extension was not found after installation" >&2
  exit 1
}
touch "$marker"
