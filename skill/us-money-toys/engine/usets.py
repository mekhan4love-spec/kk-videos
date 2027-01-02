# American set pieces: suburban house with porch and garage, SUV, mailbox, lawn, props for money scenes
from kit import *
SIDING=(.70,.80,.86); SHINGLE=(.24,.25,.28); SHUT=(.10,.14,.20); BRICKUS=(.55,.26,.18); LAWN=(.28,.52,.18); CONC=(.74,.73,.70); ASPH=(.20,.20,.22)
def suburb(m,M,own=REAL,gd=0.,siding=SIDING):
    """two-storey-look ranch with porch + attached garage. front faces +z. about 18 wide (x -6..12), 9 deep"""
    o=m.own; m.own=own
    m.rbox(M,(0,.15,0),(6.2,.18,4.6),.04,(.62,.60,.58),0)                     # foundation
    m.box(M,(0,2.45,-.2),(6.0,2.3,4.2),siding,0)                               # body
    for i in range(18): y=.40+i*.25; m.box(M,(0,y,4.02),(6.02,.012,.035),tuple(np.array(siding)*.78),0)  # lap siding lines
    for sg in (-1,1):                                                           # roof planes
        R=M@TM(Rx(sg*.62),(0,5.9,-.2+sg*2.25)); m.rbox(R,(0,0,0),(6.5,.12,2.75),.05,SHINGLE,1)
        for i in range(-5,6): m.box(R,(0,.13,i*.48),(6.5,.02,.04),(.18,.19,.21),1)
    for sx in (-1,1):                                                           # gable ends
        for i in range(10): y=4.75+i*.2; w=4.2*(1-i/10.5); m.box(M,(sx*5.98,y,-.2),(.04,.105,w),siding,0)
    m.box(M,(4.0,6.4,-1.6),(.45,1.2,.45),BRICKUS,0)                             # chimney
    # front door + porch
    m.box(M,(-.6,1.75,4.05),(.62,1.38,.06),(.62,.08,.08),1); m.box(M,(-.6,1.75,4.10),(.72,1.48,.03),TRIM,1); m.ell(M,(-.15,1.7,4.14),(.06,.06,.06),(.85,.70,.30),6,0,10,8)
    m.rbox(M,(-.6,.30,5.5),(3.2,.20,1.45),.03,(.75,.74,.72),0); m.rbox(M,(-.6,.12,7.15),(1.0,.12,.3),.03,(.75,.74,.72),0)
    m.box(M,(-.6,4.05,5.6),(3.4,.12,1.6),TRIM,1)
    for sx in (-3.5,-1.6,.4,2.3): m.box(M,(sx,2.2,6.9),(.12,1.75,.12),TRIM,1)
    for x in np.arange(-3.6,2.6,.32): m.box(M,(x,.95,6.9),(.03,.42,.03),TRIM,1)
    m.box(M,(-.6,1.38,6.9),(3.0,.05,.05),TRIM,1)
    # windows with black shutters
    for wx in (-4.4,3.6):
        m.box(M,(wx,2.4,4.04),(.95,1.15,.05),TRIM,1); m.box(M,(wx,2.4,4.07),(.82,1.02,.03),(.55,.72,.85),2); m.box(M,(wx,2.4,4.10),(.82,.04,.02),TRIM,1); m.box(M,(wx,2.4,4.10),(.03,1.02,.02),TRIM,1)
        for sx in (-1,1): m.box(M,(wx+sx*1.22,2.4,4.06),(.24,1.15,.04),SHUT,1)
    # garage, attached on the right
    G_=M@TM(p=(9.2,0,.8)); m.box(G_,(0,2.0,-.4),(3.2,1.9,3.4),siding,0)
    for i in range(14): y=.40+i*.25; m.box(G_,(0,y,3.02),(3.22,.012,.035),tuple(np.array(siding)*.78),0)
    for sg in (-1,1): R=G_@TM(Rx(sg*.55),(0,4.7,-.4+sg*1.75)); m.rbox(R,(0,0,0),(3.5,.11,2.05),.05,SHINGLE,1)
    m.box(G_,(0,1.55,3.04),(2.6,1.5,.04),(.95,.95,.93),1)
    for i in range(4): m.box(G_,(0,.40+i*.76,3.08),(2.6,.02,.02),(.75,.75,.73),1)
    for i in range(4):
        for j in range(4): m.box(G_,(-1.95+j*1.3,.78+i*.76,3.07),(.55,.26,.02),(.90,.90,.88),1)
    m.own=o
