#!/bin/sh
# Rebuild the demo film ข้าวเหนียวมะม่วงจิ๋ว (1080×1920, 24 fps, 8.7 s): cut → mix → mux.
# The moving shots in flow/ come from Google Flow (Veo 3.1 Lite) and the sounds in sfx/ from ElevenLabs
# (see CREDITS); this script generates nothing. tools/sfx_eleven.py remakes a sound you delete (costs characters).
set -e
LIB=${LIB:-D:/lemo-opuscar-custom/lemo-opuscar-custom}
HERE=$(cd "$(dirname "$0")" && pwd)
OUT=${OUT:-$HERE/../build}
export LIB OUT PYTHONUTF8=1
[ -f "$LIB/core/audio/sfx.py" ] || { echo "set LIB to the Lemo-Opuscar library folder"; exit 1; }
mkdir -p "$OUT"
PY="$LIB/.venv/bin/python"; [ -x "$PY" ] || PY="$LIB/.venv/Scripts/python.exe"
"$PY" "$HERE/tools/cut.py"
"$PY" "$HERE/tools/mix.py"
"$PY" "$HERE/tools/mux.py"
echo "done → $OUT/test.mp4"
