# everything the films share: timing helpers, people, props, captions
from chars import *
import tl
from tl import T,DUR,END
import ov
from ov import comp,cap,line,panel,inr,usd,CREAM,GOLD_,INKD,REDD,TEALD
_sm,_smo=sm,smoother
def sm(a,b,x): return _sm(a,max(b,a+.02),x)
def smoother(a,b,x): return _smo(a,max(b,a+.02),x)
FPS=30; sf_=sm
ENV={k:v for k,v in np.load(tl.D+'/au/env.npz').items()}
def mo(v,t): e=ENV[tl.WHO[v]] if v in tl.WHO else ENV[v]; i=t*120; j=int(i); return float(np.clip(e[min(max(j,0),len(e)-1)]*1.25-.10,0,1))
def pop(t,a,d=.28):
    u=np.clip((t-a)/d,0,1); return float(1+2.2*(u-1)**3+1.2*(u-1)**2) if u>0 else 0.
def shake(t,a=.03,s=0): return np.array([np.sin(t*1.1+s)+.5*np.sin(t*2.3+s*2),np.sin(t*.9+1+s)+.5*np.sin(t*1.9+s),.5*np.sin(t*.7+s)])*a
def blink(t,s=0.): u=(t*.37+s)%1.; return float(np.clip(abs(u-.5)/.022,0,1)) if abs(u-.5)<.05 else 1.
# ================= people
def sit(m,who,x,z,hy,yaw,q,s=S0,own=REAL): q=dict(hipR=1.5,hipL=1.5,kneeR=1.5,kneeL=1.5,shR=.5,shL=.5,elR=.6,elL=.6)|q; L=STY[who]['leg']; return person(m,put_(x,z,yaw,hy-(L+.055)*s,s),q,who,own)
def idle(t,s,**q): return dict(breath=t*2+s,hz=.04*np.sin(t*1.3+s),hy=.10*np.sin(t*.8+s*2),lid=blink(t,s*.31),bob=.006*np.sin(t*2.6+s))|q
def bucket(m,x,z): m.lathe(TM(p=(x,0,z)),[0,.03,.95,1.0,.97,.05],[.02,.46,.62,.66,.58,.40],(.75,.05,.05),1,1.,26); m.tube(ID,[(x-.62,.95,z),(x-.5,1.25,z+.35),(x+.5,1.25,z+.35),(x+.62,.95,z)],.03,STEEL,6,0,8)
def stove(m,x,y,z,t): m.cyl(ID,(x,y,z),.46,.16,DK,1,22); m.cyl(ID,(x,y+.16,z),.52,.26,STEEL,6,24,.58); m.ell(ID,(x,y+.42,z),(.47,.05,.47),(.80,.28,.04),1)
def lounge(m,t,x=1.75,z=20.,yaw=np.pi/2,y=1.52,**q):
    Q=dict(hipR=1.42,hipL=1.55,kneeR=.12,kneeL=.45+.05*np.sin(t*3),lean=-.42,shR=.35,elR=1.6,abdR=.35,shL=2.5,elL=2.2,abdL=.55,hx=.25,lid=.42,breath=t*2,smile=.5,ankR=.15*np.sin(t*4))|q; L=STY['babu']['leg']; return person(m,put_(x,z,yaw,y-(L+.055)*S0),Q,'babu')
def rcoin(m,p,spin=0.,tilt=0.,r=.40,own=REAL): o=m.own;m.own=own; m.cyl(TM(Ry(spin)@Rx(tilt),p),(0,-.045,0),r,.09,CG,6,26); m.own=o
def big(t,cam,tg,fov,m,own,res,ss,**k):
    pp=dict(vig=.26); pp.update(k.pop('pp',{})); o,d=shot(cam,tg,fov,m,own,W=res[0],H=res[1],ss=ss,**k); return post(o,d,seed=int(t*30),**pp)