def yard(m,x0=-14,x1=26,z0=-6,z1=13,own=REAL,drive=(18.4,22.4)):
    o=m.own; m.own=own
    m.box(ID,(( x0+x1)/2,-.12,(z0+z1)/2),((x1-x0)/2,.06,(z1-z0)/2),LAWN,8)
    m.box(ID,((x0+x1)/2,-.05,z1-1.3),((x1-x0)/2,.03,.9),CONC,0)            # sidewalk
    for x in np.arange(x0,x1,1.8): m.box(ID,(x,-.015,z1-1.3),(.02,.005,.9),(.55,.55,.53),0)
    m.box(ID,((x0+x1)/2,-.10,z1+2.6),((x1-x0)/2,.03,2.4),ASPH,0)           # street
    for x in np.arange(x0,x1,3.0): m.box(ID,(x,-.06,z1+2.6),(.7,.005,.07),(.95,.85,.20),0)
    m.box(ID,(sum(drive)/2,-.06,(z0+z1)/2+2.5),((drive[1]-drive[0])/2,.03,(z1-z0)/2-2.5),CONC,0)
    m.own=o
def mailbox(m,x,z,own=REAL,flag=0.):
    o=m.own;m.own=own; m.box(ID,(x,.9,z),(.07,1.0,.07),(.95,.95,.93),1); m.rbox(ID,(x,2.05,z),(.30,.24,.55),.12,(.15,.15,.17),6); m.box(TM(Rx(-flag*1.4),(x+.33,2.0,z-.3)),(0,.25,0),(.02,.25,.05),(.85,.08,.05),1); m.own=o
def suv(m,M,own=REAL,col=(.55,.10,.10)):
    o=m.own;m.own=own; m.rbox(M,(0,1.05,0),(1.05,.55,2.4),.20,col,2); m.rbox(M,(0,1.85,-.35),(.98,.45,1.6),.22,col,2)
    m.box(M,(0,1.90,1.27),(.86,.34,.02),(.12,.16,.22),5); m.box(M,(0,1.90,-1.97),(.86,.34,.02),(.12,.16,.22),5)
    for sx in (-1,1):
        m.box(M,(sx*.99,1.92,-.35),(.02,.34,1.45),(.12,.16,.22),5)
        for sz in (-1.5,1.5): m.cyl(M@TM(Rz(np.pi/2),(sx*.85,.48,sz)),(0,-.18,0),.48,.36,(.06,.06,.06),1,22); m.cyl(M@TM(Rz(np.pi/2),(sx*1.0,.48,sz)),(0,-.02,0),.26,.05,(.70,.70,.72),6,16)
    for sx in (-.7,.7): m.ell(M,(sx,1.15,2.40),(.18,.10,.05),(1.,.95,.80),3,0,12,8)
    m.own=o
def check(key,amount,memo,payee='LOAN SERVICER',w=900,h=400):
    """an invented paper check (no real bank)"""
    k=('chk',key)
    if k not in FL:
        L=ov.Lay(w,h); L.put(ov.rr(h,w,18),0,0,(232,240,228)); L.put(ov.rr(h-20,w-20,12)-0,10,10,(222,234,220))
        for tx,z,x,y,c in (('JAKE & MIA PARKER',30,40,50,(40,60,60)),('No. 1061',28,w-170,50,(40,60,60)),('PAY TO THE ORDER OF',24,40,140,(80,90,90)),(payee,34,330,140,(20,30,80)),(amount,46,w-230,140,(20,30,80)),('MEMO',24,40,300,(80,90,90)),(memo,40,140,298,(180,30,30)),('Jake Parker',38,w-330,298,(20,30,80))):
            q=ov.mask(tx,'m',z); L.put(q,x,y-q.shape[0]/2,c)
        for y in (172,325): L.put(np.ones((3,w-80),np.float32),40,y,(120,130,130))
        FL[k]=L
    return FL[k]
