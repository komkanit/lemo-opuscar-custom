#!/bin/sh
# Rebuild the demo film ไข่ดาวไหมพรม (1080×1920, 24 fps, 14 s): events → mix → picture → mux.
# The pictures in page/ come from ChatGPT (images.json, see CREDITS); this script never generates images.
set -e
LIB=${LIB:-D:/lemo-opuscar-custom/lemo-opuscar-custom}
HERE=$(cd "$(dirname "$0")" && pwd)
OUT=${OUT:-$HERE/../build}
export LIB OUT PYTHONUTF8=1
[ -f "$LIB/core/render/video.mjs" ] || { echo "set LIB to the Lemo-Opuscar library folder"; exit 1; }
mkdir -p "$OUT"
PY="$LIB/.venv/bin/python"; [ -x "$PY" ] || PY="$LIB/.venv/Scripts/python.exe"
cd "$LIB"
node core/render/events.mjs "$HERE/page" --size 1080x1920 --out "$OUT/events.json"
"$PY" "$HERE/tools/mix.py"
node core/render/video.mjs "$HERE/page" --fps 24 --workers 3 --size 1080x1920 --out "$OUT/video.mp4"
sh core/render/mux.sh "$OUT/video.mp4" "$OUT/mix.wav" "$OUT/test.mp4" 24 2
echo "done → $OUT/test.mp4"
