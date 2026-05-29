#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT_DIR="$ROOT/dist"
mkdir -p "$OUT_DIR"
cd "$(dirname "$ROOT")"
zip -r "$OUT_DIR/serenity-invest-skill.zip" "$(basename "$ROOT")" -x "*/.git/*" "*/__pycache__/*" "*/dist/*" >/dev/null
cp "$OUT_DIR/serenity-invest-skill.zip" "$OUT_DIR/serenity-invest-skill.skill"
echo "Wrote $OUT_DIR/serenity-invest-skill.zip and .skill"
