#!/bin/bash
# qc.sh <file.mp4> — must print PASS on every line before posting
F="$1"; E=$(python3 -c "import json;print(round(json.load(open('marks.json'))['end']*24))"); mkdir -p qc
R=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=width,height,nb_read_packets -of csv=p=0 "$F"); [ "$R" = "1080,1920,$E" ] && echo "PASS size/frames $R" || echo "FAIL size/frames $R expected 1080,1920,$E"
X=$(ffmpeg -hide_banner -nostats -i "$F" -vf "freezedetect=n=0.0003:d=0.4,blackdetect=d=0.05:pix_th=0.08" -an -f null - 2>&1 | grep -E "freeze_start|black_start"); [ -z "$X" ] && echo "PASS no freeze/black" || echo "FAIL $X"
L=$(ffmpeg -hide_banner -nostats -i "$F" -vn -af ebur128=peak=true:framelog=quiet -f null - 2>&1); I=$(echo "$L"|grep " I:"|awk '{print $2}'); K=$(echo "$L"|grep "Peak:"|awk '{print $2}'); python3 -c "print('PASS' if -15.2<=$I<=-12.8 and $K<=-0.9 else 'FAIL','loudness',$I,'LUFS peak',$K)"
S=$(stat -c %s "$F"); [ $S -lt 95000000 ] && echo "PASS file $((S/1000000)) MB" || echo "FAIL file $((S/1000000)) MB"
python3 hear.py "$F"
ffmpeg -v error -y -i "$F" -vf "fps=1.2,scale=216:-1,tile=12x7" -frames:v 1 qc/sheet.jpg; echo "LOOK at qc/sheet.jpg yourself"
