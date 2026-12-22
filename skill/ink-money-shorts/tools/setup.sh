#!/bin/bash
# setup.sh <project_dir> — new video project with the engine, audio kit, fonts and soundfont
set -e; K="$(cd "$(dirname "$0")/.." && pwd)"; P="${1:?project dir}"; mkdir -p "$P"/{el,out,qc,ref}
cp "$K"/engine/*.mjs "$K"/audio/*.py "$K"/tools/*.py "$K"/tools/*.sh "$P"/; cp "$K"/ref/Poppins-Bold.ttf "$P"/ref/; cp "$K"/ref/FluidR3.sf3 "$P"/
[ -f "$P/story.mjs" ] || cp "$K"/engine/story_template.mjs "$P"/story.mjs
cd "$P"; rm -f story_template.mjs; echo '{"type":"module"}' > package.json
npm i --silent --no-audit --no-fund @napi-rs/canvas @fontsource/{limelight,bangers,bebas-neue,abril-fatface,monoton,rye,special-elite,poiret-one} >/dev/null
python3 -c "import tinysoundfont,pyloudnorm,soundfile,scipy,faster_whisper,num2words" 2>/dev/null || pip install -q --break-system-packages tinysoundfont pyloudnorm soundfile scipy faster-whisper num2words
echo "ready: $P"
