from base import *
WD=(.42,.20,.075);WDL=(.62,.36,.15);DK=(.05,.04,.045);WH=(.86,.86,.84);GOLD=(.95,.62,.16);STEEL=(.72,.74,.76);RED=(.62,.05,.05);TEAL=(.03,.32,.33);PINK=(.80,.34,.36);YEL=(.93,.66,.20);MINT=(.42,.68,.56);AQUA=(.55,.80,.82);LEAF=(.07,.30,.06);TERRA=(.66,.24,.09)
def wall(m,p0,p1,h,col0,col1,ops=(),th=.12,mt=(0,0)):
    """vertical wall from p0 to p1 in x,z. col0 faces the left-hand side (+n), openings (a,b,y0,y1) along its length"""
    p0,p1=np.array(p0,float),np.array(p1,float); L=np.linalg.norm(p1-p0); alongx=abs(p1[0]-p0[0])>abs(p1[1]-p0[1]); cuts=sorted({0,L,*[q for o in ops for q in o[:2]]}); cap=(.88,.84,.76)
    for a,b in zip(cuts[:-1],cuts[1:]):
        mid=(a+b)/2; ys=[(0,h)]
        for o in ops:
            if o[0]<=mid<=o[1]: ys=[(y0,y1) for y0,y1 in ((0,o[2]),(o[3],h)) if y1-y0>.01]
        for y0,y1 in ys:
            c=p0+(p1-p0)*(mid/L); hh=(b-a)/2; hy=(y1-y0)/2; cy=(y0+y1)/2
            if alongx: m.box(ID,(c[0],cy,c[1]),(hh,hy,th),cap,0,cols=[cap,cap,cap,cap,col0,col1],mats=[0,0,0,0,mt[0],mt[1]],H=(.10,1.,.4))
            else: m.box(ID,(c[0],cy,c[1]),(th,hy,hh),cap,0,cols=[col0,col1,cap,cap,cap,cap],mats=[mt[0],mt[1],0,0,0,0],H=(.4,1.,.10))
def legs(m,x,z,w,d,h,r,col=WD): 
    for sx in(-1,1):
        for sz in(-1,1): m.cyl(ID,(x+sx*w,0,z+sz*d),r,h,col,1,12)
def plant(m,x,z,s=1.,pot=TERRA):
    m.lathe(TM(p=(x,0,z)),np.array([0,.02,.5,.62,.62,.55])*s,np.array([.01,.26,.38,.42,.34,.02])*s,pot,1,1.,24); r=np.random.default_rng(int(x*7+z*3))
    for i in range(11): a=i*2.4;l=(1.0+.6*r.random())*s;o=.30+.35*r.random(); d=np.array([np.sin(a),0,np.cos(a)]); b=np.array([x,.55*s,z]); m.tube(ID,[b,b+d*l*o*.5+[0,l*.62,0],b+d*l*o*1.2+[0,l*.95,0],b+d*l*o*1.9+[0,l*.82,0]],np.array([.02,.10,.09,.01])*s,np.array(LEAF)*(1+.8*r.random()),1,0,8,True,.35)
def frame_(m,x,y,z,w,h,face,col):
    if face=='z': m.box(ID,(x,y,z),(w,h,.05),WD,1); m.box(ID,(x,y,z+.03),(w*.84,h*.80,.05),col,0)
    else: m.box(ID,(x,y,z),(.05,h,w),WD,1); m.box(ID,(x+.03*(1 if face=='x' else -1),y,z),(.05,h*.80,w*.84),col,0)
