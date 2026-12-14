#!/usr/bin/env bash
# Render a tool icon onto the shared white rounded tile used in the Experience section.
#
# Usage:  scripts/make_tile.sh <key> <icon-file-or-url> [padding]
#   key      output name, e.g. "python" -> assets/tools/python.png
#   icon     local SVG/PNG path, or a URL (downloaded first)
#   padding  inner padding in px on the 128px tile (default 22; PNG logos usually look right at 14)
#
# Example:
#   scripts/make_tile.sh python https://devicons.io/devicons/icons/python.svg
#
# Needs Google Chrome (headless) for rendering. After running, refresh the ?v= hashes
# in README.md (see HANDOFF.md) so browsers fetch the new image.
set -euo pipefail

key="$1"; src="$2"; pad="${3:-22}"
repo="$(cd "$(dirname "$0")/.." && pwd)"
chrome="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

if [[ "$src" == http* ]]; then
  ext="${src##*.}"; ext="${ext%%\?*}"
  curl -sfL -o "$tmp/icon.$ext" "$src"
  src="$tmp/icon.$ext"
fi
src="$(cd "$(dirname "$src")" && pwd)/$(basename "$src")"

cat > "$tmp/tile.html" <<EOF
<html><body style="margin:0;background:transparent"><div style="box-sizing:border-box;width:128px;height:128px;border-radius:28px;background:#fff;border:2px solid #d0d7de;display:flex;align-items:center;justify-content:center;padding:${pad}px"><img src="file://$src" style="width:100%;height:100%;object-fit:contain"></div></body></html>
EOF

"$chrome" --headless=new --disable-gpu --hide-scrollbars --default-background-color=00000000 \
  --screenshot="$repo/assets/tools/$key.png" --window-size=128,128 \
  --allow-file-access-from-files "file://$tmp/tile.html" 2>/dev/null
echo "wrote assets/tools/$key.png"
