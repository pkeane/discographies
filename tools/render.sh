#!/bin/bash
# Render every view of an artist's page in headless Chrome, then check it.
# usage: tools/render.sh artist OUT   -> OUT/<view>.dom, OUT/<view>1100.png, OUT/<view>500.png
C="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
T=$(cd "$(dirname "$0")" && pwd); P="$T/../$1/index.html"; O=$2
[ -f "$P" ] && [ -n "$O" ] || { echo "usage: render.sh artist OUT"; exit 1; }
mkdir -p "$O"; O=$(cd "$O" && pwd); U="file://$(cd "$T/../$1" && pwd)/index.html"
V=$(grep -m1 '^const VIEWS' "$P" | grep -oE '[a-z]+:"' | tr -d ':"')
[ -n "$V" ] || { echo "no VIEWS line found in $P"; exit 1; }
rm -f "$O"/*.dom
for v in $V; do "$C" --headless=new --user-data-dir="$O/p$v" --dump-dom "$U#$v" > "$O/$v.dom" 2>/dev/null & done; wait
for w in 1100 500; do
  for v in $V; do "$C" --headless=new --user-data-dir="$O/s$v$w" --hide-scrollbars --window-size=$w,1500 --screenshot="$O/$v$w.png" "$U#$v" >/dev/null 2>&1 & done; wait
done
python3 -I "$T/check_page.py" "$O"
