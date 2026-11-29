#!/bin/sh
# take.sh <images.json> <id>...: ingest ~/Downloads/crochet_<id>.png (downloaded from the film's ChatGPT chat), keep the original
# in <film>/chatgpt-originals/. Set CHAT to the film's chat URL (personal: never write it into a committed file).
J=$1; shift; F=$(cd "$(dirname "$J")" && pwd); LIB=${LIB:-D:/lemo-opuscar-custom/lemo-opuscar-custom}
D="${USERPROFILE:-$HOME}/Downloads"; mkdir -p "$F/chatgpt-originals"; PY="$LIB/.venv/Scripts/python.exe"; [ -x "$PY" ] || PY="$LIB/.venv/bin/python"
for id in "$@"; do
  [ -f "$D/crochet_$id.png" ] || { echo "missing $D/crochet_$id.png"; continue; }
  (cd "$LIB" && PYTHONUTF8=1 "$PY" core/assets/chatgpt_images.py ingest "$F/$(basename "$J")" $id ${CHAT:+--chat "$CHAT"} --file "$D/crochet_$id.png" --keep | tail -1)
  mv -f "$D/crochet_$id.png" "$F/chatgpt-originals/"
done
