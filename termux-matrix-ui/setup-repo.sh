#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail

REPO="https://rex879489-source.github.io/termux-matrix-ui"
SOURCE_FILE="$PREFIX/etc/apt/sources.list.d/termux-matrix-ui.list"

mkdir -p "$(dirname "$SOURCE_FILE")"
echo "deb [trusted=yes] ${REPO} stable main" > "$SOURCE_FILE"

pkg update
echo
echo "Termux Matrix UI package source added."
echo "Install with: pkg install termux-matrix-ui"