H0,H1=5.0,2.45
def house():
    m=Mesh()
    # outer walls (front is cut away)
    wall(m,(-.24,-.12),(16.24,-.12),H0,MINT,MINT,ops=((1.6,5.0,2.0,4.2),(10.2,13.2,2.0,4.2)))
    wall(m,(-.12,0),(-.12,15),H0,(.80,.66,.44),MINT,ops=((7.9,11.0,0,4.25),)); wall(m,(-.12,15),(-.12,25),H0,(.80,.66,.44),PINK,ops=((7.4,9.4,2.1,3.9),))
    wall(m,(16.12,0),(16.12,6),H0,MINT,(.80,.66,.44)); wall(m,(16.12,6),(16.12,15),H0,YEL,(.80,.66,.44),ops=((3.,5.8,2.5,4.2),)); wall(m,(16.12,15),(16.12,25),H0,AQUA,(.80,.66,.44),mt=(21,0),ops=((3.0,4.4,3.0,4.2),))
    m.box(ID,(8,-.0,25.14),(8.24,.12,.13),(.80,.66,.44),0)
    # inner walls, cut low
    wall(m,(0,15),(8,15),H1,MINT,PINK,ops=((5.2,7.4,0,H1),)); wall(m,(8,15),(11,15),H1,YEL,PINK); wall(m,(11,15),(16,15),H1,YEL,AQUA,mt=(0,21)); wall(m,(11,15),(11,25),H1,PINK,AQUA,mt=(0,21),ops=((7.3,9.6,0,H1),)); wall(m,(8,6),(8,15),H1,MINT,YEL,ops=((2.2,4.8,0,H1),)); wall(m,(8,6),(16,6),H1,MINT,YEL,ops=((5.4,5.41,0,H1),))
    # windows
    for x,w in ((3.06,1.7),(11.46,1.5)):
        for dx in (-w,0,w): m.box(ID,(x,3.1,-.10),(.06,1.1,.08),WD,1)
        for y in (2.0,3.1,4.2): m.box(ID,(x,y,-.10),(w+.06,.06,.08),WD,1)
    for z,y0,y1,w,x in ((23.4,2.1,3.9,1.,-.10),(10.4,2.5,4.2,1.4,16.10),(18.7,3.0,4.2,.7,16.10)):
        for dz in (-w,0,w): m.box(ID,(x,(y0+y1)/2,z+dz),(.08,(y1-y0)/2,.05),WD,1)
        for y in (y0,y1): m.box(ID,(x,y,z),(.08,.05,w+.05),WD,1)
    # main door frame (left wall z 7.9-11)
    for z in (7.9,11.0): m.box(ID,(-.10,2.15,z),(.20,2.2,.11),WD,1)
    m.box(ID,(-.10,4.32,9.45),(.20,.11,1.66),WD,1)
    # ---- bathroom
    x,z=14.75,15.55; m.rbox(ID,(x,1.72,z+.05),(.72,.52,.24),.10,WH,2); m.cyl(ID,(x,2.24,z+.05),.10,.05,STEEL,6,14)
    m.lathe(TM(p=(x,0,z+1.0)),[0,.05,.5,.95,1.10,1.16],[.40,.44,.38,.60,.68,.66],WH,2,1.18,32); m.lathe(TM(p=(x,0,z+1.0)),[1.14,1.18,1.26,1.28],[.70,.72,.70,.02],(.93,.93,.92),2,1.18,32)
    m.rbox(ID,(15.45,1.75,21.4),(.55,.14,.80),.10,WH,2); m.cyl(ID,(15.5,0,21.4),.20,1.65,WH,2,18,.16); m.tube(ID,[(15.85,1.9,21.4),(15.85,2.25,21.4),(15.65,2.36,21.4),(15.45,2.25,21.4)],.05,STEEL,6); m.box(ID,(15.95,3.55,21.0),(.04,.75,.62),STEEL,6)
    m.tube(ID,[(11.55,2.45,15.35),(11.55,4.4,15.35),(11.7,4.62,15.6),(12.0,4.62,15.95)],.05,STEEL,6); m.lathe(TM(Rx(.5),(12.05,4.40,16.0)),[0,.05,.16],[.34,.33,.05],STEEL,6)
    # ---- bedroom
    m.rbox(ID,(4.1,.42,20.),(3.6,.34,2.75),.10,WD,1); m.rbox(ID,(4.2,1.02,20.),(3.5,.34,2.65),.22,WH,0); m.rbox(ID,(5.2,1.14,20.),(2.55,.30,2.72),.20,(.10,.24,.52),8); m.rbox(ID,(.42,1.75,20.),(.22,1.75,2.9),.16,WD,1)
    for dz in (-1.3,1.3): m.rbox(ID,(1.45,1.58,20+dz),(.62,.30,1.05),.26,(.95,.92,.86),0)
    m.rbox(ID,(9.35,1.95,15.95),(1.45,1.95,.75),.06,WDL,1)
    for sx in (-.73,.73): m.box(ID,(9.35+sx,2.0,16.72),(.68,1.75,.02),WD,1); m.ell(ID,(9.35+sx*.18,2.0,16.80),(.06,.16,.06),GOLD,6,0,12,10)
    m.rbox(ID,(1.0,.62,16.2),(.62,.62,.62),.08,WDL,1); m.cyl(ID,(1.0,1.24,16.2),.10,.55,GOLD,6,14); m.lathe(TM(p=(1.,1.7,16.2)),[0,.02,.62,.64],[.02,.50,.30,.02],(1.,.82,.45),0)
    m.rbox(ID,(.36,4.15,20.),(.34,.42,1.55),.12,WH,1); m.box(ID,(.72,3.86,20.),(.02,.06,1.3),DK,0)
    # ---- kitchen
    m.rbox(ID,(15.1,.92,10.6),(.85,.92,4.2),.05,(.74,.20,.10),1); m.rbox(ID,(15.08,1.92,10.6),(.95,.10,4.3),.05,(.10,.10,.11),2)
    for zz in (7.4,8.8,10.2,11.6,13.0): m.box(ID,(14.24,.98,zz),(.02,.76,.62),(.86,.32,.14),1); m.ell(ID,(14.19,1.35,zz+.42),(.05,.13,.05),GOLD,6,0,10,8)
    m.rbox(ID,(15.05,2.10,9.4),(.70,.09,1.05),.05,STEEL,6)
    for dz in (-.5,.5): m.cyl(ID,(15.05,2.18,9.4+dz),.30,.05,DK,0,18)
    m.cyl(ID,(15.05,2.24,8.9),.42,.50,STEEL,6,26); m.cyl(ID,(15.05,2.74,8.9),.44,.07,STEEL,6,26); m.cyl(ID,(15.05,2.8,8.9),.08,.16,DK,1,10); m.tube(ID,[(15.05,2.66,9.3),(15.05,2.68,10.1)],.07,DK,1)
    m.cyl(ID,(15.05,2.24,9.9),.46,.16,DK,1,24,.52)
    for i,cc in enumerate((RED,YEL,LEAF,TERRA)): m.cyl(ID,(15.4,2.02,11.3+i*.55),.20,.50,cc,1,16); m.cyl(ID,(15.4,2.52,11.3+i*.55),.21,.08,GOLD,6,16)
    m.rbox(ID,(9.25,2.15,7.1),(.95,2.15,.92),.16,(.16,.42,.50),1); m.box(ID,(9.25,2.85,8.03),(.93,.02,.02),DK,0); m.tube(ID,[(9.95,1.5,8.1),(9.95,2.6,8.1)],.06,STEEL,6); m.tube(ID,[(9.95,3.1,8.1),(9.95,3.9,8.1)],.06,STEEL,6)
    m.cyl(ID,(11.4,1.62,11.4),1.15,.12,WDL,1,34); m.cyl(ID,(11.4,0,11.4),.16,1.62,WD,1,14); m.cyl(ID,(11.4,0,11.4),.62,.08,WD,1,20)
    for a in (.5,2.6,4.7): m.cyl(ID,(11.4+1.95*np.sin(a),.98,11.4+1.95*np.cos(a)),.46,.14,RED,1,20); m.cyl(ID,(11.4+1.95*np.sin(a),0,11.4+1.95*np.cos(a)),.09,.98,WD,1,10)
    m.lathe(TM(p=(11.4,1.74,11.4)),[0,.03,.22,.26],[.18,.22,.44,.40],TEAL,2); 
    for i,(dx,dz,cc) in enumerate(((-.12,.05,(.9,.35,.03)),(.14,.10,(.85,.6,.05)),(.0,-.14,(.6,.05,.03)))): m.ell(ID,(11.4+dx,2.02,11.4+dz),.17,cc,1,0,14,10)
    # ---- living room
    X,Z=4.1,1.35; m.rbox(ID,(X,.62,Z),(2.6,.42,1.05),.18,(.70,.16,.06),8); m.rbox(ID,(X,1.40,Z-.82),(2.6,1.05,.34),.24,(.70,.16,.06),8)
    for sx in (-1,1): m.rbox(ID,(X+sx*2.55,.92,Z+.05),(.34,.78,1.1),.24,(.60,.12,.05),8); m.rbox(ID,(X+sx*1.12,1.12,Z+.12),(1.05,.20,.88),.16,(.82,.24,.09),8)
    for sx,cc in ((-1.6,YEL),(1.5,TEAL)): m.rbox(TM(Rz(.2*np.sign(sx))@Rx(-.25),(X+sx,1.75,Z-.25)),(0,0,0),(.48,.46,.18),.16,cc,8)
    m.rbox(ID,(4.1,.62,5.2),(1.5,.09,.85),.07,WDL,1); legs(m,4.1,5.2,1.25,.62,.56,.08)
    m.cyl(ID,(3.7,.71,5.1),.14,.24,WH,2,16); m.box(ID,(4.7,.74,5.3),(.42,.03,.30),(.7,.7,.66),0)
    m.rbox(ID,(12.6,.55,.85),(2.0,.55,.62),.06,WD,1); m.rbox(ID,(12.6,2.15,.62),(1.75,1.02,.09),.05,DK,2); m.cyl(ID,(12.6,1.08,.7),.3,.1,DK,1,16)
    plant(m,15.1,4.7,1.25); plant(m,.95,13.7,1.35,TEAL); plant(m,7.2,.9,1.1,YEL)
    m.box(ID,(1.55,.03,9.45),(.95,.03,1.25),RED,8); m.box(ID,(1.55,.045,9.45),(.75,.03,1.02),(.75,.45,.14),8)
    frame_(m,7.6,3.35,.05,.55,.70,'z',YEL); frame_(m,8.9,3.05,.05,.42,.5,'z',TERRA); frame_(m,.05,3.3,4.4,.75,.6,'x',TEAL); frame_(m,.05,3.6,17.3,.5,.62,'x',MINT); 
    return m
