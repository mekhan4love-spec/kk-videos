# cover.py : reads COVER=(time, [(text,size,'C' cream or 'G' gold)...]) from spec.py -> <film>/cover.jpg
import os,sys;D=os.environ['FILM'];sys.path.insert(0,D)
from film import *
t,rows=tl.spec.COVER; im=scene(t,(1080,1920),3); h=int(sum(r[1]*1.06 for r in rows))+70; y=400; q=ov.Lay(980,h+20); q.put(ov.rr(h,960,36),10,10,INKD,.96); comp(im,q,540,y+h/2-30)
for tx,z,c in rows: comp(im,line(tx,'m',z,GOLD_ if c=='G' else CREAM,.6),540,y+z*.5,1); y+=int(z*1.06)
cv2.imwrite(f'{D}/cover.jpg',im,[1,95])