FL={}
def base_mesh(own,flip=0.,span=5.,yo=None,d=1.9,fo=0.):
    m=Mesh(); m.merge(HOUSE)
    if flip or yo: m.merge(floor(own+fo,flip,span,yo,own))
    else:
        if 's' not in FL: FL['s']=floor(-1).baked()
        m.merge(FL['s'])
    door(m,d); return m
def cell(im,x,y,lab,val_,col=CREAM,al=1.,s=1.):
    comp(im,line(lab,'b',30,(190,200,225)),x,y-44,al); comp(im,line(val_,'m',60,col),x,y+10,al,s)
def captions(im,t,CAPS):
    for a,b,who,tx in CAPS:
        if (0 if a<.2 else a-.04)<=t<b+.04:
            L=cap(tx,who,62 if max(map(len,tx.replace('*','').split('|')))>27 else 68); al=(1. if a<.2 else float(sm(a-.04,a+.08,t)))*float((1-sm(b-.04,b+.04,t))); comp(im,L,500,1400,al,.86+.14*(1. if a<.2 else pop(t,a-.04,.22)))
    return im
def lab(im,s,x,y,size,col,al,sc=1.,rot=0.,sh=.0): comp(im,line(s,'m',size,col,sh),x,y,al,sc,rot)
def pill(im,s,x,y,al):
    k=('pill',s)
    if k not in FL: p=ov.mask(s,'m',34); w=p.shape[1]+22; L=ov.Lay(w+20,72); L.put(ov.rr(52,w,26),10,10,CREAM,.94); L.put(p,21,2,(30,40,80)); FL[k]=L
    comp(im,FL[k],x,y,al)
def stamp(im,rows,x,y,t,a,rot=-.10,col=REDD,w=820):
    if t<a: return
    u=float(np.clip((t-a)/.14,0,1)); s=2.2-1.2*u; key=('st',tuple(rows),w)
    if key not in FL:
        h=sum(int(z*1.12) for _,z in rows)+70; L=ov.Lay(w+20,h+20); L.put(ov.rr(h,w,30),10,10,(250,242,222),.94); o=ov.rr(h-16,w-16,24);o2=np.zeros_like(o);o2[9:-9,9:-9]=ov.rr(h-34,w-34,18);L.put(np.clip(o-o2,0,1),18,18,col); y0=34
        for tx,z in rows: p=ov.mask(tx,'m',z); L.put(p,10+(w-p.shape[1])/2,10+y0-int(z*.33),col); y0+=int(z*1.12)
        FL[key]=L
    comp(im,FL[key],x,y,u,s,rot)

# ================= more props
def bare(): return Mesh()
def ring(m,M,R=1.,r=.10,f=1.,phase=0.,beads=22):
    """a gold bangle; only the share f is still worth its gold, the rest is ink on paper"""
    o=m.own
    for own,a0,a1 in ((REAL,0,f),(INK,f,1)):
        if a1-a0<.004: continue
        m.own=own; a=phase+2*np.pi*np.linspace(a0,a1,max(3,int(64*(a1-a0))+2)); P=lambda q,z:[(q*np.sin(b),q*np.cos(b),z) for b in a]; c=CG if own==REAL else (.55,.50,.40); cl=a1-a0<.999
        m.tube(M,P(R,0),r,c,6,0,14,cl); m.tube(M,P(R,r*.95),r*.34,CD if own==REAL else (.3,.3,.3),6,0,8,cl); m.tube(M,P(R,-r*.95),r*.34,CD if own==REAL else (.3,.3,.3),6,0,8,cl)
        for i in range(beads):
            u=(i+.5)/beads
            if a0<=u<a1: b=phase+2*np.pi*u; m.ell(M,((R+r*.95)*np.sin(b),(R+r*.95)*np.cos(b),0),(r*.42,r*.42,r*.42),(.70,.03,.05) if own==REAL and i%2 else c,1 if i%2 and own==REAL else 6,0,10,8)
    m.own=o
