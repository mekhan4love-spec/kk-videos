import numpy as np, ctypes as C, cv2, re
import os,engcore
from engcore import *
HERE=os.path.dirname(os.path.abspath(__file__))
cv2.setNumThreads(2)
lib=C.CDLL(HERE+'/e.so'); F3=C.c_float*3; f_=C.c_float; i_=C.c_int
class P(C.Structure):
    _fields_=[('cam',F3),('right',F3),('up',F3),('fwd',F3),('focal',f_),('W',i_),('H',i_),('ss',i_),('sun',F3),('sunI',f_),('sunC',F3),('skyC',F3),('skyI',f_),('bnc',F3),('smc',F3),('smr',f_),('owned',f_),('glow',f_),('Tpx',f_),('edge',f_),('time',f_),('gx0',f_),('gz0',f_),('gpu',f_),('gw',i_),('gh',i_),('partial',f_),('fade',f_),('warm',f_),('ground',f_)]
fp=lambda a:a.ctypes.data_as(C.POINTER(C.c_float)); ip=lambda a:a.ctypes.data_as(C.POINTER(C.c_int)); u8=lambda a:a.ctypes.data_as(C.POINTER(C.c_uint8))
PX,REAL,INK=-1.,-2.,-3.
ID=np.eye(4)
class Mesh:
    def __init__(s): s.v=[];s.n=[];s.uv=[];s.c=[];s.m=[];s.t=[];s.o=[];s.k=0;s.own=PX
    def add(s,v,n,uv,col,mat,tri):
        s.v.append(np.asarray(v,np.float32));s.n.append(np.asarray(n,np.float32));s.uv.append(np.asarray(uv,np.float32));s.c.append(np.broadcast_to(np.asarray(col,np.float32),v.shape));s.m.append(np.full(len(v),mat,np.int32));s.o.append(np.full(len(v),s.own,np.float32));s.t.append(np.asarray(tri,np.int32)+s.k);s.k+=len(v)
    def grid(s,V,N,UV,col,mat):
        a,b=V.shape[:2]; i=np.arange((a-1)*b).reshape(a-1,b)[:,:-1].ravel(); tri=np.concatenate([np.stack([i,i+1,i+b],1),np.stack([i+1,i+b+1,i+b],1)])
        s.add(V.reshape(-1,3),N.reshape(-1,3),UV.reshape(-1,2),col if np.ndim(col)==1 else np.asarray(col).reshape(-1,3),mat,tri)
    def ell(s,M,c,r,col,mat=0,yw=0,nu=30,nv=20,lat=(-90,90),tilt=None):
        th=np.linspace(0,2*np.pi,nu); ph=np.radians(np.linspace(lat[0],lat[1],nv)); P_,T_=np.meshgrid(ph,th,indexing='ij'); d=np.stack([np.cos(P_)*np.sin(T_),np.sin(P_),np.cos(P_)*np.cos(T_)],-1); r=np.broadcast_to(np.asarray(r,float),3); v=d*r; n=nrm(d/r); q=v@np.array([.30,1.,.42])
        if tilt is not None: v=v@tilt.T;n=n@tilt.T
        k=np.linalg.norm(M[:3,0]); uv=np.stack([v@np.array([1.,-.2,.5])*k,q*k],-1); v=v+c; s.grid(v@M[:3,:3].T+M[:3,3],nrm(n@M[:3,:3].T),uv,np.asarray(col,float),mat)
    def tube(s,M,pts,rad,col,mat=0,yw=0,nu=18,cap=True,flat=1.0):
        pts=np.asarray(pts,float); rad=np.broadcast_to(np.asarray(rad,float),len(pts)).copy()
        if cap:
            a=nrm(pts[0]-pts[1]);b=nrm(pts[-1]-pts[-2]); k=np.array([1,.92,.7,.38,.02]); o=np.sqrt(1-k**2); P0=[pts[0]+a*rad[0]*o[i] for i in (4,3,2,1)];P1=[pts[-1]+b*rad[-1]*o[i] for i in (1,2,3,4)]; pts=np.vstack([P0,pts,P1]);rad=np.concatenate([rad[0]*k[[4,3,2,1]],rad,rad[-1]*k[1:]])
        t=nrm(np.gradient(pts,axis=0)); ref=np.array([0,0,1.]) if abs(t[len(t)//2][2])<.8 else np.array([1.,0,0]); a=nrm(np.cross(t,ref));b=np.cross(t,a); th=np.linspace(0,2*np.pi,nu); d=a[:,None]*np.cos(th)[None,:,None]+b[:,None]*np.sin(th)[None,:,None]*flat
        v=pts[:,None]+d*rad[:,None,None]; L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]); dr=np.gradient(rad)/np.maximum(np.gradient(L),1e-6); n=nrm(d-t[:,None]*np.clip(dr,-3,3)[:,None,None]); k=np.linalg.norm(M[:3,0]); lin=(d*rad[:,None,None])@np.array([.3,.5,.4])
        uv=np.stack([(v@np.array([1.,.3,.8])),L[:,None]+lin],-1)*k; s.grid(v@M[:3,:3].T+M[:3,3],n@M[:3,:3].T,uv,np.asarray(col,float),mat)
    def lathe(s,M,ys,rs,col,mat=1,flat=1.,nu=36,off=None):
        th=np.linspace(0,2*np.pi,nu); ys=np.asarray(ys,float);rs=np.asarray(rs,float); dz=np.zeros(len(ys)) if off is None else off(ys); v=np.stack(np.broadcast_arrays(rs[:,None]*np.sin(th),ys[:,None],rs[:,None]*np.cos(th)*flat+dz[:,None]),-1); dr=np.gradient(rs)/(np.gradient(ys)+1e-9); n=nrm(np.stack(np.broadcast_arrays(np.sin(th),-dr[:,None],np.cos(th)/flat),-1)); k=np.linalg.norm(M[:3,0]); uv=np.stack([v@np.array([1.,0,.5]),v@np.array([.12,1.,.30])],-1)*k; s.grid(v@M[:3,:3].T+M[:3,3],nrm(n@M[:3,:3].T),uv,np.asarray(col,float),mat)
    def quad(s,M,p,n,uv,col,mat): p=np.asarray(p,float); s.add(p@M[:3,:3].T+M[:3,3],np.tile(np.asarray(n,float)@M[:3,:3].T,(4,1)),np.asarray(uv,float),np.asarray(col,float),mat,np.array([[0,1,2],[0,2,3]]))
    def box(s,M,c,h,col,mat=0,cols=None,mats=None,H=(.35,1.,.6)):
        """cols: colour per face (-x,+x,-y,+y,-z,+z)"""
        c=np.asarray(c,float); k=0
        for ax in range(3):
            for sg in (-1,1):
                a,b=[(1,2),(2,0),(0,1)][ax]; p=np.zeros((4,3)); 
                for q,(x,y) in enumerate([(-1,-1),(1,-1),(1,1),(-1,1)]): p[q,a]=x*h[a];p[q,b]=y*h[b];p[q,ax]=sg*h[ax]
                n=np.zeros(3);n[ax]=sg; p=p+c; w=p@M[:3,:3].T+M[:3,3]; mt=mats[k] if mats else mat; uv=np.stack([w[:,0]+w[:,2],w[:,1]],1) if mt==21 else np.stack([w@np.array([1.,.4,-.6]),w@np.array(H)],1); s.quad(M,p,n,uv,cols[k] if cols else col,mt); k+=1
    def rbox(s,M,c,h,r,col,mat=0,n=5):
        h=np.asarray(h,float); r=min(r,h.min()*.999); e=1e-3; q=np.linspace(e,np.pi/2-e,n); th=np.concatenate([q+i*np.pi/2 for i in range(4)]+[[2*np.pi+e]]); ph=np.concatenate([[-np.pi/2+1e-4],q-np.pi/2,q,[np.pi/2-1e-4]]); P_,T_=np.meshgrid(ph,th,indexing='ij'); d=np.stack([np.cos(P_)*np.sin(T_),np.sin(P_),np.cos(P_)*np.cos(T_)],-1); v=d*r+np.sign(d)*(h-r)+c
        # close top and bottom with flat caps
        w=v@M[:3,:3].T+M[:3,3]; N=nrm(d@M[:3,:3].T); uv=np.stack([w@np.array([1.,.4,-.6]),w@np.array([.35,1.,.6])],-1); s.grid(w,N,uv,np.asarray(col,float),mat)
        for sg in (-1,1): p=np.array([(-1,sg,-1),(1,sg,-1),(1,sg,1),(-1,sg,1)],float)*(h-[r,0,r])+c; w=p@M[:3,:3].T+M[:3,3]; s.add(w,np.tile(np.array([0,sg,0.])@M[:3,:3].T,(4,1)),np.stack([w@np.array([1.,.4,-.6]),w@np.array([.35,1.,.6])],1),np.asarray(col,float),mat,np.array([[0,1,2],[0,2,3]]))
    def cyl(s,M,c,r,h,col,mat=0,nu=28,r2=None):
        r2=r if r2 is None else r2; e=min(.02,h*.2); T=M@TM(p=c); s.lathe(T,[0,0,e,h-e,h,h],[1e-4,r-e,r,r2,r2-e,1e-4],col,mat,1.,nu)
    def merge(s,o):
        for k in 'v n uv c m o'.split(): getattr(s,k).extend(getattr(o,k))
        s.t.extend([t+s.k for t in o.t]); s.k+=o.k
    def out(s):
        f=lambda a:np.ascontiguousarray(np.concatenate(a),np.float32); g=lambda a:np.ascontiguousarray(np.concatenate(a),np.int32); return [f(s.v),f(s.n),f(s.uv),f(s.c),f(s.o),g(s.m),g(s.t)]
    def baked(s): b=Mesh(); v,n,uv,c,o,m,t=s.out(); b.v,b.n,b.uv,b.c,b.o,b.m,b.t,b.k=[v],[n],[uv],[c],[o],[m],[t],len(v); return b