# ---- holiday + credit card props (added 1 Jan 2027 for us02)
def xtree(m,x,z,s=1.,own=REAL,lit=1.):
    """a Christmas tree with ornaments, lights and a star. about 6.5*s high"""
    o=m.own;m.own=own; G=(.07,.30,.12) if own==REAL else (.55,.58,.52)
    m.cyl(ID,(x,G0_,z),.28*s,.9*s,(.35,.20,.10),1,14); m.cyl(ID,(x,G0_,z),1.0*s,.35*s,(.75,.10,.10) if own==REAL else (.6,.6,.58),1,24)  # trunk + tree skirt
    for i,(y0,h,r) in enumerate(((.6,2.2,2.2),(1.9,2.0,1.75),(3.1,1.8,1.3),(4.2,1.7,.85))):
        m.lathe(TM(p=(x,G0_+y0*s,z)),[0,.02,.25,h],[.02,r*s,r*s*.92,.04],G,1,1.,30)
    rng=np.random.default_rng(7); cols=((.85,.08,.08),(.95,.72,.15),(.15,.35,.85),(.90,.90,.92))
    for k in range(34):
        y=.9+rng.random()*4.6; R=(2.15-(y-.6)*.40)*s; a=rng.random()*2*np.pi
        if R<.2: continue
        p=(x+R*np.sin(a)*.93,G0_+y*s,z+R*np.cos(a)*.93); c=cols[k%4] if own==REAL else (.62,.62,.60)
        m.ell(ID,p,(.17*s,.17*s,.17*s),c,6 if own==REAL else 1,0,12,8)
    for k in range(60):
        u=k/60; y=.8+u*5.0; R=(2.2-(y-.6)*.40)*s; a=u*2*np.pi*5.5
        if R<.15: continue
        c=((1.,.85,.40),(1.,.35,.25),(.45,.75,1.),(.55,1.,.55))[k%4] if own==REAL else (.75,.75,.72)
        m.ell(ID,(x+R*np.sin(a),G0_+y*s,z+R*np.cos(a)),(.07*s,.07*s,.07*s),c,3 if (own==REAL and lit) else 1,0,8,6)
    m.tube(ID,[(x+.42*s*np.sin(b),G0_+6.35*s+.42*s*np.cos(b),z) for b in np.linspace(0,2*np.pi,11)],.08*s,GOLD if own==REAL else (.7,.7,.68),6 if own==REAL else 1,0,8)
    m.ell(ID,(x,G0_+6.35*s,z),(.26*s,.26*s,.08*s),(1.,.80,.25) if own==REAL else (.7,.7,.68),3 if own==REAL else 1,0,12,8)
    m.own=o
def gift(m,x,z,w=.8,h=.7,d=.7,col=(.85,.1,.1),rib=(.95,.85,.3),own=REAL,yaw=0.,y=None):
    o=m.own;m.own=own; M=TM(Ry(yaw),(x,G0_ if y is None else y,z))
    if own!=REAL: col=tuple(.52+.12*np.array(col)); rib=(.40,.42,.40)
    m.rbox(M,(0,h,0),(w,h,d),.05,col,1); m.box(M,(0,h,0),(w*1.01,h*1.01,.11),rib,1); m.box(M,(0,h,0),(.11,h*1.01,d*1.01),rib,1)
    for sg in (-1,1): m.ell(M@TM(Rz(sg*.6)),(sg*.18,2*h+.10+abs(sg)*0,0),(.22,.12,.10),rib,1,0,12,8)
    m.own=o
def ccard(m,M,own=REAL,col=(.10,.20,.45)):
    """an invented credit card lying in the xz plane of M, 3.4 x 2.15"""
    o=m.own;m.own=own; m.rbox(M,(0,.03,0),(1.70,.03,1.07),.025,col,2); m.rbox(M,(-.95,.065,-.15),(.26,.01,.20),.01,(.90,.72,.30),6)
    for i in range(4): m.box(M,(-.70+i*.45,.065,.45),(.17,.006,.05),(.85,.85,.88),1)
    m.own=o