def pair(m,p,yaw=0.,R=1.,f=1.,s=1.,spin=0.,r=.11): # the two bangles leaning on each other
    B=TM(Ry(yaw)*s,p); ring(m,B@TM(Ry(.5+spin)@Rx(-.16),(-.30*R,R+r,0)),R,r,f); ring(m,B@TM(Ry(-.55+spin)@Rx(.20),(.42*R,R+r,.12)),R,r,f)
def flat(m,p,R=1.,f=1.,s=1.): # stacked flat
    for i in (0,1): ring(m,TM(Rx(np.pi/2)@Rz(.5*i)*s,(p[0]+.12*i,p[1]+(.13+.25*i)*s,p[2])),R,.11,f)
def counter(m,x,z,w=.75,d=3.4,h=2.05,own=INK):
    o=m.own;m.own=own; m.rbox(ID,(x,h/2,z),(w*.88,h/2,d*.96),.06,(.55,.52,.48),1); m.rbox(ID,(x,h+.08,z),(w,.09,d),.06,(.22,.20,.20),1)
    for q in (-1,0,1): m.rbox(ID,(x-w*.9,h*.52,z+q*d*.62),(.03,h*.34,d*.24),.02,(.40,.38,.36),1); m.rbox(ID,(x+w*.9,h*.52,z+q*d*.62),(.03,h*.34,d*.24),.02,(.40,.38,.36),1)
    m.own=o
def phone(m,M,own=REAL,scr=(.75,.86,.98)): o=m.own;m.own=own; m.rbox(M,(0,0,0),(.30,.56,.045),.05,(.05,.05,.07),1); m.box(M,(0,0,.048),(.26,.49,.004),scr,3); m.own=o
def locker(m,x,y,z,w=1.,h=.8,op=0.,own=INK,num=0): # steel locker, hinged on the left
    o=m.own;m.own=own; c=(.62,.62,.60); d=.55
    m.box(ID,(x,y+h,z-d),(w+.05,.05,d),c,1);m.box(ID,(x,y-h,z-d),(w+.05,.05,d),c,1);m.box(ID,(x-w,y,z-d),(.05,h,d),c,1);m.box(ID,(x+w,y,z-d),(.05,h,d),c,1);m.box(ID,(x,y,z-2*d),(w,h,.03),(.25,.25,.25),0)
    M=TM(Ry(-op),(x-w*.96,y,z)); m.rbox(M,(w*.96,0,0),(w*.93,h*.92,.05),.04,(.72,.72,.70),1,3); m.box(M,(w*.96,0,.055),(w*.72,h*.66,.012),(.60,.60,.58),1); m.cyl(M@TM(Rx(np.pi/2),(w*1.5,0,.05)),(0,0,0),.13,.10,(.3,.3,.3),1,14); m.own=o
def chip(im,s,al,t,shake_=0.): # the promise that stays on screen until it is kept
    if al<=0:return
    k=('chip',s)
    if k not in FL: p=ov.mask(s,'m',34); w=p.shape[1]+22; L=ov.Lay(w+20,76); L.put(ov.rr(56,w,28),10,10,(255,200,64),.97); L.put(ov.rr(48,w-8,24),14,14,(120,20,30)); L.put(p,21,4,(255,240,205)); FL[k]=L
    comp(im,FL[k],500+shake_*np.sin(t*50),222,al,1+.03*np.sin(t*5))
