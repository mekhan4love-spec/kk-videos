from kit import *
n=lambda s:T('n',s); r=lambda s:T('r',s); k_=lambda s:T('k',s)
S=dict(hook=0.,arre=n(0)-.06,open=n(6.36)-.08,map=n(12.39)-.10,rate=n(23.12)-.10,lever=n(27.54)-.08,plus=n(35.55)-.08,age=n(40.2)-.10,kahan=r(6.11)-.12,aage=k_(13.50)-.02,late=n(44.15)-.08,hisab=n(46.65)-.10,rbi=n(59.86)-.10,msg=n(67.94)-.10,yaar=k_(16.85)-.06,cta=n(73.24)-.12,khis=n(77.5)-.08,end=END+.10)
name,_=runner(S)
CAPS=dict(en=mkcaps([
 ('k',8.93,10.3,"Congratulations!"),('k',10.35,12.6,"Your EMI... *did NOT*|*go up!*"),('r',3.77,4.75,"Thank you, sir!"),
 ('n',0,1.7,"Hey, *don't thank him.*"),('n',1.99,3.75,"That message just added"),('n',3.89,5.65,"*₹15 lakh* to your loan."),('n',6.36,7.75,"And the way to stop it"),('n',8.04,9.65,"is a *one-line message.*"),('n',10.0,11.3,"I'll show you *at the end.*"),
 ('n',12.39,14.0,"A home loan|of *₹50 lakh.*"),('n',14.32,15.1,"20 years."),('n',15.41,17.6,"That's *240 EMIs.*"),('n',17.89,20.0,"Think of every stone|as *one EMI.*"),('n',20.3,22.15,"And at the end,|*your home.*"),
 ('n',23.12,26.9,"Then in 2 months, RBI raised|its rate by *0.75%.*"),('n',27.54,29.3,"Your EMI should've|gone up."),('n',29.55,31.95,"But the bank *didn't even*|*touch your EMI.*"),('n',32.2,34.9,"It quietly pushed|*your HOUSE back.*"),
 ('n',35.55,37.05,"Not 1. Not 10."),('n',37.38,39.55,"*39 EMIs* further away."),('n',40.2,41.95,"You took the loan|at *40.*"),('n',42.2,43.75,"It should've ended|at *60.*"),('r',6.11,8.5,"Hey... where did|my house go?!"),('k',13.52,15.8,"Just a little further, uncle!"),('n',44.15,46.02,"Now it ends|at *63.*"),
 ('n',46.65,47.5,"Simple maths."),('n',47.95,51.05,"Raise the EMI: only|*₹2,300 more* a month."),('n',51.3,53.6,"*₹5.5 lakh*|over 20 years."),('n',54.08,56.2,"Add years instead?|*₹15 lakh.*"),('n',56.47,58.1,"So the price of|staying silent:"),('n',58.25,59.25,"*₹10 lakh.*"),
 ('n',59.86,60.9,"Now listen carefully."),('n',61.2,62.5,"RBI's rule says:"),('n',62.7,64.55,"higher EMI, or more years,"),('n',64.86,67.35,"*the choice is YOURS.*|Not the bank's."),('n',67.94,69.65,"Just write this|to your bank:"),('n',69.96,71.45,"*“Keep my tenure the same.*"),('n',71.76,72.65,"*Increase my EMI.”*"),
 ('k',16.85,19.2,"Oh no! WHO told|him this?!"),('n',73.24,75.0,"Open your *loan statement*|right now."),('n',75.15,77.2,"Count how many EMIs|are left."),('n',77.5,79.55,"Know someone with a home loan?|*Send this.*"),('n',79.78,82.3,"Maybe their house is|*sliding away too.*")]))
G=-.15
# --- the way home: 240 stones, one for every EMI, then 39 more
def _way(N=300,p=.42):
    u=np.linspace(0,1,6000); A=7.2*np.minimum(1,np.minimum(u/.06,1))*(1-sm(.74,.90,u)); z=37-39*u; x=8+A*np.sin(2*np.pi*u*3.35+.2)
    L=np.concatenate([[0],np.cumsum(np.hypot(np.diff(x),np.diff(z)))]); k=239*p/L[-1]; 
    for _ in range(40): # stretch the swing until exactly 240 stones fit
        k=239*p/L[-1]; A=A*k**1.4; x=8+A*np.sin(2*np.pi*u*3.35+.2); L=np.concatenate([[0],np.cumsum(np.hypot(np.diff(x),np.diff(z)))])
    s=np.arange(240)*L[-1]/239; P_=np.stack([np.interp(s,L,x),np.interp(s,L,z)],1); e=P_[-1]; return np.vstack([P_,[[e[0],e[1]-p*(i+1)] for i in range(N-240)]])
