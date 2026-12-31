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