def bubble(im,rows,x,y,t,a,w=700,col=(20,120,70),end=9e9): # a bank text message
    if t<a or t>end: return
    p=pop(t,a,.3); k=('bub',tuple(rows),w)
    if k not in FL:
        h=sum(int(z*1.16) for _,z,_c in rows)+56; L=ov.Lay(w+40,h+40); L.put(cv2.GaussianBlur(np.pad(ov.rr(h,w,34),20),(0,0),10),0,6,(10,8,20),.5); L.put(ov.rr(h,w,34),20,20,(250,250,246)); L.put(ov.rr(h,14,7),20+14,20,col); y0=24
        for tx,z,c in rows: q=ov.mask(tx,'m',z); L.put(q,20+44,20+y0-int(z*.30),c); y0+=int(z*1.16)
        FL[k]=L
    comp(im,FL[k],x,y,min(1,p*1.6)*float(1-sm(end-.15,end,t)),.6+.4*p+.012*np.sin((t-a)*60)*np.exp(-(t-a)*4))
def runner(S): # which shot are we in
    L=list(S.items())
    def name(t):
        k=L[0][0]
        for a,b in L:
            if t>=b:k=a
        return k
    return name,L
def mkcaps(L): return [(T(v,a),T(v,b),tl.WHO[v],tx) for v,a,b,tx in L]
def endcard(im,t,a,l1,l2):
    e=float(sm(a,a+.25,t))
    if e>0: comp(im,panel(860,330),500,430,e,.85+.15*pop(t,a)); comp(im,line('1 Minute Finance','r',96,GOLD_),500,395,e); lab(im,'@1minfinance007',500,510,52,CREAM,e); comp(im,cap(l1+'|'+l2,'b',33),500,1400,e)
# ================= pictures and lettering that live in the scene
def proj(P,cam,tg,fov,W,H,roll=0.):
    c,r,u,f=look(cam,tg,roll); d=np.asarray(P,float)-c; z=d@f; k=H*.5/np.tan(np.radians(fov)/2); return np.stack([W/2+d@r/z*k,H/2-d@u/z*k],-1),z
def decal(im,dep,L,M,w,h,cam,tg,fov,al=1.,roll=0.,eps=.06,shade=1.):
    """L (a Lay) stuck on the plane of M (x right, y up), half size w,h; things in front of it hide it"""
    if al<=.004: return
    H,W=im.shape[:2]; q=np.array([(-w,h,0),(w,h,0),(w,-h,0),(-w,-h,0)],float)@M[:3,:3].T+M[:3,3]; s,z=proj(q,cam,tg,fov,W,H,roll)
    if z.min()<.1: return
    a,b=s[1]-s[0],s[3]-s[0]
    if a[0]*b[1]-a[1]*b[0]<=0: return
    x0,y0=np.floor(s.min(0)).astype(int)-1; x1,y1=np.ceil(s.max(0)).astype(int)+2; x0,y0=max(x0,0),max(y0,0);x1,y1=min(x1,W),min(y1,H)
    if x1<=x0 or y1<=y0: return
    lh,lw=L.a.shape; src_=np.array([(0,0),(lw,0),(lw,lh),(0,lh)],np.float32); c,A=L.c,L.a; k=np.linalg.norm(a)/lw
    if k<.6: g=.42/k; c=cv2.GaussianBlur(c,(0,0),g);A=cv2.GaussianBlur(A,(0,0),g)
    G=cv2.getPerspectiveTransform(src_,(s-[x0,y0]).astype(np.float32)); c=cv2.warpPerspective(c,G,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR);A=cv2.warpPerspective(A,G,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)
    X=np.c_[s[:3],np.ones(3)]; e=np.linalg.solve(X,1/z[:3]); yy,xx=np.mgrid[y0:y1,x0:x1]; D=1/np.maximum(e[0]*xx+e[1]*yy+e[2],1e-4); vis=cv2.GaussianBlur((dep[y0:y1,x0:x1]>D-eps*(1+D*.012)).astype(np.float32),(0,0),.7); v=(vis*al)[...,None]; r=im[y0:y1,x0:x1].astype(np.float32); im[y0:y1,x0:x1]=np.clip(r*(1-A[...,None]*v)+c[...,::-1]*shade*v+.5,0,255).astype(np.uint8)