WAY=_way()
def stones(m,N,paid=0,pops=None,red=240,lift=None):
    for i in range(int(np.ceil(N))):
        g=1. if pops is None else pops(i)
        if g<=0: continue
        big_=(i+1)%12==0; own=REAL if (i<paid or i>=red) else INK; c=(.85,.05,.04) if i>=red else ((1.,.62,.12) if big_ else (.20,.62,.42)); y=0 if lift is None else lift(i); m.own=own; m.cyl(ID,(WAY[i][0],G+y,WAY[i][1]),(.34 if big_ else .23)*g,(.24 if big_ else .15)*g+.01,c,1,14)
    m.own=PX
def home(m,N,s=.62,own=REAL,dy=0.,yaw=0.): i=min(N,299)-1; a=int(i);b=min(a+1,299); f=i-a; p=lerp(WAY[a],WAY[b],f); cottage(m,TM(Ry(yaw),(p[0],G+dy,p[1]-2.7)),own,0.,s); return p
def lever(m,x,z,a,lab_,own=INK,col=(.8,.05,.05),s=1.):
    o=m.own;m.own=own; M=TM(p=(x,G,z))@np.diag([s,s,s,1.]); m.rbox(M,(0,.75,0),(1.35,.78,.75),.10,(.45,.45,.45),1); H=M@TM(Rz(-a),(0,1.45,0)); m.tube(H,[(0,0,0),(0,1.9,0)],.10,(.6,.6,.6),6 if own==REAL else 1,0,12); m.own=REAL; m.ell(H,(0,2.1,0),(.32,.32,.32),col,2); m.own=o
    return H@np.array([0,2.0,0.,1.]), (sign('lv'+lab_,[(lab_,150 if len(lab_)<5 else 120,(20,26,56),110)],520,220,(250,242,222),1.,26),M@TM(p=(0,.75,.77)),1.05,.44)
def confetti(m,t,a,N=60,c0=(8,3,16)):
    rg=np.random.default_rng(2)
    for i in range(N):
        v=rg.normal(size=3)*[2.6,1.5,1.2]+[0,7.5,1.5]; g=t-a-.012*(i%7); c=((.9,.1,.2),(1,.7,.05),(.05,.45,.8),(.1,.6,.2))[i%4]
        if g<=0: continue
        k=(1-np.exp(-g*1.5))/1.5; p=np.array(c0)+v*k*1.25+[0,-2.0*g*g*.55-0*g,0]
        if p[1]<G: continue
        m.own=REAL; m.box(TM(Rx(t*7+i)@Ry(t*5+i*2),p),(0,0,0),(.10,.015,.065),c,1); m.own=PX
