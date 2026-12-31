from base import *
# American doll's house: 16 wide (x), 25 deep (z), front (z=25) cut away. rooms by floor tile:
# bathroom x11-16 z15-25, bedroom x0-11 z15-25, kitchen x8-16 z6-15, living room the rest.
WD=(.42,.24,.11);WDL=(.66,.46,.26);DK=(.05,.04,.045);WH=(.90,.90,.88);GOLD=(.80,.62,.30);STEEL=(.74,.76,.78);RED=(.62,.05,.05);TEAL=(.10,.34,.40);PINK=(.80,.34,.36);YEL=(.93,.70,.25);MINT=(.55,.66,.58);AQUA=(.66,.78,.82);LEAF=(.10,.34,.08);TERRA=(.62,.30,.14)
TRIM=(.95,.94,.91); GREIGE=(.80,.76,.69); SAGE=(.60,.68,.62); BLUEW=(.64,.72,.78); BATHW=(.74,.84,.86); KITW=(.92,.90,.85); SIDE=(.80,.78,.72)
SOFA=(.42,.44,.47); NAVY=(.10,.16,.32); CAB=(.93,.93,.91); QZ=(.30,.31,.33); SS=(.72,.74,.76)
def wall(m,p0,p1,h,col0,col1,ops=(),th=.12,mt=(0,0)):
    """vertical wall from p0 to p1 in x,z. col0 faces the left-hand side (+n), openings (a,b,y0,y1) along its length"""
    p0,p1=np.array(p0,float),np.array(p1,float); L=np.linalg.norm(p1-p0); alongx=abs(p1[0]-p0[0])>abs(p1[1]-p0[1]); cuts=sorted({0,L,*[q for o in ops for q in o[:2]]}); cap=TRIM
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
    if face=='z': m.box(ID,(x,y,z),(w,h,.05),(.12,.10,.09),1); m.box(ID,(x,y,z+.03),(w*.84,h*.80,.05),col,0)
    else: m.box(ID,(x,y,z),(.05,h,w),(.12,.10,.09),1); m.box(ID,(x+.03*(1 if face=='x' else -1),y,z),(.05,h*.80,w*.84),col,0)
def sash_z(m,xc,w,y0,y1,z): # white double-hung window in a wall along x
    for dx in (-w,w): m.box(ID,(xc+dx,(y0+y1)/2,z),(.07,(y1-y0)/2,.10),TRIM,1)
    for y in (y0,y1): m.box(ID,(xc,y,z),(w+.07,.07,.10),TRIM,1)
    ym=(y0+y1)/2; m.box(ID,(xc,ym,z),(w,.06,.13),TRIM,1); m.box(ID,(xc,y0-.10,z+.12),(w+.25,.05,.18),TRIM,1)
    for yy in ((y0+ym)/2,(ym+y1)/2): m.box(ID,(xc,yy,z),(w,.025,.06),TRIM,1); m.box(ID,(xc,yy,z),(.025,(y1-y0)/4,.06),TRIM,1)
def sash_x(m,zc,w,y0,y1,x):
    for dz in (-w,w): m.box(ID,(x,(y0+y1)/2,zc+dz),(.10,(y1-y0)/2,.07),TRIM,1)
    for y in (y0,y1): m.box(ID,(x,y,zc),(.10,.07,w+.07),TRIM,1)
    ym=(y0+y1)/2; m.box(ID,(x,ym,zc),(.13,.06,w),TRIM,1)
    for yy in ((y0+ym)/2,(ym+y1)/2): m.box(ID,(x,yy,zc),(.06,.025,w),TRIM,1); m.box(ID,(x,yy,zc),(.06,(y1-y0)/4,.025),TRIM,1)
def socket(m,x,y,z,face): # US duplex outlet
    if face=='z':
        m.box(ID,(x,y,z),(.09,.14,.015),TRIM,0)
        for dx in (-.025,.025):
            for dy in (-.05,.05): m.box(ID,(x+dx,y+dy,z+.016),(.008,.022,.004),DK,0)
    else:
        s=1 if face=='x' else -1; m.box(ID,(x,y,z),(.015,.14,.09),TRIM,0)
        for dz in (-.025,.025):
            for dy in (-.05,.05): m.box(ID,(x+.016*s,y+dy,z+dz),(.004,.022,.008),DK,0)