def sign(key,rows,w=900,h=600,bg=None,al=1.,rad=30,edge=None): # rows: text,size,colour,(centre y)
    k=('sign',key)
    if k not in FL:
        L=ov.Lay(w,h)
        if bg is not None: L.put(ov.rr(h,w,rad),0,0,bg,al)
        if edge is not None: o=ov.rr(h-24,w-24,rad);i_=np.zeros_like(o);i_[8:-8,8:-8]=ov.rr(h-40,w-40,max(rad-8,4));L.put(np.clip(o-i_,0,1),12,12,edge)
        for tx,z,c,y in rows: q=ov.mask(tx,'m',z); L.put(q,(w-q.shape[1])/2,y-q.shape[0]/2,c)
        FL[k]=L
    return FL[k]
def bigd(t,cam,tg,fov,m,own,res,ss,D=(),**k):
    pp=dict(vig=.26); pp.update(k.pop('pp',{})); o,d=shot(cam,tg,fov,m,own,W=res[0],H=res[1],ss=ss,**k); im=post(o,d,seed=int(t*30),**pp)
    for L,M,w,h,*r in D: decal(im,d,L,M,w,h,cam,tg,fov,*r,roll=k.get('roll',0.))
    return im
# ================= the set pieces of the new films
BRICK=(.62,.18,.07)
def plant2(m,x,z,s):
    if 'pl2' not in FL: q=Mesh(); plant(q,3.,3.,1.); FL['pl2']=q.baked()
    Q=FL['pl2']; M=Mesh(); v=(Q.v[0]-np.array([3,0,3],np.float32))*s+np.array([x,G0_,z],np.float32); M.v=[v.astype(np.float32)]; M.n,M.uv,M.c,M.m,M.t,M.k=list(Q.n),list(Q.uv),list(Q.c),list(Q.m),list(Q.t),Q.k; M.o=[np.full_like(Q.o[0],m.own)]; m.merge(M)
G0_=-.15
def cottage(m,M,own=REAL,dr=0.,s=1.):
    """a small house you could own. front looks to +z, 6 wide, about 6.4 high"""
    o=m.own;m.own=own; M=M@np.diag([s,s,s,1.]); W_=(.93,.74,.42)
    m.rbox(M,(0,.12,0),(3.5,.14,3.0),.06,(.55,.50,.44),0); m.rbox(M,(0,1.9,-.2),(2.75,1.75,2.2),.10,W_,0)
    for sg in (-1,1): # roof
        R=M@TM(Rz(-sg*.66),(sg*1.62,4.72,-.2)); m.rbox(R,(0,0,0),(2.35,.13,2.75),.08,BRICK,1)
        for i in range(-4,5): m.tube(R,[(-2.3,.14,i*.62),(2.3,.14,i*.62)],.075,(.50,.12,.05),1,0,8)
    m.tube(M,[(0,6.10,-3.0),(0,6.10,2.6)],.16,(.45,.10,.04),1,0,12)
    for i in range(12): y=3.65+i*.2; w=2.62*(1-i/12.5); m.box(M,(0,y,1.86),(w,.105,.12),W_,0) # gable
    m.cyl(M@TM(Rx(np.pi/2),(0,4.55,1.95)),(0,0,0),.42,.10,(.98,.95,.85),1,24); m.cyl(M@TM(Rx(np.pi/2),(0,4.55,2.0)),(0,0,0),.32,.10,(.20,.45,.60),2,24)
    m.box(M,(0,1.62,2.0),(.82,1.42,.10),(.30,.12,.05),1); m.own=own; D=M@TM(Ry(-dr),(-.70,.2,2.10)); m.box(D,(.70,1.36,0),(.68,1.32,.06),(.05,.30,.36),1)
    for y in (.75,1.95): m.box(D,(.70,y,.05),(.48,.44,.04),(.08,.42,.48),1)
    m.ell(D,(1.22,1.3,.12),(.08,.08,.08),GOLD,6,0,12,10)
    for sg in (-1,1):
        m.box(M,(sg*1.78,2.05,2.02),(.62,.72,.06),(.96,.95,.90),1); m.box(M,(sg*1.78,2.05,2.07),(.50,.60,.05),(.30,.58,.72),2); m.box(M,(sg*1.78,2.05,2.12),(.035,.60,.03),(.96,.95,.9),1); m.box(M,(sg*1.78,2.05,2.12),(.50,.035,.03),(.96,.95,.9),1); m.rbox(M,(sg*1.78,1.18,2.22),(.70,.16,.20),.05,TERRA,1)
        for i in range(5): m.ell(M,(sg*1.78-.5+i*.25,1.42,2.24),(.13,.13,.13),((.85,.10,.15),(1.,.65,.05),(.10,.42,.08))[i%3],1,0,12,8)
    for i in range(9): x=-.9+i*.225; m.ell(M,(x,3.12-.10*(1-(x/.9)**2),2.16),(.10,.10,.08),((1.,.45,.02),(1.,.72,.05))[i%2],1,0,10,8) # toran
    m.rbox(M,(1.6,6.0,-1.2),(.34,.75,.34),.05,(.70,.45,.30),0); plant2(m,*(M@np.array([-3.0,0,2.5,1]))[[0,2]],1.1*s) if abs(M[1,3])<.4 else 0
    m.own=o