import os
NOTE=np.load(os.environ['FILM']+'/au/note.npy')
# -------- which tile is paid for when. 50 bath, +72 kitchen = 122, +110 bedroom = 232, +168 living = 400
def _order():
    O=np.zeros((25,16),np.float32); r=np.random.default_rng(3); J,I=np.mgrid[0:25,0:16]; room=np.where(J>=15,np.where(I>=11,0,1),np.where((J>=6)&(I>=8),2,3)); k=0
    first=[(19,15),(19,14),(20,15),(20,14),(18,15),(18,14),(19,13),(20,13),(21,15),(21,14)]  # the toilet corner first
    for a in first: O[a]=k;k+=1
    for R,(x,z) in ((0,(14.8,19.8)),(2,(13.5,14.6)),(1,(10.6,22)),(3,(8,3))):
        ii=np.array([a for a in np.argwhere(room==R) if tuple(a) not in first]); d=np.hypot(ii[:,1]+.5-x,ii[:,0]+.5-z)
        if R==3: d=np.array([min(np.hypot(i+.5-15.5,j+.5-.5),99) for j,i in ii])*1.  # ends at the front door
        q=np.argsort(d+r.random(len(ii))*(.55 if R else .15)); 
        for a in q: O[tuple(ii[a])]=k; k+=1
    return O,room
