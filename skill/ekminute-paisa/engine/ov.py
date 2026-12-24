import numpy as np,cv2
from ty import mask
from functools import lru_cache
CREAM=(252,243,222);GOLD_=(255,200,64);INKD=(20,26,56);TEALD=(8,74,84);BLUE=(22,72,140);REDD=(176,28,30)
def rr(h,w,r):
    S=4; m=np.zeros((h*S,w*S),np.uint8); r=int(r*S); cv2.rectangle(m,(r,0),(w*S-r-1,h*S-1),255,-1); cv2.rectangle(m,(0,r),(w*S-1,h*S-r-1),255,-1)
    for x in(r,w*S-r-1):
        for y in(r,h*S-r-1): cv2.circle(m,(x,y),r,255,-1)
    return cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255
class Lay:
    """premultiplied rgb + alpha, float"""
    def __init__(s,w,h): s.c=np.zeros((h,w,3),np.float32);s.a=np.zeros((h,w),np.float32)
    def put(s,m,x,y,col,al=1.):
        x,y=int(x),int(y); h,w=m.shape; X0,Y0=max(x,0),max(y,0);X1,Y1=min(x+w,s.a.shape[1]),min(y+h,s.a.shape[0])
        if X1<=X0 or Y1<=Y0: return
        k=m[Y0-y:Y1-y,X0-x:X1-x]*al; s.c[Y0:Y1,X0:X1]=s.c[Y0:Y1,X0:X1]*(1-k[...,None])+np.array(col,np.float32)*k[...,None]; s.a[Y0:Y1,X0:X1]=s.a[Y0:Y1,X0:X1]*(1-k)+k
def comp(im,L,cx,cy,al=1.,s=1.,rot=0.):
    """im bgr u8, layer centred at cx,cy (in 1080x1920 units)"""
    if al<=.004: return
    k=im.shape[1]/1080; c,a=L.c,L.a; h,w=a.shape
    if rot or abs(s*k-1)>1e-3:
        M=cv2.getRotationMatrix2D((w/2,h/2),np.degrees(rot),s*k); W=int((w*abs(np.cos(rot))+h*abs(np.sin(rot)))*s*k)+4;H=int((h*abs(np.cos(rot))+w*abs(np.sin(rot)))*s*k)+4; M[0,2]+=W/2-w/2;M[1,2]+=H/2-h/2; c=cv2.warpAffine(c,M,(W,H),flags=cv2.INTER_AREA if s*k<.7 else cv2.INTER_LINEAR);a=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR);h,w=H,W
    x=int(round(cx*k-w/2));y=int(round(cy*k-h/2)); X0,Y0=max(x,0),max(y,0);X1,Y1=min(x+w,im.shape[1]),min(y+h,im.shape[0])
    if X1<=X0 or Y1<=Y0: return
    a_=a[Y0-y:Y1-y,X0-x:X1-x,None]*al; r=im[Y0:Y1,X0:X1].astype(np.float32); im[Y0:Y1,X0:X1]=np.clip(r*(1-a_)+c[Y0-y:Y1-y,X0-x:X1-x][...,::-1]*al+.5,0,255).astype(np.uint8)
def runs(s): # *gold* markup
    o=[];g=False
    for p in s.split('*'):
        if p:o.append((p,g))
        g=not g
    return o
def width(m): c=np.where(m.max(0)>.02)[0]; return c[0],c[-1]+1
@lru_cache(None)
def cap(text,who='n',size=66):
    lines=text.split('|'); rows=[]
    for l in lines:
        parts=[(mask(t.strip(' ') if 0 else t,'m',size),g) for t,g in runs(l)]; rows.append((parts,sum(p.shape[1]-24 for p,_ in parts)))
    lh=int(size*1.12); W=max(w for _,w in rows)+84; H=lh*len(rows)+44; L=Lay(W+40,H+40); 
    sh=cv2.GaussianBlur(np.pad(rr(H,W,26),20),(0,0),9); L.put(sh,0,5,(10,8,20),.45)
    if who=='b': L.put(rr(H,W,26),20,20,TEALD); L.put(rr(H-10,W-10,22),25,25,(247,238,214)); fg,hi=(10,60,70),(150,24,60)
    elif who=='h': L.put(rr(H,W,26),20,20,BLUE); fg,hi=CREAM,GOLD_
    else: L.put(rr(H,W,26),20,20,INKD,.95); fg,hi=CREAM,GOLD_
    for i,(parts,w) in enumerate(rows):
        x=20+(W-w)/2-12
        for p,g in parts: L.put(p,round(x),20+22+i*lh-int(size*.40)+int(size*.06),hi if g else fg); x+=p.shape[1]-24
    return L
@lru_cache(4000)
def line(s,fam,size,col,shadow=0.,track=0):
    p=mask(s,fam,size,track); L=Lay(p.shape[1]+40,p.shape[0]+40)
    if shadow: L.put(np.clip(cv2.GaussianBlur(np.pad(p,20),(0,0),size*.10)*2.2,0,1),0,4,(12,10,28),shadow)
    L.put(p,20,20,col); return L
@lru_cache(8)
def panel(w,h):
    L=Lay(w+40,h+40); L.put(cv2.GaussianBlur(np.pad(rr(h,w,28),20),(0,0),9),0,5,(10,8,20),.42); L.put(rr(h,w,28),20,20,INKD,.95); g=rr(h-14,w-14,22)-rr(h-18,w-18,20)[0:0].sum(); b=rr(h-14,w-14,22); q=np.zeros_like(b); q[2:-2,2:-2]=rr(h-18,w-18,20); L.put(np.clip(b-q,0,1),27,27,GOLD_,.8); return L
def inr(n): 
    s=str(int(round(n)));
    if len(s)<=3: return '₹'+s
    a,b=s[:-3],s[-3:]; p=[]
    while a: p.insert(0,a[-2:]);a=a[:-2]
    return '₹'+','.join(p)+','+b
