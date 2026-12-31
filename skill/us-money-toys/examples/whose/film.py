from usets import *
n=lambda s:T('n',s)
S=dict(hook=0.,ext=n(9.6)-.08,kit=n(13.15)-.10,bed=n(15.9)-.06,bath=n(17.95)-.06,why=n(19.95)-.20,owe=n(32.1)-.12,fix=n(36.2)-.12,stmt=n(45.8)-.10,send=n(48.4)-.12,end=END+.10)
name,_=runner(S)
PAY=2174.29
CAPS=dict(en=mkcaps([
 ('n',0,1.7,"*60* mortgage payments."),('n',2.3,5.45,"*$130,457* paid."),('n',5.8,9.4,"Only *$18,113*|touched the loan."),
 ('n',9.7,13.0,"At the end: how to cut|*nearly 7 years.*"),
 ('n',13.2,14.8,"So whose *kitchen* is this?"),('n',14.95,15.9,"*The bank's.*"),('n',15.92,16.6,"The *bedroom?*"),('n',16.75,17.95,"*Also the bank's.*"),('n',17.98,18.95,"And the *toilet?*"),('n',19.0,19.9,"*Enjoy it.*"),
 ('n',20.0,20.6,"*Why?*"),('n',20.75,22.7,"At *7.21%*..."),('n',22.75,26.0,"the first *$2,174* payment"),('n',26.0,29.2,"sends *$1,923* to interest."),('n',29.25,32.0,"Just *$252* to the loan."),
 ('n',32.2,34.3,"Interest is charged on|what you *still owe*,"),('n',34.45,36.1,"so the bank *eats first.*"),
 ('n',36.35,37.1,"*The fix:*"),('n',37.2,40.7,"*$200 extra* a month,|marked *principal only.*"),('n',40.9,42.7,"*Nearly 7 years* early,"),('n',42.75,45.7,"about *$125,000* kept."),
 ('n',45.9,48.2,"Find the *principal* line|on your statement *today.*"),('n',48.4,50.6,"Send this to a friend|who *just bought a house.*")]))
# ----------------------------------------------------------------- helpers
def lie(m,who,x,y,z,t,**q): # on the back, head towards -x, face up
    R=np.array([[0,-1,0],[0,0,1],[-1,0,0]],float).T; R=np.column_stack([(0,0,-1),(-1,0,0),(0,1,0)]); M=TM(R*S0,(x,y,z)); return person(m,M,idle(t,.3,**q),who)
def sector(m,c,r,h,a0,a1,col,own=REAL,n_=28):
    o=m.own;m.own=own; c=np.asarray(c,float); a=np.linspace(a0,a1,n_); ring=np.stack([np.sin(a)*r,np.zeros(n_),np.cos(a)*r],1)
    v=np.vstack([[c+(0,h,0)],c+ring+(0,h,0)]); tri=[(0,i+1,i+2) for i in range(n_-1)]; m.add(v,np.tile([0,1,0],(len(v),1)),np.stack([v[:,0]+v[:,2],v[:,2]*.5],1),col,1,np.array(tri))
    top=c+ring+(0,h,0); bot=c+ring; V=np.stack([bot,top],0); N_=np.stack([ring/r,ring/r],0); m.grid(V,N_,np.stack([V[...,0]*.5+V[...,2]*.5,V[...,1]*2],-1),tuple(np.array(col)*.80),1)
    for aa,sg in ((a0,-1),(a1,1)):
        d=np.array([np.sin(aa),0,np.cos(aa)]); nn=np.cross([0,1,0],d)*(-sg); q=np.array([c,c+d*r,c+d*r+(0,h,0),c+(0,h,0)]); m.add(q,np.tile(nn,(4,1)),np.stack([q[:,0]+q[:,2],q[:,1]*2],1),(.95,.80,.45),1,np.array([[0,1,2],[0,2,3]]))
    m.own=o
def house_shot(t,own,cam,tg,fov,m,res,ss,D=(),flip=0.,**k):
    m.merge(HOUSE); m.merge(floor(own,flip,4.) if flip else floor_cached()); door(m,0.)
    return bigd(t,cam,tg,fov,m,own,res,ss,D=D,**k)
def floor_cached():
    if 'fl0' not in FL: FL['fl0']=floor(-1).baked()
    return FL['fl0']