def lights(m,M,x0,x1,y,z,own=REAL,n=None):
    o=m.own;m.own=own; n=n or int((x1-x0)*2.2)
    for i in range(n):
        xx=x0+(x1-x0)*i/(n-1); c=((1.,.3,.2),(1.,.85,.35),(.4,.7,1.),(.5,1.,.5))[i%4]; m.ell(M,(xx,y-.12*np.sin(np.pi*((i%5)/4)),z),(.09,.12,.09),c,3,0,8,6)
    m.own=o
def wreath(m,M,own=REAL):
    o=m.own;m.own=own; a=np.linspace(0,2*np.pi,25); m.tube(M,[(.42*np.sin(b),.42*np.cos(b),0) for b in a],.13,(.06,.30,.10),1,0,10,False)
    for sg in (-1,1): m.ell(M@TM(Rz(sg*.5)),(sg*.13,-.42,.12),(.16,.09,.06),(.80,.06,.06),1,0,10,8)
    m.own=o
# ---- health insurance props (added 2 Jan 2027 for us03)
def hoop(m,x,z,own=REAL,yaw=0.):
    """driveway basketball hoop on a black pole; rim faces +z. rim at about y 7.1"""
    o=m.own;m.own=own; M=TM(Ry(yaw),(x,0,z))
    m.box(M,(0,-.05,0),(.5,.05,.5),(.2,.2,.2),1); m.cyl(M,(0,0,0),.14,6.6,(.08,.08,.09),6,14); m.tube(M,[(0,6.5,0),(0,6.9,.55)],.11,(.08,.08,.09),6,0,10)
    m.rbox(M,(0,7.6,.75),(1.6,1.05,.06),.04,(.96,.96,.96),2); m.box(M,(0,7.35,.82),(.55,.42,.012),(.85,.15,.10),1); m.box(M,(0,7.35,.83),(.47,.34,.012),(.96,.96,.96),1)
    a=np.linspace(0,2*np.pi,25); m.tube(M,[(.42*np.sin(b),7.05,1.30+.42*np.cos(b)) for b in a],.035,(.90,.30,.06),6,0,8,False)
    for i in range(12): b=i*np.pi/6; m.tube(M,[(.42*np.sin(b),7.05,1.30+.42*np.cos(b)),(.26*np.sin(b+.3),6.35,1.30+.26*np.cos(b+.3))],.012,(.97,.97,.97),1,0,5)
    m.own=o
def ball(m,p,own=REAL,r=.42):
    o=m.own;m.own=own; m.ell(ID,p,(r,r,r),(.90,.42,.10),1,0,20,14)
    for M in (TM(p=p),TM(Rx(np.pi/2),p),TM(Rz(np.pi/2),p)): m.tube(M,[(r*1.01*np.sin(b),0,r*1.01*np.cos(b)) for b in np.linspace(0,2*np.pi,25)],.018,(.10,.06,.04),1,0,6,False)
    m.own=o
def gauge(m,x,z,k,k2=0.,H=7.,r=.62,tot=1955.):
    """the deductible meter: a glass tube on a white board. k dollars of your coins (colour), k2 dollars of the plan's (grey) on top"""
    o=m.own;m.own=REAL; m.rbox(ID,(x,G0_+H*.5+.35,z-.9),(1.25,H*.5+.75,.08),.06,(.96,.96,.94),0)
    for i in range(11): y=G0_+.35+H*i/10; m.box(ID,(x-.95,y,z-.8),(.22 if i%5==0 else .12,.025,.02),(.25,.3,.3),1)
    m.cyl(ID,(x,G0_,z),r+.18,.35,(.35,.38,.40),6,24); m.cyl(ID,(x,G0_+H+.35,z),r+.14,.2,(.35,.38,.40),6,24)
    for i in range(8): m.tube(ID,[((r+.02)*np.sin(b),G0_+.35+i*H/7,(r+.02)*np.cos(b)) for b in np.linspace(0,2*np.pi,25)] if 0 else [(x+(r+.02)*np.sin(b),G0_+.35+i*H/7,z+(r+.02)*np.cos(b)) for b in np.linspace(0,2*np.pi,25)],.018,(.80,.88,.92),5,0,6,False)
    for sx in (-1,1): m.box(ID,(x+sx*(r+.02),G0_+.35+H/2,z),(.02,H/2,.02),(.80,.88,.92),5)
    h1=H*min(k,tot)/tot; h2=H*min(k2,tot)/tot
    if h1>.01: m.cyl(ID,(x,G0_+.35,z),r*.92,h1,CG,6,26)
    if h2>.01: m.own=INK; m.cyl(ID,(x,G0_+.35+h1,z),r*.92,h2,(.6,.58,.5),1,26)
    m.own=o