def scene(t,res,ss):
    k=name(t); A=dict(res=res,ss=ss); u=t-S[k]; m=bare(); D=[]
    if k=='hook':
        sl=float(smoother(k_(10.4),r(4.7),t)); zh=8.5-15*sl; 
        for i in range(24):
            z=19.0-i*1.45
            if z>zh+3.2: m.own=INK if i>5 else REAL; m.rbox(ID,(8.,G+.06,z),(.85,.09,.55),.06,(.75,.68,.50) if i<=5 else (.6,.6,.6),0,3)
        m.own=PX; cottage(m,TM(p=(8,G+.03*abs(np.sin(t*40))*(0<sl<1),zh)))
        for q in range(8): # dust under the walls while it moves
            if 0<sl<1: g=(t*2.2+q*.31)%1; m.own=INK; m.ell(ID,(8+(-1)**q*(2.6+.9*g),G+.25+.5*g,zh+2.2+.4*q*.3+g),(.34*g,.30*g,.30*g),(.8,.8,.8),0,0,10,8); m.own=PX
        ar=float(sm(.0,.3,t+.3)); lk=float(sm(k_(11.4),k_(11.8),t)*(1-sm(k_(12.3),k_(12.6),t)))
        J=P(m,'babu',10.7,18.4,-.42,t,.2,maw=.8*mo('k',t),shR=1.0+.25*np.sin(t*5),elR=.7,openR=1,abdR=1.1*ar,shL=-.75,elL=1.1,abdL=.1,twL=.5,brow=.5,lid=1.-.45*lk,hy=.15-.0*lk,lookx=-.5+1.4*lk,smile=1.)
        th=float(sm(r(3.7),r(3.9),t)); P(m,'raju',5.3,18.6,.62,t,.5,smile=1.,mopen=max(mo('r',t)*1.5,.5*(1-th)*(t<2)),lid=.12 if th>.5 else 1.,shR=1.1+.35*th,shL=1.1+.35*th,elR=1.5,elL=1.5,twR=.55,twL=-.55,lean=.30*th,hx=.12*th,y=G+.35*abs(np.sin(t*7))*(1-th)*(t<3.6))
        confetti(m,t,-.25,70,(8,4.2,17.5)); confetti(m,t,k_(10.35),40,(8,4.2,17.5))
        s=smoother(-.3,5.2,t); return bigd(t,lerp((8,5.6,43),(8,6.6,41.),s)+shake(t),lerp((8,3.0,15),(8,3.1,14),s),30,m,0,smc=(8,1,14),smr=11,**A)
    if k=='arre':
        zh=-6.5; cottage(m,TM(p=(8,G,zh)))
        a=float(sm(0,.24,u)); C_(m,lerp(15,10.6,a),19.0,-.35,t,s=2.9,shR=lerp(.4,1.6,1-float(sm(n(1.6),n(1.9),t))),openR=1,elR=.3,abdR=.5,brow=.8,shL=.5,elL=.8,openL=1,browa=-.5)
        cn=[n(3.6)+i*.085 for i in range(15)]; ld=sum(t>=c+.2 for c in cn); hit=sum(np.exp(-((t-c-.22)/.05)**2) for c in cn); w=ld/15; sway=.07*np.sin(t*3.6)*w
        B=TM(Rz(sway),(5.4,G,18.4)); J=person(m,B@TM(Ry(.25))@np.diag([S0,S0,S0,1.]),idle(t,.5,smile=.6-1.6*w,browa=w,brow=.4*w,mopen=.9*w,lid=1.+.25*w,shR=.3+2.4*w,shL=.3+2.4*w,elR=.5,elL=.5,openR=1,openL=1,abdR=.3,abdL=.3,hipR=.35*w,hipL=.35*w,kneeR=.7*w,kneeL=.7*w,bob=-.055*w-.03*min(hit,1),splayR=.12*w,splayL=.12*w),'raju')
        for i,c in enumerate(cn):
            g=float(np.clip((t-c)/.22,0,1))
            if g>0: m.own=INK; m.cyl(B@TM(Ry(i),(.06*np.sin(i*2.2),4.02-.35*w+i*.21+6*(1-g*g),.05)),(0,0,0),.85,.195,(.70,.68,.62),1,30); m.own=PX
        s=smoother(-.3,4.8,u); return bigd(t,lerp((8,6.2,45),(7.9,7.0,46.),s)+shake(t)+[0,.05*min(hit,1),0],lerp((8,3.0,16),(7.6,3.5,16),s),30,m,0,smc=(8,1,17),smr=9,**A)
    if k=='open':
        cottage(m,TM(p=(8,G,-6.5))); f=float(sm(n(8.0),n(8.4),t)); j=.05*np.sin(t*26)*float(sm(n(9.7),n(9.9),t)*(1-sm(n(10.6),n(10.9),t))); M=TM(Rz(-.06+j)@Rx(-.05),(8.0,4.6+.08*np.sin(t*2.5)-6*(1-float(sm(.0,.3,u))),17.0)); m.own=REAL; m.rbox(M,(0,0,0),(2.9,1.75,.10),.06,(.86,.72,.45),0)
        for a_,b_ in (((-2.85,1.7),(0,-.15)),((2.85,1.7),(0,-.15))): m.tube(M,[(a_[0],a_[1],.11),(b_[0],b_[1],.13)],.05,(.60,.44,.22),0,0,8)
        m.cyl(M@TM(Rx(np.pi/2),(0,-.15,.06)),(0,0,0),.62,.16,(.72,.03,.04),1,30); m.own=PX
        C_(m,5.2,19.6,.25,t,s=2.1,shL=2.2,abdL=.5,elL=.2,openL=1,shR=.4); P(m,'raju',11.4,18.9,-.35,t,.5,smile=.3,browa=.4,hx=-.25,shR=.5,shL=.4,elR=.8,lid=1.15,s=2.2)
        s=smoother(-.3,4.,u); return bigd(t,lerp((8,6.0,47),(8,5.6,45.),s)+shake(t),(8,3.0,16.5),30,m,0,D=[(sign('one',[('?',330,(255,214,90),150)],300,300),M@TM(p=(0,-.15,.235)),.52,.52)],smc=(8,1,17),smr=9,**A)
    if k=='map':
        ct=n(15.5); g0=n(12.5); f=lambda i: pop(t,g0+(n(17.3)-g0)*(i/240)**.9,.22); stones(m,240,0,f); hm=n(20.3); dy=9*(1-float(sm(hm-.05,hm+.25,t)))**2 if t>hm-.06 else 0
        near=float(smoother(n(17.7),n(18.6),t)*(1-smoother(n(19.9),n(20.9),t))); fin=float(smoother(n(20.0),n(21.2),t))
        home(m,240,.80,INK if t<hm-.06 else REAL,dy) if t>hm-.06 else 0
        x,z=WAY[4]; hp=0; C_(m,WAY[3][0]+1.6,WAY[3][1]+.9,-.2,t,s=1.55,shR=.5+.9*near,ptR=near>.4,elR=.4,abdR=.4); P(m,'raju',WAY[2][0]-1.6,WAY[2][1]+.6,2.6*fin+.3*(1-fin),t,.5,s=1.55,smile=.7,hx=-.1)
        s=smoother(-.3,8.,u); c0,g0_=lerp((8,33,66),(8,36,63),s),np.array((8,0,16.5)); c1,g1=np.array((WAY[4][0]+1.0,5.2,WAY[4][1]+15)),np.array((WAY[4][0]+.5,.2,WAY[4][1]-2.)); c2,g2=np.array((8,17,41)),np.array((8,.5,6.)); cam=lerp(lerp(c0,c1,near),c2,fin*(1-near)); tg=lerp(lerp(g0_,g1,near),g2,fin*(1-near)); return bigd(t,cam+shake(t),tg,33,m,0,smc=lerp((8,0,15),(8,0,10),fin) if near<.3 else (WAY[4][0],0,WAY[4][1]-3),smr=float(lerp(27,9,near)),Tpx=8,**A)
    if k in('rate','lever','rbi'):
        R_=k=='rbi'; ch=n(64.86) if R_ else 0; own_=float(sm(ch-.1,ch+.4,t)) if R_ else 0.
        pull=float(smoother(n(32.6),n(33.9),t)) if k=='lever' else (1.-own_*1. if R_ else 0.); 
        zh=6.-17*pull; 
        for i in range(30):
            z=18.-i*1.45
            if z>zh+2.6 and z<13: m.own=REAL if i<8 else INK; m.rbox(ID,(8.,G+.06,z),(.75,.09,.5),.06,(.75,.68,.50),0,3); m.own=PX
        cottage(m,TM(p=(8,G+.03*abs(np.sin(t*40))*(0<pull<1),zh)),REAL,0,.95)
        aE=.55*(-1) if not R_ else -.55+1.1*float(sm(n(62.7),n(63.0),t)*(1-sm(n(63.3),n(63.6),t)))*0+1.1*float(sm(n(66.5),n(66.9),t)); aY=-.55+1.1*pull
        hE,d1=lever(m,4.9,16.2,aE,'EMI',REAL if R_ else INK,(.05,.50,.15)); hY,d2=lever(m,11.1,16.2,aY,'YEARS',REAL if R_ else INK); D+=[d1,d2]
        if k=='rate':
            a=S['rate']+.1; yb=6.6+5*(1-float(sm(a,a+.35,t)))**2; M=TM(p=(8,yb,14.)); m.own=INK; m.rbox(M,(0,0,-.1),(2.5,1.35,.12),.08,(.2,.2,.2),1); m.tube(ID,[(6.2,yb+1.3,14),(6.2,16,14)],.05,(.3,.3,.3),1); m.tube(ID,[(9.8,yb+1.3,14),(9.8,16,14)],.05,(.3,.3,.3),1); m.own=PX
            v='5.25%' if t<n(24.4) else '5.50%' if t<n(25.6) else '6.00%'; D.append((sign('rp'+v,[('RBI REPO RATE',62,(255,240,205),70),(v,190,(255,120,100) if v!='5.25%' else (120,230,170),225)],760,390),M@TM(p=(0,0,.04)),2.35,1.2))
            P(m,'babu',8.0,17.6,0,t,.2,hx=-.25,shR=.4,elR=2.1,abdR=.2,lid=1.1,smile=.6); P(m,'raju',3.4,19.4,.5,t,.5,hx=-.22,browa=.8,smile=-.4,s=2.2)
            s=smoother(-.3,3.6,u); return bigd(t,lerp((8,6.4,53),(8,6.2,50.5),s)+shake(t),(8,2.5,15),30,m,0,D=D,smc=(8,1,14),smr=10,**A)
        if k=='lever':
            no=float(sm(n(27.6),n(28.0),t)*(1-sm(n(29.4),n(29.7),t))); off=float(sm(n(29.6),n(30.),t)*(1-sm(n(31.6),n(32.0),t))); tip=float(sm(n(31.9),n(32.5),t)); x=lerp(6.9,9.6,tip); gr=float(sm(n(32.3),n(32.6),t)); mv=float(np.sin(np.pi*tip)); q=dict(shR=1.1*no+1.9*off+.3,abdR=.35*no+.5*off,elR=.35+.6*off,openR=off>.3,shL=.3+1.9*off+1.45*gr-.5*gr*pull,abdL=.5*off+.25*gr,elL=.4+.6*off,openL=off>.3,lid=1.-.45*tip,brow=.5*off,lookx=-.8*tip*(1-pull),smile=.9,hz=.05*np.sin(t*2),hy=-.25*tip+.5*pull,bob=.05*abs(np.sin(tip*14))*mv)
            P(m,'babu',x,17.6-.2*tip,-.25*(1-tip)+.55*gr,t,.2,**q); P(m,'raju',3.2,19.6,.35,t,.5,s=2.2,smile=.9,lid=blink(t),hx=.05,shR=1.5,elR=1.2,openR=0)
            e=float(smoother(n(32.0),n(33.8),t)); s=smoother(-.3,7.,u); return bigd(t,lerp(lerp((8,6.2,51),(8,6.0,49.5),s),(8,8.0,48.5),e)+shake(t),lerp((8,1.3,15),(8,1.1,13),e),30,m,0,D=D,smc=lerp((8,1,14),(8,1,10),e),smr=float(lerp(10,14,e)),**A)
        pushd=float(sm(n(65.0),n(65.5),t)); P(m,'raju',lerp(3.0,6.7,float(sm(n(64.6),n(65.1),t))),17.9,-.3*float(sm(n(66.2),n(66.6),t)),t,.5,smile=.2+.8*pushd,browa=.4*(1-pushd),brow=.4,shR=.3+1.35*float(sm(n(66.3),n(66.6),t)),abdR=.3*float(sm(n(66.3),n(66.6),t)),elR=.35,shL=.4+1.0*pushd*(1-float(sm(n(66.0),n(66.4),t))),elL=.3,openL=1,abdL=.5*pushd)
        P(m,'babu',lerp(8.0,10.9,pushd),18.3+.8*pushd,-.2-.3*pushd,t,.2,smile=.6-1.5*pushd,browa=pushd,lid=1.+.2*pushd,maw=.6*float(np.exp(-((t-n(65.4))/.35)**2)),shR=.5+.9*pushd,shL=.5+.9*pushd,elR=1.6,elL=1.6,twR=.5,twL=-.5,openR=pushd>.4,openL=pushd>.4,lean=-.12*pushd)
        C_(m,3.6 if 0 else 1.0,20,.5,t,s=.01) if 0 else 0
        s=smoother(-.3,6.6,u); return bigd(t,lerp((8,7.4,53),(8,6.2,50),s)+shake(t),(8,1.4,14),30,m,0,D=D,smc=(8,1,13),smr=12,**A)
    if k=='plus':
        c=lambda q:float(np.interp(q,[n(35.6),n(35.9),n(36.4),n(36.9),n(37.4),n(39.2)],[0,1,1,10,10,39])); N=240+c(t); stones(m,N,0,lambda i:1. if i<240 else pop(N,i,1.0)); p=home(m,N,.80,dy=.05*abs(np.sin(t*40))*(t<n(39.2)))
        f=WAY[min(int(N)-1,298)]; own=INK; q=walk(t*13,.45,.3); q.update(shR=1.5,shL=1.5,elR=.1,elL=.1,openR=1,openL=1,lean=.38,hx=-.2,smile=.6,maw=.25); person(m,put_(p[0]+.2,p[1]+.55,np.pi-.05,G,1.45),q,'babu')
        e=float(smoother(0,3.2,u)); P(m,'raju',8+2.7,WAY[239][1]+3.4,2.7,t,.5,s=1.45,shR=1.4*e,shL=1.4*e,elR=.3,elL=.3,openR=1,openL=1); return bigd(t,lerp((8,13.5,25),(8,18.5,29.),e)+shake(t),lerp((8,.4,-4.2),(8,.2,-10.6),e),33,m,0,smc=(8,0,-6),smr=16,**A)
    if k in('age','kahan','aage','late'):
        a0=S['age']; run=float(np.interp(t,[a0,n(43.75)],[0,1])); X=lerp(-16,6.3,run); gone=float(smoother(n(43.45),n(44.0)+.35,t)); far=float(smoother(S['aage']+1.0,S['late']+.4,t)); hx=10.6+7.5*gone+6*far
        for i in range(-14,24):
            x=i*1.45; m.own=REAL if x<X+.5 else INK
            if x>8.2 and gone<.05: continue
            if x>hx-3: continue
            m.rbox(ID,(x,G+.06,16),(.55,.09,.85),.06,(.20,.62,.42) if x<9 else (.85,.05,.04),0,3)
        m.own=PX; cottage(m,TM(Ry(-.75),(hx,G,14.0)),REAL,0,.98)
        old=t>n(42.0); wk=t<n(43.75)
        if k=='age': q=walk((t-a0)*13,.5,.15); q.update(smile=.8,lid=blink(t),shR=.4+.6*np.sin(t*9)*.5) ; rch=float(sm(n(43.1),n(43.5),t)); q.update(shR=lerp(q['shR'],1.6,rch),elR=.2,openR=rch>.3); q.update(lean=.05+.22*float(sm(n(41.8),n(42.4),t)))
        else:
            tn=float(sm(S['kahan'],S['kahan']+.35,t)); q=idle(t,.5,browa=1.,brow=.6,smile=-.8,lid=1.2*blink(t),mopen=max(mo('r',t)*1.6,.3),shR=.5+.7*tn,shL=.5+.7*tn,elR=.9,elL=.9,abdR=.5,abdL=.5,openR=1,openL=1,twR=-.6,twL=.6,lean=.14)
        person(m,put_(X,16.,np.pi/2 if k=='age' else lerp(np.pi/2,.25,float(sm(S['kahan'],S['kahan']+.35,t))),G+.12,S0),q,'rajuo' if old else 'raju')
        if k in('aage','late'): a=float(sm(S['aage']-.02,S['aage']+.25,t)); P(m,'babu',lerp(15.5,10.2,a),18.0,-.35+.5*float(sm(k_(14.2),k_(14.5),t)),t,.2,maw=.8*mo('k',t),shL=1.5,abdL=.9,elL=.1+.15*np.sin(t*9),openL=0,smile=1.,lid=.75,shR=.4,elR=1.7,hy=.1)
        if k=='late': C_(m,2.9,18.6,.3,t,s=2.2,shL=.5,abdL=.7,openL=1)
        fx_=lerp(X+2.6,7.6,float(sm(.75,1.,run))) if k=='age' else 7.6; e=float(smoother(S['kahan']-.1,S['kahan']+.5,t)*(1-smoother(S['aage']-.2,S['aage']+.4,t))); w=float(smoother(S['aage'],S['aage']+.6,t)); return bigd(t,lerp(lerp((fx_,5.6,43.),(6.8,4.8,33.5),e),(7.0,6.0,46),w)+shake(t),lerp(lerp((fx_,2.8,15),(6.6,3.0,15.5),e),(7.0,2.8,15),w),30,m,0,smc=(fx_,1,15),smr=11,**A)
    if k=='hisab':
        h=.255; nA=11*float(sm(n(51.2),n(52.2),t)); nB=31*float(sm(n(54.9),n(56.1),t)); a,b=4.9,10.6
        for nn,x,ow in ((nA,a,REAL),(nB,b,INK)):
            for i in range(int(np.ceil(nn))): f=min(1,nn-i); stackc(m,x,G+i*h+1.6*(1-f),12,1,1.25,h,ow)
        gp=float(sm(n(58.2),n(58.5),t))
        if gp>0: # the part that silence costs
            m.own=REAL
            for y in (G+11*h,G+31*h): m.box(ID,(7.75,y,13.35),(1.6*gp,.05,.05),(.85,.04,.04),3)
            m.box(ID,(7.75,G+21*h,13.35),(.05,10*h*gp,.05),(.85,.04,.04),3); m.own=PX
        w1=float(sm(n(47.8),n(48.1),t)*(1-sm(n(53.7),n(54.0),t))); w2=float(sm(n(54.0),n(54.3),t)); C_(m,7.75,16.6,0,t,s=2.0,shR=.4+1.3*w1,ptR=w1>.3,elR=.3,abdR=.3+.5*w1,shL=.4+1.3*w2,ptL=w2>.3,elL=.3,abdL=.3+.5*w2,brow=.5*w2)
        if t<n(51.2): # one month: 39 and a half thousand-rupee coins, or 41.8. the difference is this thin
            q=.122; bye=float(sm(n(50.95),n(51.2),t))
            for x,nn,t0 in ((a,39.52,S['hisab']+.05),(b,39.52,S['hisab']+.35)):
                for i in range(40):
                    f=float(np.clip((t-t0-i*.016)/.22,0,1))
                    if f>0 and i<nn: stackc(m,x,G+i*q+5*(1-f*f)-9*bye,12,1,1.1,q)
            for i in range(3):
                f=float(np.clip((t-n(49.45)-.16*i)/.26,0,1))
                if f>0: m.own=REAL; m.cyl(TM(p=(b+.05*i,G+40*q+i*q+6*(1-f*f)-9*bye,12)),(0,0,0),1.1,q*.93*(1 if i<2 else .4),(.85,.08,.05),1,30); m.own=PX
        s=smoother(-.3,10.,u); e=float(smoother(n(54.6),n(56.),t)); return bigd(t,lerp((7.7,5.4,45),(7.7,6.4,51),e)+shake(t),lerp((7.7,1.5,13),(7.7,2.7,13),e),30,m,0,smc=(8,1,13),smr=9,**A)
    if k=='msg':
        cottage(m,TM(p=(11.5,G,-9))); a=float(sm(0,.3,u)); M=TM(Rz(.03*np.sin(t*1.6))@Ry(.10),(8.2,3.55-9*(1-a),15.5)); m.own=REAL; m.rbox(M,(0,0,0),(2.25,3.55,.16),.30,(.03,.03,.04),2); m.own=PX
        l1=int(np.clip((t-n(69.96))/(n(71.35)-n(69.96)),0,1)*24+.5); l2=int(np.clip((t-n(71.76))/(n(72.55)-n(71.76)),0,1)*17+.5); snt=t>n(72.6)+.12
        kk=('ph',l1,l2,snt)
        if kk not in FL:
            L=ov.Lay(620,1000); L.put(ov.rr(1000,620,44),0,0,(236,229,216)); L.put(ov.rr(120,620,30),0,0,(8,94,84)); q=ov.mask('MY BANK','m',50); L.put(q,60,60-q.shape[0]/2,(255,255,255))
            if l1: 
                L.put(ov.rr(430,560,30),30,230,(220,248,198))
                for i,(tx,z,y) in enumerate((('Keep my tenure'[:l1],64,300),('the same.'[:max(0,l1-15)],64,375),('Increase'[:l2],64,480),('my EMI.'[:max(0,l2-9)],64,555))): 
                    if tx.strip(): q=ov.mask(tx,'m',z); L.put(q,62,y-q.shape[0]/2,(16,30,40))
                if snt: q=ov.mask('SENT','m',34); L.put(q,450,625-q.shape[0]/2,(20,120,200))
            FL[kk]=L
        D=[(FL[kk],M@TM(p=(0,0,.165)),2.03,3.28)]
        P(m,'raju',4.7,18.4,.45,t,.5,smile=.8,shR=1.5,elR=.4+.25*abs(np.sin(t*16))*(t<n(72.6)),shL=.4,s=2.0,hx=-.15); C_(m,11.3,18.6,-.3,t,s=1.7,shR=1.4,abdR=.6,elR=.2,openR=1)
        s=smoother(-.3,4.,u); return bigd(t,lerp((8,5.0,47),(8,4.8,44.),s)+shake(t,.02),(8,2.4,15.5),30,m,0,D=D,smc=(8,1,16),smr=8,**A)
    if k=='yaar':
        g=float(smoother(.15,2.35,u)); zh=-11+17.5*g; j=.03*abs(np.sin(t*40))*(0<g<1)
        for i in range(24):
            z=20-i*1.45
            if z>zh+3: m.own=REAL; m.rbox(ID,(8.,G+.06,z),(.85,.09,.55),.06,(.20,.62,.42),0,3); m.own=PX
        cottage(m,TM(p=(8,G+j,zh)),REAL,0,.95); q=walk(t*17,.5,.4); q.update(shR=1.5,shL=1.5,elR=.15,elL=.15,openR=1,openL=1,lean=.42,hx=-.35,maw=.2+.8*mo('k',t),browa=1.,brow=.3,lid=1.2); person(m,put_(8+3.6,zh+.9,-.55+.1*np.sin(t*9),G,2.5),q|dict(hy=.0),'babu')
        for i in range(8): gg=(t*1.8+i*.37)%1; m.own=REAL; an=i*.8-2.8; m.ell(ID,(11.6+(1.+gg)*np.sin(an),4.6+gg-1.5*gg*gg,zh+1.4),(.08,.12,.08),(.55,.8,1.),5,0,8,8); m.own=PX
        b=abs(np.sin(t*6)); P(m,'raju',4.2,17.5,.5,t,.5,y=G+.7*b*(g>.5),smile=1.,mopen=.7,abdR=2.2,abdL=2.2,openR=1,openL=1,elR=.2,elL=.2)
        s=smoother(-.3,2.7,u); return bigd(t,lerp((8,6.4,46),(8,5.8,44.),s)+shake(t),(8,2.0,12),31,m,0,smc=(8,1,10),smr=13,**A)
    if k=='cta':
        cottage(m,TM(p=(8,G,0)),REAL,0,.95); a=float(sm(0,.3,u)); ql=t>n(75.9); M=TM(Rz(-.03)@Rx(-.06),(8,4.1-8*(1-a),15)); m.own=REAL; m.rbox(M,(0,0,-.05),(2.7,3.2,.05),.04,(.90,.88,.80),0); m.own=PX
        sg=[('LOAN STATEMENT',70,(20,26,56),70),('EMIs PAID   . . . .',50,(80,84,100),210),('AMOUNT   . . . .',50,(80,84,100),300),('RATE   . . . .',50,(80,84,100),390),('EMIs LEFT',84,(176,28,30),540),('?',190,(176,28,30),690)]; D=[(sign('st'+str(ql),sg if ql else sg[:5],700,830),M@TM(p=(0,0,.01)),2.6,3.08)]
        C_(m,4.4,18.4,.3,t,s=2.1,shL=.5+1.1*ql,ptL=ql,elL=.2,abdL=.6); P(m,'raju',11.9,18.0,-.4,t,.5,browa=.7,lid=1.15,shR=.5+.6*ql,elR=1.4,s=2.1,hx=-.1); s=smoother(-.3,4.,u); return bigd(t,lerp((8,5.4,47.5),(8,5.2,45),s)+shake(t),(8,2.4,15),30,m,0,D=D,smc=(8,1,15),smr=9,**A)
    # a whole street of them, some already on the move
    sl=float(smoother(n(79.7),END+.6,t))
    if 'cot' not in FL: q=Mesh(); cottage(q,TM(p=(0,.5,0)),REAL,0,.8); FL['cot']=q.baked()
    Q=FL['cot']; v=Q.v[0]
    for j in range(4):
        for i in range(-1,4):
            mv=((i*3+j*5)%4!=0); p=np.array([8+(i-1)*6.2+(j%2)*3.1-3.1*0,G-.5+.04*abs(np.sin(t*40+i))*(0<sl<1)*mv,8-j*8.5-7*sl*mv],np.float32); M=Mesh(); M.v=[v+p]; M.n,M.uv,M.c,M.o,M.m,M.t,M.k=list(Q.n),list(Q.uv),list(Q.c),list(Q.o),list(Q.m),list(Q.t),Q.k; m.merge(M)
            if mv and sl>0:
                for w in range(int(7*sl/.9)+1): m.own=REAL; m.cyl(ID,(p[0],G,11.2-j*8.5-w*.9),.26,.12,(.85,.05,.04),1,14); m.own=PX
    hi=float(sm(n(78.8),n(79.1),t)); C_(m,8,20.5,0,t,s=2.9,shR=.6+1.2*hi,elR=.8-.6*hi,ptR=hi>.3,abdR=.35,shL=.4,abdL=.5,openL=1); P(m,'raju',11.9,19.0,-.2,t,.5,browa=.8,smile=-.2,shR=1.1,elR=1.6,s=2.2)
    s=smoother(-.4,END-S['khis']+1.5,u); return bigd(t,lerp((8,9.5,45),(8,14.5,48),s)+shake(t),lerp((8,2.2,12),(8,1.4,9),s),33,m,0,smc=(8,0,4),smr=18,**A)