def bub(im,t,a,b,rows,x,y,col=(16,110,70),w=560):
    if a<=t<=b: bubble(im,rows,x,y,t,a,w,col,b)
# ----------------------------------------------------------------- scenes
def scene(t,res,ss):
    k=name(t); A=dict(res=res,ss=ss); u=t-S[k]; m=bare(); D=[]
    if k=='hook':
        own=float(lerp(400,23,smoother(n(6.0),n(8.7),t)))
        drn=float(sm(n(6.2),n(7.4),t)); hop_=abs(np.sin(t*6))*(t<n(5.8))
        P(m,'jake',4.2,9.6,.55,t,.5,smile=1.-1.6*drn,browa=drn,shR=.5+1.9*(1-drn),elR=.4,openR=1,y=G0_+.25*hop_,lookx=.6*drn,s=2.3)
        P(m,'mia',6.0,10.6,-.3,t,.2,smile=1.-1.6*drn,browa=drn,shL=.5+1.9*(1-drn),elL=.4,openL=1,y=G0_+.25*abs(np.sin(t*6+1))*(t<n(5.8)),hy=.4*drn,s=2.2,maw=.5*float(np.exp(-((t-n(6.9))/.4)**2)))
        s=smoother(-.3,n(9.5),t); return house_shot(t,own,lerp((8,40,60),(8.2,36,57),s)+shake(t),lerp((8,0,11.6),(8.2,0,12.4),s),35,m,res,ss,flip=1. if n(5.9)<t<n(8.9) else 0.,smc=(8,0,12.5),smr=17)
    if k=='ext':
        yard(m); suburb(m,TM(p=(0,0,0))); mailbox(m,15.6,10.4,flag=float(sm(n(10.2),n(10.5),t))); suv(m,TM(p=(20.4,G0_+.1,7.0)))
        w=np.sin(t*9)
        P(m,'jake',1.0,9.9,.15,t,.5,shR=2.7,elR=.4+.35*w,openR=1,abdR=.2,smile=1.,s=2.5); P(m,'mia',3.5,10.1,-.12,t,.2,shL=2.7,elL=.4-.35*w,openL=1,abdL=.2,smile=1.,s=2.4,pig=np.sin(t*5))
        s=smoother(-.3,4.,u); return bigd(t,lerp((3.2,7.0,44),(3.0,6.4,41),s)+shake(t),lerp((3.4,3.6,5),(3.0,3.4,5),s),40,m,0,smc=(4,0,5),smr=20,**A)
    if k=='kit':
        up=float(sm(n(14.95),n(15.2),t)); pt=float(sm(n(13.4),n(13.8),t))
        P(m,'jake',10.2,13.4,2.5,t,.5,shR=.4+1.3*pt,elR=.2,ptR=1,openR=0,smile=.4-1.2*up,browa=up,lookx=-.4,s=2.3)
        P(m,'officer',13.55,9.2,-.55,t,.3,y=G0_-4.2*(1-up)+.35*hop(t,n(15.0),.4),shR=2.6*up,elR=.4,openR=1,shL=2.6*up,elL=.4,openL=1,abdR=.4,abdL=.4,smile=1.,maw=.7*float(np.exp(-((t-n(15.4))/.3)**2)),s=2.3)
        s=smoother(-.3,3.,u); return house_shot(t,23,lerp((12.0,18,34),(11.8,16.5,32),s)+shake(t),(12.0,1.2,10.4),34,m,res,ss,smc=(12,0,10),smr=9)
    if k=='bed':
        b=float(sm(n(16.8),n(17.1),t)); lie(m,'officer',5.25,2.18,20.,t,shR=2.9,shL=2.9,elR=2.1,elL=2.1,smile=1.,lid=.12 if b<.5 else 1.,hipR=.05,kneeL=.25,maw=.6*float(np.exp(-((t-n(17.3))/.3)**2)),hy=-.5*b)
        P(m,'jake',6.5,17.9,-1.7,t,.5,smile=-.5,browa=.9,shR=.3,s=2.3)
        s=smoother(-.3,2.5,u); return house_shot(t,23,lerp((4.6,13,38),(4.4,12,36),s)+shake(t),(4.3,1.2,20.0),34,m,res,ss,smc=(4,0,20),smr=8)
    if k=='bath':
        sit_=float(sm(n(19.0),n(19.3),t)); Q=dict(smile=-.2-.6*sit_,browa=.7,lookx=-.3,shR=.4+1.2*(1-sit_)*float(sm(n(18.2),n(18.5),t)),elR=1.2,openR=1)
        if sit_<.5: P(m,'jake',13.5,20.2,1.9,t,.5,s=2.3,**Q)
        else: sit(m,'jake',15.0,19.6,1.02,-np.pi/2,idle(t,.5,**Q|dict(shR=.5,shL=.5,elR=1.3,elL=1.3)),2.3)
        a=float(sm(n(18.6),n(18.9),t)); P(m,'officer',lerp(10.0,11.1,a),23.5,1.9,t,.3,lean=-.2*a,shL=1.3*a,elL=1.8,abdL=.6,smile=1.,lid=.7,s=2.3)
        s=smoother(-.3,3.2,u); return house_shot(t,23,lerp((12.6,15.5,40),(12.8,14.5,38.5),s)+shake(t),(13.2,1.2,20.0),34,m,res,ss,smc=(14,0,20),smr=7)
    if k=='why':
        # one $2,174 payment as 21.74 coins of $100, then it splits: 19.23 to interest, 2.52 to the loan
        c0=n(22.95); c1=n(25.3); nn=21.74*float(np.clip((t-c0)/(c1-c0),0,1)); h=.20; X0,Z0=8.,14.
        i1=n(26.3); i2=n(28.6); j1=n(29.8); j2=n(31.0); gi=19.23*float(np.clip((t-i1)/(i2-i1),0,1)); gj=2.51*float(np.clip((t-j1)/(j2-j1),0,1))
        left=nn-gi-gj
        for i in range(int(np.ceil(left))): f=min(1,left-i); m.own=REAL; m.cyl(TM(Ry(i*.5),(X0,G0_+i*h+(2.5*(1-min(1,(nn-i)))**2 if t<c1 else 0),Z0)),(0,0,0),.95,h*.93*f,CG,6,30); m.own=PX
        for i in range(int(np.ceil(gi))): f=min(1,gi-i); m.own=INK; m.cyl(TM(Ry(i*.7),(4.9,G0_+i*h+2*(1-f),Z0+.5)),(0,0,0),.95,h*.93,(.6,.58,.5),1,30); m.own=PX
        for i in range(int(np.ceil(gj))): f=min(1,gj-i); m.own=REAL; m.cyl(TM(Ry(i*.7),(11.1,G0_+i*h+2*(1-f),Z0+.6)),(0,0,0),.95,h*.93*(1 if i<2 else .51),CG,6,30); m.own=PX
        suburb(m,TM(Ry(-.25),(12.6,G0_,11.2))@np.diag([.24,.24,.24,1.]),REAL)
        ch=float(sm(i1,i1+.4,t)); P(m,'officer',3.0,16.6,.45,t,.3,smile=.4+.6*ch,shR=.4+1.4*ch,elR=.6,openR=1,shL=.4,lid=1-.3*ch,s=2.2,maw=.5*mo('n',t)*0)
        P(m,'jake',12.9,16.8,-.5,t,.5,smile=.3-1.2*float(sm(j1,j2,t)),browa=float(sm(j1,j2,t)),shL=.4,s=2.1)
        m.own=REAL; [m.cyl(TM(Rx(np.pi/2)@Rz(.3*np.sin(t*2)),(8+3.8*np.cos(a_),.0,10)),(0,0,0),.01,.01,CG) for a_ in ()]; m.own=PX
        s=smoother(-.3,12.,u); return bigd(t,lerp((8,11,54),(8,10.4,52.0),s)+shake(t),(8,2.6,14.5),32,m,0,smc=(8,1,15),smr=10,**A)
    if k=='owe':
        e=float(sm(n(34.8),n(35.4),t)); tb=TM(p=(8,G0_,15)); m.own=REAL; m.cyl(tb,(0,0,0),.25,1.9,(.20,.16,.12),1,14); m.cyl(tb,(0,1.9,0),2.6,.14,(.55,.36,.20),1,40); m.cyl(tb,(0,2.04,0),2.0,.05,(.96,.96,.94),2,40); m.own=PX
        a_=2*np.pi*.884; base=np.array([8,G0_+2.12,15.]); off=lerp(np.zeros(3),np.array([-2.4,1.6,1.2]),e)
        sector(m,base+off,1.75,.42,np.pi,np.pi+a_,(.86,.56,.26),INK if e>.02 else REAL); sector(m,base+np.array([.12,0,.1]),1.75,.42,np.pi+a_,3*np.pi,(.86,.56,.26),REAL)
        P(m,'officer',4.4,16.8,.55,t,.3,smile=1.,maw=.9*e*abs(np.sin(t*9)),shR=.4+1.6*e,shL=.4+1.6*e,elR=1.0,elL=1.0,openR=1,openL=1,s=2.2)
        P(m,'jake',11.4,17.2,-.55,t,.5,smile=-.6,browa=.9,shR=.3+.8*e,elR=1.6,s=2.1); P(m,'mia',12.9,16.2,-.7,t,.2,smile=-.4,browa=.6,s=2.0)
        s=smoother(-.3,4.5,u); return bigd(t,lerp((8,12,52),(8,11.4,50),s)+shake(t),(8,2.4,15),33,m,0,smc=(8,1,15),smr=10,**A)
    if k=='fix':
        # 30 blocks = 30 years of payments; the last 6 yrs 10 mos fly off, the paid-off house comes closer
        go=float(smoother(n(41.0),n(42.4),t)); N=30; L_=1.25
        for i in range(N):
            z=17.0-i*L_; fly=0.
            if i>=N-7: frac=1. if i<N-1 else .83; fly=go*(1.0 if i>=N-7 else 0)*(1 if frac>=1 else 1)
            if i==N-7: fly=go*.83
            yy=G0_+fly*(5+.4*(i-(N-7)))*(fly>0); m.own=INK; m.rbox(TM(Rz(fly*.8*(i%2*2-1)),(8+fly*(i-26)*.6,yy,z)),(0,.25,0),(1.3,.25,.52),.06,(.62,.60,.55),1,3); m.own=PX
        end_z=17.0-(N-.5)*L_+6.83*L_*go+.9; suburb(m,TM(p=(8,G0_,end_z-4.6))@np.diag([.42,.42,.42,1.]),REAL)
        cp=float(sm(n(43.2),n(45.0),t)); cn=25*cp
        for i in range(int(np.ceil(cn))): f=min(1,cn-i); m.own=REAL; m.cyl(TM(Ry(i*.5),(12.0,G0_+i*.13+2*(1-f),15.0)),(0,0,0),.62,.12,CG,6,30); m.own=PX
        cheer=float(sm(n(42.3),n(42.6),t)); hp_=abs(np.sin(t*7))*cheer
        P(m,'jake',5.2,16.0,.35,t,.5,smile=1.,shR=.4+2.3*cheer,shL=.4+2.3*cheer,elR=.3,elL=.3,openR=1,openL=1,y=G0_+.3*hp_,s=1.8)
        P(m,'mia',10.6,16.6,-.35,t,.2,smile=1.,shR=.4+2.3*cheer,shL=.4+2.3*cheer,elR=.3,elL=.3,openR=1,openL=1,y=G0_+.3*abs(np.sin(t*7+1))*cheer,s=1.75)
        c_=float(sm(n(37.3),n(37.7),t)*(1-sm(n(40.7),n(41.0),t))); M=TM(Rx(-.15),(8,5.0-6*(1-c_)+.1*np.sin(t*2),15.2)); D=[]
        s=smoother(-.3,10.,u); return bigd(t,lerp((8,15,39),(8,14.5,36.5),s)+shake(t),lerp((8,0,3.5),(8,0,2.0),s),38,m,0,D=D,smc=(8,0,8),smr=16,**A)
    if k=='stmt':
        a=float(sm(0,.35,u)); M=TM(Rz(-.03)@Rx(-.05),(8,4.4-8*(1-a),15)); m.own=REAL; m.rbox(M,(0,0,-.05),(2.8,3.4,.05),.04,(.96,.96,.94),0); m.own=PX
        hl=float(sm(n(46.4),n(47.0),t))
        D=[(sign('stmt',[('MONTHLY MORTGAGE STATEMENT',44,(20,40,60),70),('Payment 61 of 360',36,(80,90,100),150),('PAYMENT DUE       $2,174.29',42,(20,30,40),280),('Interest           $1,813.84',42,(150,40,40),380),('Principal            $360.45',46,(20,110,70),480),('Escrow (taxes, insurance)  see p. 2',30,(80,90,100),580),('Unpaid principal  $301,887.38',40,(20,30,40),700)],760,860),M@TM(p=(0,0,.01)),2.6,2.95)]
        if hl>0: m.own=REAL; m.box(M,(-2.3+2.3*hl,-.34,.06),(2.3*hl,.19,.01),(1.,.92,.25),3); m.own=PX
        P(m,'jake',3.6,18.6,.4,t,.5,shR=.4+1.3*hl,ptR=1,elR=.2,smile=.6,s=2.0); P(m,'mia',12.4,18.6,-.4,t,.2,smile=.8,s=1.95)
        s=smoother(-.3,3.,u); return bigd(t,lerp((8,5.0,31),(8,4.8,29.4),s)+shake(t),(8,4.7,15),34,m,0,D=D,smc=(8,1,15),smr=9,**A)
    # send: a new family moves in next door; the SOLD sign is still on the lawn
    yard(m,drive=(30,31)); suburb(m,TM(p=(0,0,0)),REAL,siding=(.86,.82,.70))
    m.own=REAL; m.box(ID,(4.4,1.0,8.4),(.05,1.15,.05),TRIM,1); m.box(ID,(5.2,2.1,8.4),(.85,.05,.05),TRIM,1); m.own=PX
    D=[(sign('sold',[('SOLD',110,(250,250,250),95)],420,190,(170,30,35),1.,14),TM(p=(5.2,1.5,8.48)),.82,.37)]
    m.own=REAL; m.box(ID,(5.2,1.5,8.4),(.84,.38,.04),(.70,.12,.14),1); m.own=PX
    hi=float(sm(n(48.6),n(49.0),t))
    P(m,'jake',8.6,10.6,-.5,t,.5,shR=1.1+.4*hi,elR=1.6,s=2.3,smile=.8); P(m,'mia',10.4,10.9,-.6,t,.2,shL=2.4*hi,elL=.4+.3*np.sin(t*9),openL=1,smile=1.,s=2.2)
    J=P(m,'sam',1.2,9.6,.3,t,.4,shR=1.0,shL=1.0,elR=1.2,elL=1.2,smile=.9,s=2.3); box3(m,TM(p=(1.2+.3,1.7,10.4)),REAL,(.70,.55,.35),(.55,.42,.45))
    P(m,'rosa',3.4,9.9,.1,t,.6,shL=2.5*hi,elL=.15,abdL=1.1,openL=1,smile=1.,s=2.2)
    m.own=REAL; ph=TM(Rx(-.3),(8.85,2.55,11.2)); phone(m,ph); m.own=PX
    s=smoother(-.4,END-S['send']+2.,u); return bigd(t,lerp((5.2,5.8,33),(5.4,7.4,35),s)+shake(t),lerp((5.2,2.8,7),(5.4,2.6,6),s),38,m,0,D=D,smc=(5,0,7),smr=18,**A)