def babubank(m,x,z,own=INK): # pillars and a pediment, the bank
    o=m.own;m.own=own; c=(.70,.69,.66); m.box(ID,(x,.2,z),(5.2,.22,2.6),c,0); m.box(ID,(x,.55,z),(4.8,.16,2.3),c,0); m.box(ID,(x,3.4,z-.8),(4.4,2.8,1.2),(.5,.5,.48),0)
    for i in range(5): m.lathe(TM(p=(x-3.8+i*1.9,.7,z+1.3)),[0,.25,.3,4.6,4.7,5.0],[.48,.48,.36,.30,.44,.44],c,0,1.,20)
    m.box(ID,(x,6.05,z+.2),(4.8,.36,2.0),c,0)
    for i in range(9): m.box(ID,(x,6.5+i*.17,z+.2),(4.7*(1-i/9.3),.09,1.8),c,0)
    m.own=o
def chainl(m,P,n,r=.10,own=INK,k=1.): # links along the polyline
    o=m.own;m.own=own; P=np.asarray(P,float); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); S_=np.linspace(0,L[-1],n)
    for i,s in enumerate(S_):
        p=np.array([np.interp(s,L,P[:,j]) for j in range(3)]); d=nrm(np.array([np.interp(min(s+.05,L[-1]),L,P[:,j])-np.interp(max(s-.05,0),L,P[:,j]) for j in range(3)])); u=nrm(np.cross(d,[0,0,1.] if abs(d[2])<.9 else [1.,0,0])); v=np.cross(d,u); a_=u if i%2 else v; l=L[-1]/n*.78*k; w=r*1.9
        m.tube(ID,[p+d*l*np.sin(b)+a_*w*np.cos(b) for b in np.linspace(0,2*np.pi,15)],r*.55,(.45,.45,.45),6 if own==REAL else 1,0,8,False)
    m.own=o
def box3(m,M,own,col,h=(1.1,1.0,1.0),lid=0.): # a carton
    o=m.own;m.own=own; m.rbox(M,(0,h[1],0),h,.08,col,1); m.box(M,(0,h[1],h[2]+.01),(h[0]*.10,h[1],.012),tuple(np.array(col)*.6),1); m.own=o
