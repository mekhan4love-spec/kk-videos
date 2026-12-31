#!/bin/bash
# finish.sh <film> <Name>   captions + sound -> <film>/<Name>.mp4, then the checks. every line must say PASS
cd "$(dirname "$0")"; export FILM=$1; O=$1/$2; ls $1/seg/[0-9]*.mp4 | sort | sed "s#^$1/seg/#file '#;s#\$#'#" > $1/seg/list.txt; export PYTHONPATH=.:$1
python3 final.py en $O || exit 1; python3 cover.py
python3 - "$O.mp4" "$1" <<'P'
import sys,subprocess as sp,re,cv2,numpy as np,os
from tl import DUR
f,d=sys.argv[1:]; ok=lambda b,s:print('PASS' if b else 'FAIL',s); n=int(round(DUR*30))
c=cv2.VideoCapture(f); L=[]; k=0; dark=0
while True:
    r,im=c.read()
    if not r: break
    dark+=im[::16,::16].mean()<25
    if k%15==0: L.append(cv2.resize(im,(180,320),interpolation=cv2.INTER_AREA))
    k+=1
ok(abs(k-n)<=1,f'frames {k} of {n}'); ok(dark==0,f'dark frames {dark}'); mb=os.path.getsize(f)/1e6; ok(mb<95,f'size {mb:.0f} MB (GitHub takes under 100)')
o=sp.run(f'ffmpeg -hide_banner -i {f} -af ebur128=peak=true -f null -',shell=True,capture_output=True,text=True).stderr; o=o[o.rindex('Summary'):]; I=float(re.search(r'I:\s+(-?[\d.]+)',o)[1]); p=float(re.search(r'Peak:\s+(-?[\d.]+)',o)[1]); ok(abs(I+14)<.6 and p<=-.4,f'loudness {I} LUFS, peak {p} dB')
L+=[L[0]*0]*((-len(L))%14)
for i in range(0,len(L),70): cv2.imwrite(f'{d}/sheet{i//70+1}.jpg',np.vstack([np.hstack(L[j:j+14]) for j in range(i,min(i+70,len(L)),14)]),[1,88])
print('look at',[f'{d}/sheet{i//70+1}.jpg' for i in range(0,len(L),70)])
P
ffmpeg -y -v error -i $O.mp4 -vn -ac 1 -ar 48000 $1/au/hear.wav
