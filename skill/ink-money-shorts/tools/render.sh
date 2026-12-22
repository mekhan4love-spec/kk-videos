#!/bin/bash
# render.sh <name> — renders story.mjs in two halves, joins, adds mix.wav -> out/<name>.mp4, then runs qc.sh
set -e; N="${1:?file name}"; T=$(python3 -c "import json;print(round(json.load(open('marks.json'))['end']*24))"); H=$((T/2/48*48))
node story.mjs film 0 $H v0.mp4 & A=$!; node story.mjs film $H $T v1.mp4 & B=$!; wait $A; wait $B
printf "file v0.mp4\nfile v1.mp4\n" > l.txt; D=$(python3 -c "print($T/24)")
ffmpeg -v error -y -f concat -safe 0 -i l.txt -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -b:v 4900k -maxrate 9M -bufsize 14M -pix_fmt yuv420p -g 48 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 224k -t $D -movflags +faststart "out/$N.mp4"
bash qc.sh "out/$N.mp4"
