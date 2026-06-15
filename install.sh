#!/usr/bin/env bash
# Convenience installer for fx. Prefers pipx (isolated, on PATH); else pip --user.
set -euo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)"

if command -v pipx >/dev/null 2>&1; then
  echo "Installing fx with pipx…"
  pipx install --force "$SRC"
else
  echo "pipx not found — installing with pip --user…"
  python3 -m pip install --user "$SRC"
fi

echo
echo "Done. Run:  fx          (open current directory)"
echo "            fx ~/path   (open a directory)"