def balance(m,p,tl_,H=8.2,A=4.0,own=INK): # returns where the two pans hang. tl_>0: right side down
    o=m.own;m.own=own; x,y,z=p; c=(.55,.55,.53); m.lathe(TM(p=p),[0,.05,.35,.5,1.0,1.1],[1.7,1.75,1.6,.5,.35,.28],c,1,1.,30); m.cyl(ID,(x,y,z),.20,H,c,1,16); m.ell(ID,(x,y+H+.15,z),(.38,.38,.38),c,1)
    B=TM(Rz(-tl_),(x,y+H-.15,z)); m.tube(B,[(-A,0,0),(-A*.5,.28,0),(0,.36,0),(A*.5,.28,0),(A,0,0)],[.10,.15,.19,.15,.10],c,1,0,14); R=[]
    for sg in (-1,1):
        e=B@np.array([sg*A,0,0,1]); q=e[:3]+np.array([0,-4.4,0]); R.append(q)
        for k in range(3): a=k*2.094+.5; m.tube(ID,[e[:3],q+np.array([1.72*np.sin(a),0,1.72*np.cos(a)])],.035,(.3,.3,.3),1,0,6)
        m.lathe(TM(p=q),[-.34,-.30,-.10,.05,.06,-.02,-.22],[.02,.9,1.6,1.82,1.76,1.5,.02],c,1,1.,34)
    m.own=o; return R
def P(m,who,x,z,yaw,t,sd=0.,y=-.15,s=S0,own=REAL,**q): return person(m,put_(x,z,yaw,y,s),idle(t,sd,**q),who,own)
def C_(m,x,z,yaw,t,y=-.15,s=2.6,v='n',**q): return coin(m,put_(x,z,yaw,y,s),dict(mopen=mo(v,t),smile=.9,lid=blink(t,.3),shR=.35,shL=.35,elR=.6,elL=.6,abdR=.25,abdL=.25,roll=.04*np.sin(t*2.8),hipyaw=.08*np.sin(t*1.5),bob=.012*np.sin(t*6))|q)
def stackc(m,x,y,z,n,r=.5,h=.12,own=REAL,jit=.03,part=0.):
    for i in range(int(n)): o=m.own;m.own=own; m.cyl(TM(Ry(i*.5),(x+jit*np.sin(i*2.1),y+i*h,z+jit*np.cos(i*1.7))),(0,0,0),r,h*.93,CG if own==REAL else (.6,.58,.5),6 if own==REAL else 1,30); m.own=o
def wear(m,J,ks=('R','L'),f=1.,k=1.): # bangles round the wrists
    for q in ks:
        for i in range(2): ring(m,J['el'+q]@TM(Rx(np.pi/2),(0,-(.175+.042*i)*k,0)),.088*k,.013*k,f,0,12)
def hop(t,a,h=1.,d=.34): return float(h*np.sin(np.pi*np.clip((t-a)/d,0,1)))
def drop(t,a,h=6.,d=.34): u=float(np.clip((t-a)/d,0,1)); return h*(1-u*u)
def hud2(im,t,a,b,l1,v1,l2,v2,c1=CREAM,c2=CREAM,s1=1.,s2=1.):
    al=float(sm(a,a+.18,t)*(1-sm(b-.18,b,t)))
    if al>0: comp(im,panel(860,164),500,350,al); cell(im,285,358,l1,v1,c1,al,s1); cell(im,720,358,l2,v2,c2,al,s2)
    return al
def hud1(im,t,a,b,l,v,c=GOLD_,s=1.):
    al=float(sm(a,a+.18,t)*(1-sm(b-.18,b,t)))
    if al>0: comp(im,panel(860,164),500,350,al); cell(im,500,358,l,v,c,al,s)
    return al
GRN=(120,230,170);PNK=(255,120,100)
def main(frame):
    import sys
    L=[]; r=(360,640)
    for t in [float(x) for x in sys.argv[2:]]: im=frame(t,r,2); cv2.putText(im,f'{t:g}',(6,18),0,.5,(0,0,200),1); L.append(im)
    n_=8; L+=[L[0]*0]*((-len(L))%n_); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(L[i:i+n_]) for i in range(0,len(L),n_)]),[1,90])