def overlay(im,t,lang):
    k=name(t); u=t-S[k]; ks=list(S.values()); nx=min([b for b in ks if b>t]+[DUR+9])
    if n(10.6)<t<S['msg']: chip(im,'1-LINE MESSAGE: AT THE END',float(sm(n(10.6),n(10.9),t)*(1-sm(S['msg']-.2,S['msg'],t))),t)
    if k=='hook': bubble(im,(('YOUR BANK',34,(90,100,110)),('EMI not increased!',72,(16,110,70)),('Same EMI. Relax and enjoy.',38,(30,36,60))),500,395,max(t,.4) if t<.4 else t,0.,800,(16,110,70),S['arre'])
    elif k=='arre' and t>n(3.6): f=float(np.clip((t-n(3.7))/1.3,0,1)); hud1(im,t,n(3.6),nx,'ADDED TO YOUR LOAN','+'+inr(1500000*f),PNK,1.2)
    elif k=='map':
        if t<n(17.8): hud2(im,t,S[k]+.1,n(17.85),'HOME LOAN','₹50 LAKH','20 YEARS' if t>n(14.3) else '',f'{int(240*float(np.clip((t-n(12.5))/(n(17.3)-n(12.5)),0,1))**(1/.9))} EMIs',GOLD_,CREAM)
        elif t<n(20.1): pill(im,'1 STONE = 1 EMI',500,330,float(sm(n(18.),n(18.2),t)*(1-sm(n(19.9),n(20.1),t))))
        else: hud1(im,t,n(20.2),nx,'AFTER 240 EMIs','YOUR HOME',GRN,1.1)
    elif k=='plus': c=float(np.interp(t,[n(35.6),n(35.9),n(36.4),n(36.9),n(37.4),n(39.2)],[0,1,1,10,10,39])); hud2(im,t,S[k],nx,'EMIs TO GO',str(240+int(c)),'QUIETLY ADDED',f'+{int(c)}',CREAM,PNK,1.,1.05)
    elif k in('age','kahan'):
        ag=40+20*float(np.clip((t-n(41.2))/(n(43.4)-n(41.2)),0,1)); hud2(im,t,S['age'],S['aage'],'AGE',str(int(ag)),'EMIs PAID',f'{int((ag-40)*12)} of 240' if t<n(43.8) else '240 of 279',GOLD_,CREAM if t<n(43.8) else PNK)
    elif k=='aage': hud2(im,t,S[k]-1,nx+1,'AGE','60','EMIs PAID','240 of 279',GOLD_,PNK)
    elif k=='late': f=float(sm(n(45.2),n(45.7),t)); hud2(im,t,S[k]-1,nx,'LOAN ENDS AT',f'{60+3*f:.0f}','EMIs PAID','240 of 279',PNK if f>.9 else GOLD_,PNK)
    elif k=='hisab':
        if t<n(50.9): hud2(im,t,n(47.9),n(50.95),'EMI NOW','₹39,519','EMI RAISED' ,'₹41,822' if t>n(48.6) else '...',CREAM,GOLD_)
        else: hud2(im,t,n(50.95),nx,'RAISE THE EMI','+₹5.5 LAKH','ADD YEARS','+₹15.5 LAKH' if t>n(55.2) else '...',GRN,PNK,.92,.92)
        if t>n(58.2): stamp(im,[('₹10 LAKH',110),('the cost of staying silent',42)],480,560,t,n(58.2),-.05,w=700)
    elif k=='rbi':
        if t>n(61.2): hud1(im,t,n(61.2),nx,'RBI RULE FOR FLOATING-RATE HOME LOANS','EMI or YEARS?' if t<n(64.86) else 'YOU CHOOSE',GOLD_ if t<n(64.86) else GRN,pop(t,n(64.86),.25) if n(64.86)<t<n(64.86)+.3 else 1.)
    elif k=='msg': pill(im,'SCREENSHOT THIS',500,262,float(sm(n(70.2),n(70.5),t)))
    elif k=='yaar': bubble(im,(('SEND THIS TO YOUR BANK (SCREENSHOT)',34,(16,110,70)),('“Keep my tenure the same.',58,(20,26,56)),('Increase my EMI.”',58,(20,26,56))),500,335,t,S[k]-.5,830,(16,110,70),S['cta'])
    if k=='end': endcard(im,t,S['end'],'Example: ₹50 lakh, 20 years, rate 7.25% to 8%.','Bank rules and rates differ. Ask yours.')
    return im
def frame(t,res=(1080,1920),ss=2,lang='en',ui=True):
    im=scene(t,res,ss)
    if ui: im=captions(overlay(im,t,lang),t,CAPS[lang])
    return im
if __name__=='__main__': main(frame)
