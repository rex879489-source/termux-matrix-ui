#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
BUILD="$ROOT/build"
rm -rf "$BUILD"
mkdir -p "$BUILD/DEBIAN" "$BUILD/data/data/com.termux/files/usr/bin" \
  "$BUILD/data/data/com.termux/files/usr/share/termux-matrix-ui"

cp "$ROOT/debian/control" "$BUILD/DEBIAN/control"
cp "$ROOT/debian/postinst" "$BUILD/DEBIAN/postinst"
cp "$ROOT/debian/postrm" "$BUILD/DEBIAN/postrm"
chmod 755 "$BUILD/DEBIAN/postinst" "$BUILD/DEBIAN/postrm"

cat > "$BUILD/data/data/com.termux/files/usr/bin/termux-matrix-ui" <<'LAUNCHER'
#!/data/data/com.termux/files/usr/bin/sh
exec python /data/data/com.termux/files/usr/share/termux-matrix-ui/termux_matrix_ui.py "$@"
LAUNCHER

cp "$ROOT/src/termux_matrix_ui.py" \
 "$BUILD/data/data/com.termux/files/usr/share/termux-matrix-ui/termux_matrix_ui.py"
chmod 755 "$BUILD/data/data/com.termux/files/usr/bin/termux-matrix-ui"
chmod 644 "$BUILD/data/data/com.termux/files/usr/share/termux-matrix-ui/termux_matrix_ui.py"

mkdir -p "$ROOT/dist"
dpkg-deb --build --root-owner-group "$BUILD" "$ROOT/dist/termux-matrix-ui_1.0.0_all.deb"
echo "Built: dist/termux-matrix-ui_1.0.0_all.deb"