def floor(own,flip=0.,span=5.,yo=None,lim=9e9):
    """tiles as separate slabs; the ones just paid for turn over. flip=strength"""
    m=Mesh(); O=ORD
    for j in range(25):
        for i in range(16):
            u=(own-O[j,i])/span if flip>0 else -1
            if O[j,i]>=lim: u=-1
            y_=yo(i,j) if yo else 0.
            if 0<u<1: 
                a=np.pi*(u*u*(3-2*u)); M=TM(Rx(a),(i+.5,.62*np.sin(np.pi*u)*flip,j+.5)); m.own=INK; q=np.array([(-.5,0,-.5),(.5,0,-.5),(.5,0,.5),(-.5,0,.5)]); k=np.array([(i,j),(i+1,j),(i+1,j+1),(i,j+1)],float); e=[0,0,.035]; m.quad(M,q+[0,.035,0],(0,1,0),k,(1,1,1),20); m.own=PX; m.quad(M,q-[0,.035,0],(0,-1,0),k,(1,1,1),20)
            else: m.own=PX; m.quad(ID,[(i,y_,j),(i+1,y_,j),(i+1,y_,j+1),(i,y_,j+1)],(0,1,0),[(i+1e-4,j+1e-4),(i+1-1e-4,j+1e-4),(i+1-1e-4,j+1-1e-4),(i+1e-4,j+1-1e-4)],(1,1,1),20)
            if y_>.02: m.box(ID,(i+.5,y_/2-.02,j+.5),(.5,y_/2,.5),(.9,.86,.72),0)
    m.own=PX; return m
def door(m,ang,own=PX): # hinge at z=7.95
    o=m.own;m.own=own; M=TM(Ry(ang),(-.1,0,8.0)); m.box(M,(0,2.1,1.45),(.07,2.08,1.42),(.10,.30,.28),1)
    for y in (1.1,3.0): 
        for z in (.75,2.1): m.box(M,(0,y,z),(.10,.72,.48),(.14,.42,.38),1)
    for sx in (-1,1): m.ell(M,(sx*.15,2.0,2.7),(.08,.08,.08),GOLD,6,0,12,10)
    m.own=o
HOUSE=house().baked()
if __name__=='__main__':
    import time
    L=[]
    for own in (50,235):
        m=Mesh(); m.merge(HOUSE); m.merge(floor(own)); t=time.time(); o,d=shot((8,31,50),(8,0,12.2),32,m,own,W=1080,H=1920,ss=2); print(time.time()-t); L.append(post(o,d))
    cv2.imwrite('st/h.png',np.hstack(L)); cv2.imwrite('st/hs.jpg',cv2.resize(np.hstack(L),None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