def hospital(m,M,own=REAL):
    """a small emergency department: white walls, glass doors, canopy. front faces +z, 16 wide"""
    o=m.own;m.own=own; W_=(.93,.93,.91)
    m.box(M,(0,3.0,-1),(8.,3.0,3.),W_,0); m.box(M,(0,6.1,-1),(8.2,.15,3.2),(.55,.58,.62),1)
    for i in range(5): m.box(M,(-6+i*3,4.6,2.02),(1.0,.8,.04),(.45,.62,.78),2)
    m.box(M,(0,1.45,2.02),(1.7,1.4,.05),(.40,.58,.72),2); m.box(M,(0,1.45,2.06),(.03,1.4,.02),(.7,.7,.72),6)
    m.box(M,(0,3.05,3.4),(3.0,.14,1.6),(.85,.86,.88),1)
    for sx in (-2.7,2.7): m.cyl(M,(sx,0,4.7),.12,3.0,(.75,.76,.78),6,12)
    m.rbox(M,(5.5,7.2,-1),(.95,.95,.12),.15,(.10,.30,.70),1); [m.box(M,(5.5+sx*.33,7.2,-.86),(.11,.6,.02),(1,1,1),3) for sx in (-1,1)]; m.box(M,(5.5,7.2,-.86),(.33,.1,.02),(1,1,1),3)
    m.own=o
def exam_table(m,x,z,own=REAL):
    o=m.own;m.own=own; m.rbox(ID,(x,1.0,z),(1.5,.9,.7),.06,(.80,.78,.74),1); m.rbox(ID,(x,2.05,z),(1.6,.16,.75),.12,(.18,.30,.42),1); m.box(ID,(x,2.23,z),(1.25,.02,.55),(.97,.97,.96),0); m.rbox(TM(Rz(.35),(x-1.55,2.5,z)),(0,0,0),(.55,.14,.75),.1,(.18,.30,.42),1); m.own=o
def confetti(m,t,x0,x1,z0,z1,top=11.,n=70,seed=3,t0=0.):
    rng=np.random.default_rng(seed); cols=((.95,.20,.25),(1.,.80,.15),(.20,.55,.95),(.30,.85,.45),(.85,.35,.90))
    for i in range(n):
        x=rng.uniform(x0,x1); z=rng.uniform(z0,z1); v=rng.uniform(1.5,2.6); y=top-((t-t0)*v+rng.uniform(0,top))%top
        m.own=REAL; m.box(TM(Ry(t*3+i)@Rx(t*5+i),(x+.3*np.sin(t*2+i),y,z)),(0,0,0),(.13,.02,.08),cols[i%5],1)
def brace(m,J,k='R',own=REAL):
    o=m.own;m.own=own; m.cyl(J['foot'+k]@TM(p=(0,-.02,0)),(0,-.05,0),.10,.2,(.95,.95,.95),1,14); m.own=o
def hat(m,J,col=(.95,.75,.15)):
    m.own=REAL; m.lathe(J['head']@TM(Rz(.2),(0,.40,0)),[0,.02,.34],[.13,.13,.005],col,6,1.,18); m.ell(J['head']@TM(Rz(.2),(0,.74,0)),(0,0,0),(.045,.045,.045),(1,1,1),1); m.own=PX
