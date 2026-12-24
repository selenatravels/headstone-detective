#!/bin/sh
# Build the zip that people upload in Claude (Customize > Skills).
# Run from anywhere: tools/build-zip.sh
# Writes dist/headstone-detective-vX.Y.Z.zip using the version in plugin.json.
set -eu
ROOT=$(cd "$(dirname "$0")/.." && pwd)
PLUGIN="$ROOT/plugins/headstone-detective"
VERSION=$(sed -n 's/.*"version": *"\([^"]*\)".*/\1/p' "$PLUGIN/.claude-plugin/plugin.json" | head -n 1)
[ -n "$VERSION" ] || { echo "No version found in plugin.json" >&2; exit 1; }
mkdir -p "$ROOT/dist"
OUT="$ROOT/dist/headstone-detective-v$VERSION.zip"
[ ! -e "$OUT" ] || { echo "$OUT already exists; bump the version or delete it first" >&2; exit 1; }
cd "$PLUGIN/skills"
zip -r -X "$OUT" headstone-detective -x '*/__pycache__/*' '*.DS_Store' >/dev/null
echo "Built $OUT"