def overlay(im,t,lang):
    k=name(t); ks=list(S.values()); nx=min([b for b in ks if b>t]+[DUR+9])
    if n(10.2)<t<S['fix']+.2: chip(im,'AT THE END: CUT NEARLY 7 YEARS',float(sm(n(10.2),n(10.5),t)*(1-sm(S['fix'],S['fix']+.2,t))),t)
    if k=='hook':
        np_=int(np.interp(t,[0,n(1.5)],[37,60])); f=float(np.clip(t/n(5.0),0,1))
        if t<n(5.9): hud2(im,t,-1,n(5.95),'PAYMENTS MADE',str(np_),'PAID SO FAR',usd(PAY*min(60,np_)),CREAM,GOLD_)
        else: hud2(im,t,n(5.9),nx,'PAID','$130,457','OFF THE LOAN','$18,113' if t>n(6.3) else '...',GOLD_,PNK,1.,1.+.1*pop(t,n(6.3)))
        if t>n(8.6): pill(im,'5.7% OF THE LOAN (DOWN PAYMENT NOT COUNTED)',500,505,float(sm(n(8.6),n(8.8),t)))
    elif k=='ext': pill(im,'60 PAYMENTS MADE. 0 MISSED.',500,345,float(sm(S[k],S[k]+.25,t)))
    elif k=='kit': bub(im,t,n(15.0),nx,(('LOAN OFFICER',30,(90,100,110)),("The bank's!",70,(20,26,56))),700,640,(90,100,110),460)
    elif k=='bed': bub(im,t,n(16.8),nx,(('LOAN OFFICER',30,(90,100,110)),("Also the bank's.",62,(20,26,56))),560,560,(90,100,110),540)
    elif k=='bath':
        bub(im,t,n(18.75)+.15,n(19.0)+.05,(('JAKE',30,(176,28,30)),("So... the toilet's mine?",50,(20,26,56))),520,560,(176,28,30),620)
        bub(im,t,n(19.02),nx,(('LOAN OFFICER',30,(90,100,110)),("Enjoy it.",70,(20,26,56))),430,560,(90,100,110),420)
        if t>n(18.4): pill(im,'THE ONLY PART THAT IS THEIRS',500,345,float(sm(n(18.4),n(18.6),t)*(1-sm(n(18.75),n(18.9),t))))
    elif k=='why':
        if t<n(22.7): hud1(im,t,S['why']+.1,n(22.8),'30-YEAR FIXED, 7.21% (FREDDIE MAC AVG, 12/24/26)','$320,000 LOAN',GOLD_)
        elif t<n(26.1): hud1(im,t,n(22.8),n(26.2),'FIRST MONTHLY PAYMENT',usd(2174*float(np.clip((t-n(22.95))/(n(25.3)-n(22.95)),0,1))),GOLD_)
        else: hud2(im,t,n(26.1),nx,'INTEREST',usd(1922.67*float(np.clip((t-n(26.3))/(n(28.6)-n(26.3)),0,1))),'TO THE LOAN','$252' if t>n(30.8) else usd(251.62*float(np.clip((t-n(29.8))/(n(31.0)-n(29.8)),0,1))),PNK,GRN)
        if n(23.2)<t<n(26.0): pill(im,'1 COIN = $100',500,505,float(sm(n(23.2),n(23.4),t)*(1-sm(n(25.8),n(26.0),t))))
    elif k=='owe':
        hud2(im,t,S[k],nx,'STILL OWED','$320,000','YEAR 1 INTEREST','88%' if t>n(34.8) else '...',CREAM,PNK)
        if t>n(35.5): pill(im,'MOST OF EACH PAYMENT IS INTEREST UNTIL YEAR 21',500,505,float(sm(n(35.5),n(35.7),t)))
    elif k=='fix':
        if t<n(41.0): hud1(im,t,n(36.4),n(41.0),'EVERY MONTH, FROM PAYMENT 1','+$200 TO PRINCIPAL',GRN)
        c_=float(sm(n(37.3),n(37.6),t)*(1-sm(n(40.7),n(41.0),t)))
        if c_>0: comp(im,check('p200','$200.00','PRINCIPAL ONLY'),500,760,c_,.6+.4*pop(t,n(37.3)),-.04)
        else: hud2(im,t,n(41.0),nx,'PAID OFF EARLY BY','6 YRS 10 MOS','INTEREST SAVED','$124,955' if t>n(44.4) else usd(124955*float(np.clip((t-n(42.8))/(n(44.4)-n(42.8)),0,1))),GRN,GOLD_,.92,.92)
        if n(43.4)<t: pill(im,'1 COIN = $5,000',500,505,float(sm(n(43.4),n(43.6),t)))
        elif n(37.0)<t<n(41.0): pill(im,'1 BLOCK = 1 YEAR OF PAYMENTS',500,1240,float(sm(n(37.0),n(37.2),t)*(1-sm(n(40.8),n(41.0),t))))
    elif k=='stmt': pill(im,'CHECK YOUR LOAN FOR PREPAYMENT TERMS FIRST',500,330,float(sm(n(47.0),n(47.2),t)))
    if k=='end' or t>=S['end']: endcard(im,t,S['end'],'Example: $320,000, 30-yr fixed at 7.21% (Freddie Mac avg, 12/24/26).','Principal + interest only. Taxes, insurance, PMI|and down payment not counted. Ask your servicer.')
    return im
def frame(t,res=(1080,1920),ss=2,lang='en',ui=True):
    im=scene(t,res,ss)
    if ui: im=captions(overlay(im,t,lang),t,CAPS[lang])
    return im
if __name__=='__main__': main(frame)