ORD,ROOM=_order(); TILE_AT=np.argsort(ORD.ravel()) # order -> flat index
def shot(cam,tgt,fov,mesh,owned=50.,glow=0.,W=1080,H=1920,ss=2,sun=(.42,-.80,-.43),sunI=2.7,sunC=(1.,.86,.66),skyC=(.60,.72,1.),skyI=.62,bnc=(.36,.27,.19),smc=(8,0,12),smr=20.,Tpx=8.0,edge=2.4,partial=0,roll=0.,ground=.85):
    p=P(); c,r,u,f=look(cam,tgt,roll); S=lambda k,v:setattr(p,k,F3(*[float(x) for x in v])); S('cam',c);S('right',r);S('up',u);S('fwd',f);p.W,p.H,p.ss=W*ss,H*ss,ss;p.focal=H*ss*.5/np.tan(np.radians(fov)/2); S('sun',nrm(np.array(sun,float)));p.sunI=sunI;S('sunC',sunC);S('skyC',skyC);p.skyI=skyI;S('bnc',bnc);S('smc',smc);p.smr=smr;p.owned=owned;p.glow=glow;p.Tpx=Tpx*H/1920*(1 if H>=1900 else 1.25);p.edge=edge*max(H/1920,.45);p.gx0,p.gz0,p.gpu,p.gw,p.gh=-16,-20,96,4608,6144;p.partial=partial;p.ground=ground
    v,n,uv,cc,o,m,t=mesh.out(); out=np.empty((H,W,4),np.float32);dep=np.empty((H,W),np.float32); lib.render(C.byref(p),fp(ORD),u8(NOTE),len(v),fp(v),fp(n),fp(uv),fp(cc),fp(o),ip(m),len(t),ip(t),fp(out),fp(dep)); return out,dep
