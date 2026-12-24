#!/bin/bash
# keep.sh <film> <seconds>   renders the picture in 45-frame pieces and survives restarts. the renderers go on working between calls:
# call it again (at most 560 s a call) until it says all pieces are done. after changing film.py: delete the pieces it touches (.mp4 and .lock), run keep.sh again
cd "$(dirname "$0")"; export FILM=$1; S=$FILM/seg; mkdir -p $S; N=$(python3 -c "from tl import DUR;print(-(-int(round(DUR*30))//45))"); end=$((SECONDS+$2)); PF=$S/pids
alive(){ n=0; for p in $(cat $PF 2>/dev/null); do grep -qa render.py /proc/$p/cmdline 2>/dev/null && n=$((n+1)); done; echo $n; }
while [ $SECONDS -lt $end ]; do
 n=$(alive); m=$(ls $S/[0-9]*.mp4 2>/dev/null | wc -l); [ $m -ge $N ] && [ $n -eq 0 ] && break
 if [ $n -eq 0 ]; then rm -f $S/t*.mp4 $PF; for f in $S/*.lock; do b=${f%.lock}; [ -f $b.mp4 ] || rm -f $f; done; for i in 1 2; do nohup python3 render.py > $FILM/r$i.log 2>&1 & echo $! >> $PF; done; fi
 sleep 5
done
echo "$(date +%T) pieces $(ls $S/[0-9]*.mp4 2>/dev/null | wc -l)/$N, renderers running: $(alive)"; tail -n 2 $FILM/r1.log
