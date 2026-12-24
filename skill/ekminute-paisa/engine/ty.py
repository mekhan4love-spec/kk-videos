import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
import os
_F=os.path.dirname(os.path.abspath(__file__))+'/fonts/'
FN=dict(m=(_F+'m8.ttf',_F+'md8.ttf'),b=(_F+'m7.ttf',_F+'md8.ttf'),r=(_F+'rz.ttf',_F+'rzx.ttf'))
@lru_cache(None)
def font(p,s): return ImageFont.truetype(p,s)
def mask(s,fam='m',size=60,track=0):
    """grey mask of one line, with the rupee sign taken from the font that has it"""
    A,B=font(FN[fam][0],size),font(FN[fam][1],size); w=sum((B if ch=='₹' else A).getlength(ch)+track for ch in s); im=Image.new('L',(int(w)+24,int(size*1.7)+8)); d=ImageDraw.Draw(im); x=12.
    k=0
    while k<len(s):
        if s[k]=='₹': d.text((x,size*1.25),'₹',font=B,fill=255,anchor='ls'); x+=B.getlength('₹')+track; k+=1; continue
        j=k+1 if track else (s.find('₹',k) if '₹' in s[k:] else len(s)); d.text((x,size*1.25),s[k:j],font=A,fill=255,anchor='ls'); x+=A.getlength(s[k:j])+track; k=j
    return np.asarray(im).astype(np.float32)/255