def hsh_(i,j): return ((i*7+j*13)%10)/10.
H0,H1=5.0,2.45
def house():
    m=Mesh()
    # outer walls (front is cut away)
    wall(m,(-.24,-.12),(16.24,-.12),H0,GREIGE,GREIGE,ops=((1.6,5.0,2.0,4.2),(10.2,13.2,2.0,4.2)))
    wall(m,(-.12,0),(-.12,15),H0,SIDE,GREIGE,ops=((7.9,11.0,0,4.25),)); wall(m,(-.12,15),(-.12,25),H0,SIDE,BLUEW,ops=((7.4,9.4,2.1,3.9),))
    wall(m,(16.12,0),(16.12,6),H0,GREIGE,SIDE); wall(m,(16.12,6),(16.12,15),H0,KITW,SIDE,ops=((3.,5.8,2.5,4.2),)); wall(m,(16.12,15),(16.12,25),H0,BATHW,SIDE,mt=(21,0),ops=((3.0,4.4,3.0,4.2),))
    m.box(ID,(8,-.0,25.14),(8.24,.12,.13),TRIM,0)
    m.box(ID,(8,.12,.0),(8,.12,.03),TRIM,1)
    # inner walls, cut low
    wall(m,(0,15),(8,15),H1,GREIGE,BLUEW,ops=((5.2,7.4,0,H1),)); wall(m,(8,15),(11,15),H1,KITW,BLUEW); wall(m,(11,15),(16,15),H1,KITW,BATHW,mt=(0,21)); wall(m,(11,15),(11,25),H1,BLUEW,BATHW,mt=(0,21),ops=((7.3,9.6,0,H1),)); wall(m,(8,6),(8,15),H1,GREIGE,KITW,ops=((2.2,4.8,0,H1),)); wall(m,(8,6),(16,6),H1,GREIGE,KITW,ops=((5.4,5.41,0,H1),))
    # sash windows
    sash_z(m,3.3,1.55,2.0,4.2,-.10); sash_z(m,11.7,1.35,2.0,4.2,-.10)
    sash_x(m,23.4,.95,2.1,3.9,-.10); sash_x(m,10.4,1.35,2.5,4.2,16.10); sash_x(m,18.7,.65,3.0,4.2,16.10)
    # front door frame (left wall z 7.9-11)
    for z in (7.9,11.0): m.box(ID,(-.10,2.15,z),(.20,2.2,.11),TRIM,1)
    m.box(ID,(-.10,4.32,9.45),(.20,.11,1.66),TRIM,1)
    socket(m,7.0,.55,.03,'z'); socket(m,15.98,2.45,13.4,'-x'); socket(m,.03,.55,18.0,'x')
    # ---- bathroom: tub with shower curtain, vanity with mirror, low toilet
    m.rbox(ID,(13.55,.78,16.15),(2.35,.78,1.0),.10,WH,2); m.rbox(ID,(13.55,1.50,16.15),(2.15,.10,.80),.06,(.80,.86,.88),2)
    m.tube(ID,[(11.25,4.35,17.15),(15.95,4.35,17.15)],.04,STEEL,6,0,8)
    for i in range(14): # gathered curtain, pale with a blue stripe
        x=13.2+i*.20; m.box(ID,(x,2.95,17.15+.07*np.sin(i*1.7)),(.105,1.38,.03),(.93,.95,.96) if i%3 else (.45,.62,.78),0)
    m.tube(ID,[(15.95,3.6,16.1),(15.75,3.75,16.1)],.04,STEEL,6); m.lathe(TM(Rz(1.2),(15.7,3.72,16.1)),[0,.04,.14],[.16,.15,.04],STEEL,6)
    m.rbox(ID,(15.68,1.55,19.6),(.26,.48,.62),.06,WH,2); m.lathe(TM(p=(15.0,0,19.6)),[0,.05,.45,.80,.92,.96],[.30,.34,.30,.44,.50,.48],WH,2,1.25,32); m.lathe(TM(p=(15.0,.95,19.6)),[0,.04,.06],[.50,.50,.02],(.94,.94,.93),2,1.25,32)
    m.ell(ID,(15.68,2.06,19.95),(.05,.03,.08),STEEL,6,0,10,8)
    m.rbox(ID,(15.42,.88,22.7),(.55,.88,1.05),.05,(.30,.40,.46),1); m.rbox(ID,(15.40,1.82,22.7),(.62,.07,1.12),.04,(.92,.92,.90),2); m.cyl(ID,(15.35,1.80,22.7),.34,.05,(.80,.84,.86),2,24)
    for dz in (-.5,.5): m.box(ID,(14.86,.88,22.7+dz),(.02,.7,.46),(.36,.47,.54),1); m.ell(ID,(14.83,1.3,22.7+dz*.2),(.03,.03,.05),STEEL,6,0,8,8)
    m.tube(ID,[(15.85,1.9,22.7),(15.85,2.25,22.7),(15.65,2.36,22.7),(15.55,2.25,22.7)],.04,STEEL,6); m.box(ID,(15.97,3.35,22.7),(.04,.80,.85),STEEL,6); m.box(ID,(15.95,3.35,22.7),(.03,.86,.91),TRIM,1)
    m.box(ID,(13.4,.025,19.4),(.75,.02,1.05),(.55,.68,.78),8)
    m.tube(ID,[(11.35,3.0,19.0),(11.35,3.0,20.6)],.03,STEEL,6); m.box(ID,(11.42,2.55,19.8),(.03,.5,.7),(.95,.92,.82),8)
    # ---- bedroom: high bed with headboard, two nightstands, dresser, carpet
    m.rbox(ID,(3.4,.62,20.),(3.1,.30,2.3),.08,WD,1); m.rbox(ID,(3.45,1.22,20.),(3.0,.32,2.2),.18,WH,0); m.rbox(ID,(4.0,1.42,20.),(2.5,.20,2.30),.18,NAVY,8); m.rbox(ID,(1.68,1.48,20.),(.26,.12,2.28),.10,(.92,.92,.90),8)
    m.rbox(ID,(.32,1.9,20.),(.16,1.55,2.45),.12,(.55,.56,.58),8)
    for dz in (-1.1,1.1): m.rbox(ID,(1.05,1.72,20+dz),(.42,.24,.95),.20,(.96,.95,.92),0)
    for z in (16.95,23.05):
        m.rbox(ID,(.75,.62,z),(.55,.62,.52),.05,WDL,1); m.box(ID,(1.31,.70,z),(.02,.2,.4),WD,1); m.cyl(ID,(.75,1.24,z),.18,.08,(.85,.84,.80),2,16); m.cyl(ID,(.75,1.32,z),.05,.6,(.85,.84,.80),2,10); m.lathe(TM(p=(.75,1.9,z)),[0,.02,.55,.57],[.02,.40,.28,.02],(1.,.92,.75),0)
    m.rbox(ID,(6.6,1.0,15.68),(1.5,1.0,.55),.05,WDL,1)
    for y in (.45,1.0,1.55):
        for sx in (-.74,.74): m.box(ID,(6.6+sx,y,16.24),(.70,.24,.02),WD,1); m.ell(ID,(6.6+sx,y,16.28),(.07,.03,.03),GOLD,6,0,10,8)
    frame_(m,.05,3.5,20.,.95,.55,'x',(.55,.68,.78))
    # ---- kitchen: white shaker cabinets, quartz top, range + hood, dishwasher, double-door fridge, island, coffee maker
    m.rbox(ID,(15.3,.92,10.5),(.75,.92,4.15),.04,CAB,1); m.rbox(ID,(15.25,1.90,10.5),(.85,.07,4.25),.03,QZ,2)
    for zz in (6.9,8.0,9.45,11.35,13.6,14.4):
        m.box(ID,(14.54,.98,zz),(.02,.72,.42 if zz in (13.6,14.4) else .48),(.86,.86,.84),1); m.box(ID,(14.50,1.45,zz-.30),(.02,.12,.02),STEEL,6)
    m.box(ID,(14.53,.95,7.6),(.04,.78,.62),SS,6); m.box(ID,(14.49,.95,7.6),(.02,.42,.48),(.06,.06,.07),2); m.tube(ID,[(14.40,1.55,7.1),(14.40,1.55,8.1)],.03,STEEL,6)
    m.rbox(ID,(15.2,1.99,7.6),(.72,.04,.66),.02,(.06,.06,.07),2)
    for dx,dz in ((-.3,-.3),(-.3,.3),(.3,-.3),(.3,.3)): m.cyl(ID,(15.2+dx,2.03,7.6+dz),.17,.02,(.25,.25,.26),6,16)
    m.lathe(TM(Ry(np.pi/4),(15.45,3.55,7.6)),[0,.05,.6,.65,1.3],[.95,.95,.45,.30,.30],SS,6,1.,5)
    m.box(ID,(14.53,.95,12.25),(.03,.82,.62),SS,6); m.box(ID,(14.49,1.62,12.25),(.02,.05,.5),(.2,.2,.2),6)
    m.box(ID,(15.25,1.93,10.4),(.42,.03,.62),(.55,.57,.60),6); m.tube(ID,[(15.75,1.95,10.4),(15.75,2.75,10.4),(15.4,2.95,10.4),(15.2,2.7,10.4)],.04,STEEL,6)
    for z0,z1 in ((6.3,8.8),(12.1,14.7)):
        m.rbox(ID,(15.55,4.05,(z0+z1)/2),(.45,.75,(z1-z0)/2),.03,CAB,1)
        for zz in np.arange(z0+.62,z1,1.25): m.box(ID,(15.09,4.05,zz),(.02,.66,.56),(.86,.86,.84),1)
    m.rbox(ID,(9.25,2.35,6.95),(1.0,2.35,.82),.06,SS,6); m.box(ID,(9.25,2.35,7.78),(.012,2.3,.02),(.2,.2,.22),0)
    for dx in (-.12,.12): m.tube(ID,[(9.25+dx,1.8,7.92),(9.25+dx,3.4,7.92)],.035,(.85,.86,.88),6)
    m.box(ID,(9.62,3.2,7.79),(.18,.26,.01),(.12,.14,.16),2)
    m.rbox(ID,(11.7,.95,10.5),(1.05,.95,2.3),.04,NAVY,1); m.rbox(ID,(11.55,1.94,10.5),(1.45,.07,2.55),.03,(.88,.88,.86),2)
    for z in (9.0,10.5,12.0):
        m.cyl(ID,(9.65,1.25,z),.34,.10,(.20,.18,.17),1,18); m.cyl(ID,(9.65,0,z),.05,1.25,(.12,.12,.12),6,8); m.tube(ID,[(9.40,.5,z),(9.90,.5,z)],.025,(.12,.12,.12),6)
    m.lathe(TM(p=(11.8,2.01,11.3)),[0,.03,.22,.26],[.18,.22,.42,.40],(.85,.85,.82),2)
    for dx,dz,cc in ((-.12,.05,(.85,.10,.06)),(.14,.10,(.95,.75,.12)),(.0,-.14,(.30,.55,.10))): m.ell(ID,(11.8+dx,2.28,11.3+dz),.15,cc,1,0,14,10)
    m.rbox(ID,(15.2,2.35,13.7),(.28,.40,.25),.04,(.08,.08,.09),1); m.cyl(ID,(15.05,1.97,13.7),.15,.32,(.55,.60,.62),5,16); m.box(ID,(15.2,2.80,13.7),(.30,.05,.27),(.08,.08,.09),1)
    # ---- living room: gray sectional, stone fireplace with TV, oak floor, rug, coffee table, floor lamp
    X,Z=4.2,1.35; m.rbox(ID,(X,.62,Z),(2.7,.40,1.0),.16,SOFA,8); m.rbox(ID,(X,1.35,Z-.78),(2.7,.95,.30),.20,SOFA,8)
    m.rbox(ID,(1.85,.62,3.9),(.95,.40,1.75),.16,SOFA,8); m.rbox(ID,(1.12,1.35,3.4),(.30,.95,2.2),.20,SOFA,8)
    m.rbox(ID,(6.95,.95,Z+.05),(.30,.62,1.05),.18,SOFA,8)
    for xx in (2.9,4.6): m.rbox(ID,(xx,1.08,Z+.10),(.82,.18,.82),.14,(.48,.50,.53),8)
    for sx,cc,rz in ((2.4,(.85,.70,.40),.2),(5.6,(.30,.45,.55),-.2)): m.rbox(TM(Rz(rz)@Rx(-.25),(sx,1.68,Z-.30)),(0,0,0),(.42,.40,.14),.14,cc,8)
    m.box(ID,(4.0,.025,5.4),(2.4,.02,1.9),(.72,.66,.56),8); m.box(ID,(4.0,.035,5.4),(2.1,.02,1.6),(.80,.74,.62),8)
    m.rbox(ID,(4.3,.70,5.3),(1.25,.07,.70),.05,WDL,1); legs(m,4.3,5.3,1.05,.52,.64,.07,(.15,.12,.10))
    m.box(ID,(4.7,.80,5.3),(.38,.04,.28),(.85,.30,.20),0); m.cyl(ID,(3.8,.77,5.1),.14,.22,WH,2,16)
    m.cyl(ID,(7.3,0,.9),.30,.06,DK,6,16); m.cyl(ID,(7.3,0,.9),.05,3.3,DK,6,10); m.lathe(TM(p=(7.3,3.2,.9)),[0,.02,.6,.62],[.02,.42,.30,.02],(1.,.93,.78),0)
    m.rbox(ID,(12.6,1.85,.40),(1.75,1.85,.42),.04,(.62,.60,.57),0)
    for i in range(7):
        for j in range(6): g=hsh_(i,j); m.box(ID,(11.12+i*.48+.24*(j%2),.35+j*.58,.83),(.22,.26,.02),(.56+.10*g,.54+.09*g,.51+.08*g),0)
    m.box(ID,(12.6,.85,.85),(.75,.65,.03),(.04,.03,.03),0); m.box(ID,(12.6,2.05,.85),(2.0,.09,.34),WD,1)
    m.box(ID,(12.6,3.45,.88),(1.35,.75,.06),(.03,.03,.04),2)
    for i,cc in enumerate(((.85,.80,.70),(.30,.38,.30),(.70,.20,.15))): m.box(ID,(11.0+i*.35,2.36,.95),(.12,.22,.10),cc,1)
    plant(m,15.1,4.7,1.25,(.85,.84,.80)); plant(m,.95,13.7,1.25,(.25,.25,.27)); plant(m,8.8,.8,1.0,TERRA)
    m.box(ID,(1.35,.03,9.45),(.85,.02,1.2),(.45,.30,.22),8)
    frame_(m,.05,3.3,4.2,.75,.6,'x',(.70,.55,.35)); frame_(m,7.9,3.3,10.5,.6,.45,'-x',(.45,.60,.70))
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
                a=np.pi*(u*u*(3-2*u)); M=TM(Rx(a),(i+.5,.62*np.sin(np.pi*u)*flip,j+.5)); m.own=INK; q=np.array([(-.5,0,-.5),(.5,0,-.5),(.5,0,.5),(-.5,0,.5)]); k=np.array([(i,j),(i+1,j),(i+1,j+1),(i,j+1)],float); m.quad(M,q+[0,.035,0],(0,1,0),k,(1,1,1),20); m.own=PX; m.quad(M,q-[0,.035,0],(0,-1,0),k,(1,1,1),20)
            else: m.own=PX; m.quad(ID,[(i,y_,j),(i+1,y_,j),(i+1,y_,j+1),(i,y_,j+1)],(0,1,0),[(i+1e-4,j+1e-4),(i+1-1e-4,j+1e-4),(i+1-1e-4,j+1-1e-4),(i+1e-4,j+1-1e-4)],(1,1,1),20)
            if y_>.02: m.box(ID,(i+.5,y_/2-.02,j+.5),(.5,y_/2,.5),(.9,.86,.72),0)
    m.own=PX; return m
def door(m,ang,own=PX): # six-panel front door, hinge at z=7.95
    o=m.own;m.own=own; M=TM(Ry(ang),(-.1,0,8.0)); m.box(M,(0,2.1,1.45),(.07,2.08,1.42),(.12,.20,.32),1)
    for y in (.8,2.1,3.35):
        for z in (.8,2.1): m.box(M,(0,y,z),(.10,.5 if y!=3.35 else .45,.48),(.16,.26,.40),1)
    for sx in (-1,1): m.ell(M,(sx*.15,2.0,2.6),(.07,.07,.07),(.75,.62,.32),6,0,12,10)
    m.own=o
HOUSE=house().baked()
if __name__=='__main__':
    import time
    L=[]
    for own in (400,23):
        m=Mesh(); m.merge(HOUSE); m.merge(floor(own)); door(m,0.); t=time.time(); o,d=shot((8,31,50),(8,0,12.2),32,m,own,W=540,H=960,ss=2); print(time.time()-t); L.append(post(o,d))
    cv2.imwrite('st/h.jpg',np.hstack(L))
