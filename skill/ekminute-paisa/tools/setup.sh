#!/bin/bash
# setup.sh [work_dir]  -> a folder with the engine compiled and the three example films ready to look at
set -e; K="$(cd "$(dirname "$0")/.." && pwd)"; P="${1:-/home/claude/paisa}"; mkdir -p "$P/st"
cp "$K"/engine/*.py "$K"/engine/e.c "$P"/; cp -r "$K"/engine/fonts "$P"/; cp "$K"/tools/*.sh "$P"/
for f in "$K"/examples/*/; do n=$(basename "$f"); [ -d "$P/$n" ] || cp -r "$f" "$P/$n"; done
python3 -c "import cairocffi,cv2,scipy,soundfile,PIL" 2>/dev/null || pip install -q --break-system-packages cairocffi opencv-python-headless scipy soundfile pillow
python3 -c "import faster_whisper" 2>/dev/null || pip install -q --break-system-packages faster-whisper
gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC "$P/e.c" -o "$P/e.so" -lm; echo "ready: $P"