VG=None
def post(img,dep,focus=None,ap=0.,bloom=.35,vig=.30,fade=1.,seed=0,grain=.008):
    global VG
    h,w=img.shape[:2];k=h/1920; al=img[...,3:]; img=img[...,:3]
    if ap>0:
        coc=np.clip(np.abs(1/focus-1/np.maximum(dep,.05))*ap*k*focus,0,16*k).astype(np.float32); coc=cv2.resize(cv2.GaussianBlur(cv2.resize(coc,(w//4,h//4),interpolation=cv2.INTER_AREA),(0,0),2),(w,h)); s2=cv2.resize(img,(w//2,h//2),interpolation=cv2.INTER_AREA); lv=[(3*k,cv2.GaussianBlur(img,(0,0),max(1.5*k,.4)))]+[(r*k,cv2.resize(cv2.GaussianBlur(s2,(0,0),r*k/4),(w,h))) for r in (7,15)]; lo=0; res=img
        for r,b in lv: a=np.clip((coc-lo)/(r-lo+1e-6),0,1)[...,None]; res=res*(1-a)+b*a; lo=r
        img=res
    q=cv2.resize(img*al,(w//4,h//4),interpolation=cv2.INTER_AREA); br=np.maximum(q-.62,0); b=cv2.GaussianBlur(br,(0,0),5*k)*.6+cv2.resize(cv2.GaussianBlur(cv2.resize(br,(w//16,h//16),interpolation=cv2.INTER_AREA),(0,0),max(6*k,.5)),(w//4,h//4))*.7; img=img+cv2.resize(b,(w,h))*bloom*(.3+.7*al)
    if VG is None or VG.shape[:2]!=(h,w): yy,xx=np.mgrid[0:h,0:w].astype(np.float32); VG=(((xx/w-.5)*1.1)**2+((yy/h-.5)*1.0)**2)[...,None]
    img=img*fade*(1-vig*np.clip(VG*1.8,0,1)); x=cv2.pow(np.clip(img,0,1).astype(np.float32),1/2.2); r=np.random.default_rng(seed); n=cv2.resize(r.standard_normal((h//2,w//2),dtype=np.float32),(w,h)); x=x+n[...,None]*grain*al
    return np.ascontiguousarray((np.clip(x,0,1)*255+.5).astype(np.uint8)[...,::-1])
