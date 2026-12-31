#!/bin/bash
# sound.sh <film>   voice timeline + score + mix. prints M(usic) Fx Vo(ice) level per scene, then loudness (want -14, peak near -2 before encoding)
cd "$(dirname "$0")"; export FILM=$1; mkdir -p $FILM/au; python3 vo.py && PYTHONPATH=.:$FILM python3 $FILM/score.py && PYTHONPATH=.:$FILM python3 mix.py
