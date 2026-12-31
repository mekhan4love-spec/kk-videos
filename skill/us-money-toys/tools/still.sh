#!/bin/bash
# still.sh <film> <out.jpg> t1 t2 ...   contact sheet with captions, 8 per row, about 0.3 s per picture
cd "$(dirname "$0")"; export FILM=$1; o=$2; shift 2; [ -f $FILM/au/note.npy ] || python3 note.py >/dev/null
PYTHONPATH=.:$FILM python3 $FILM/film.py "$o" "$@"
