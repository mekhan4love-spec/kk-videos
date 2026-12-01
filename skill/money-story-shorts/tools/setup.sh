#!/bin/bash
# setup.sh <project dir>: new short's folder from the engine (Newton build = working starter), three.js r160,
# toon.js, Playwright link, faster-whisper. Safe to re-run.
set -e
SK="$(cd "$(dirname "$0")/.." && pwd)"; DST="${1:?usage: setup.sh ~/shorts/<slug>}"
mkdir -p "$DST"/{web,work,stills,frames_raw,frames,out,audio,el}
cp -n "$SK"/engine/web/* "$DST/web/"
cp -n "$SK"/engine/{render.mjs,timing.py,sheet.py,finish.sh} "$DST/"
cp -n "$SK"/engine/audio/* "$DST/audio/"
cp -n "$SK"/tools/{voice_prep.py,captions.py} "$DST/"
chmod +x "$DST/finish.sh"
cd "$DST/web"
[ -f package.json ] || printf '{ "name": "short", "private": true, "type": "module" }\n' > package.json
[ -d node_modules/three ] || npm i three@0.160.0 --no-audit --no-fund >/dev/null
cat toonbase.js cast.js > toon.js
cd "$DST"
if [ ! -e node_modules ]; then G=$(npm root -g); if [ -d "$G/playwright" ]; then ln -s "$G" node_modules; else npm i -g playwright >/dev/null && ln -s "$(npm root -g)" node_modules && npx playwright install chromium; fi; fi
python3 -c "import numpy, PIL" 2>/dev/null || pip install --break-system-packages -q numpy Pillow
python3 -c "import faster_whisper" 2>/dev/null || pip install --break-system-packages -q faster-whisper || echo "faster-whisper not installed: voice_prep.py will fall back to timing.py"
command -v ffmpeg >/dev/null || echo "!! ffmpeg missing"
echo "ready: $DST  (web/ holds the Newton starter: replace the world in main.js and the shots in story.js)"
