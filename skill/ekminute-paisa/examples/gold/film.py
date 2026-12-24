from kit import *
n=lambda s:T('n',s); r=lambda s:T('r',s); k_=lambda s:T('k',s); m_=lambda s:T('m',s)
S=dict(hook=0.,msg=n(4.80)-.06,galti=r(0)-.10,open=n(9.75)-.12,tula=n(16.87)-.10,crash=n(23.48)-.08,same=n(27.26)-.06,tilt=n(32.3)-.06,rule=n(35.5)-.08,crore=n(46.45)-.10,teen=n(53.4)-.10,r1=n(57.3)-.08,r2=n(61.5)-.08,r3=n(67.0)-.08,late=n(75.25)-.06,babu=k_(3.80)-.06,maa=r(14.05)-.30,cta=n(79.76)-.15,end=END+.10)
name,_=runner(S)
CAPS=dict(en=mkcaps([
 ('n',0,2.0,"I pawned my mother's|*gold bangles.*"),('n',2.1,4.05,"Never missed|*a single payment.*"),('n',4.83,6.7,"Still, the bank|*sent this:*"),('n',7.0,9.0,"*Pay ₹49,000 more.*"),
 ('r',0,2.18,"Sir... what did I|do wrong?"),('k',0,2.54,"Not you, son...|*your gold did.*"),
 ('n',9.75,10.15,"*Wait.*"),('n',10.5,12.75,"At the end of this story|there is *one rule*"),('n',13.0,16.1,"that makes the bank *pay YOU*|*₹5,000 every day.*"),
 ('n',16.87,19.7,"In August, these bangles|were worth *₹3 lakh.*"),('n',20.0,22.9,"The bank gave a loan of|*₹2.4 lakh.*"),('n',23.48,25.35,"Then... *gold crashed.*"),('n',25.8,26.78,"*Down 25%.*"),
 ('n',27.26,29.0,"Same bangles.|Same weight."),('n',29.5,31.85,"But the price?|Only *₹2.25 lakh.*"),('n',32.3,34.95,"Now the loan is *too big*|and the gold *too small.*"),
 ('n',35.5,38.45,"RBI rule: on a|small gold loan,"),('n',38.7,42.9,"the loan can't go above|*85% of the gold's value.*"),('n',43.3,45.9,"That's why the bank|asked for *₹49,000.*"),
 ('n',46.45,48.75,"And this isn't just|one family's story."),('n',49.06,52.9,"*5.5 crore Indians*|have a gold loan right now."),('n',53.4,55.2,"Got this message?|*Don't panic.*"),('n',55.6,56.85,"Remember *3 things.*"),
 ('n',57.3,61.05,"*1.* No notice?|The bank *can't auction* it."),('n',61.5,63.3,"*2.* Even if it is auctioned,"),('n',63.5,66.6,"whatever is left after the loan|*belongs to you.*"),
 ('n',67.0,69.05,"And *3... THAT rule.*"),('n',69.4,70.65,"You repaid the full loan,"),('n',70.8,72.45,"but the bank, by|*its own mistake,*"),('n',72.5,74.9,"didn't return the gold|in *7 working days?*"),('n',75.25,77.85,"Then for every day of delay,|*₹5,000*"),('n',78.0,79.25,"*the bank pays you.*"),
 ('k',3.80,5.55,"₹5,000... EVERY DAY?!"),('k',5.6,7.6,"Take it! Take it!|Take it right now!"),('r',14.1,16.15,"Ma... your bangles."),('m',5.42,9.2,"I knew it... you'd|*bring them back.*"),
 ('n',79.76,81.95,"Know someone whose gold|is *in a bank?*"),('n',82.26,83.55,"*Send them this. Now.*")]))
G=-.15
def lockers(m,cols=4,rows=5,x0=3.4,op=None,z=7.6):
    k=('lk',cols,rows,x0,z)
    if k not in FL:
        q=Mesh()
        for j in range(rows):
            for i in range(cols):
                if (i,j)!=(cols//2,1): locker(q,x0+i*2.05,.85+j*1.68,z)
        FL[k]=q.baked()
    m.merge(FL[k]); locker(m,x0+cols//2*2.05,.85+1.68,z,op=op or 0.)
    return np.array([x0+cols//2*2.05,1.88,z-.55])
def desk(m,x=8.,z=12.6,w=3.3): counter(m,x,z,w,.85,2.0)
def cta_(t): return float(sm(n(79.76),n(80.2),t))
def scene(t,res,ss):
    k=name(t); A=dict(res=res,ss=ss); u=t-S[k]; m=bare()
    if k in('hook','msg'):
        g=n(1.45); sl=n(2.0)+.02; op=1.75*float(1-np.clip((t-sl)/.13,0,1)**2); L=lockers(m,op=op); desk(m)
        e=float(smoother(g,g+.42,t)); p0=np.array([7.6,2.1,12.9]);p1=L+[0,-.02,.25]; p=lerp(p0,p1,e)+[0,1.5*np.sin(np.pi*e),0]; s=lerp(1.0,.60,e)
        if t<sl+.2: 
            if e<.02: pair(m,p,.12*np.sin(t*2),1.,1.,1.0)
            else: flat(m,p,1.,1.,s) if e>.5 else pair(m,p,e*4,1.,1.,s)
        w=float(sm(g-.25,g,t)*(1-sm(g+.35,g+.7,t))); lean=float(1-sm(g-.2,g+.2,t))
        P(m,'babu',7.9+.0,10.35,.0+.9*w,t,.3,lean=.16*lean,shR=.6+.9*lean,shL=.6+.9*lean,elR=1.1-.5*lean,elL=1.1-.5*lean,openR=1,openL=1,smile=1.,lid=1.2,brow=.6,hx=.10*lean,twR=.5,twL=-.5)
        pay=[n(2.15)+i*.24 for i in range(4)]
        for i,a in enumerate(pay): 
            if t>a-.05: f=float(np.clip((t-a)/.22,0,1)); rcoin(m,(lerp(4.6,6.0,f)+i*.62*f,lerp(3.0,2.16,f)+1.0*np.sin(np.pi*f),14.3-1.5*f),i,8*(1-f),r=.29)
        sh=float(sm(n(5.0),n(5.25),t)); wk=float(sm(n(2.1),n(2.2),t)*(1-sm(n(3.6),n(4.0),t)))
        P(m,'raju',4.3,15.2,.75*(1-sh)+.10*sh,t,.5,browa=.7+.3*sh,smile=.2-1.0*sh,shR=.5+.5*wk*abs(np.sin(t*13)),elR=1.0,shL=.3+1.0*sh,elL=.4+1.35*sh,lid=1.+.25*sh,hx=.22*sh,mopen=.7*sh,lookx=.3*sh)
        P(m,'maa',2.6,14.2,.85,t,1.4,browa=.8,smile=-.2-.5*sh,shR=.75,elR=1.5,shL=.75,elL=1.5,hx=.06)
        if k=='msg': e2=float(smoother(S['msg'],S['msg']+.7,t)); q=.35*np.exp(-(t-n(5.0))*5)*np.sin((t-n(5.))*60) if t>n(5.) else 0.
        else: e2=q=0.
        s_=smoother(-.6,3.6,t); cam=lerp(lerp((8.6,5.2,25.),(7.4,6.2,38.5),smoother(.25,2.5,t)),(4.6,5.2,28.5),e2)+shake(t,.02)+[q*.3,q,0]; tg=lerp(lerp((7.7,3.0,12.6),(6.0,3.0,12.2),smoother(.25,2.5,t)),(4.4,3.55,14.5),e2)
        return bigd(t,cam,tg,33,m,0,smc=(6.4,1,12),smr=9,**A)
    if k=='galti':
        lockers(m,op=0); desk(m); f=1-.25*float(sm(k_(1.35),k_(2.2),t)); a=t>=k_(0)-.05; pt=float(sm(k_(.95),k_(1.3),t)); fl=k_(1.35)
        pair(m,(7.7,2.1,13.0),.1,.92,f,1.,.0); 
        for i in range(10): # what falls off is only paper
            g=(t-fl-.05*i)/.7
            if 0<g<1.6: m.own=INK; m.ell(TM(Rx(t*7+i)@Ry(t*5),(7.4+.18*i-.3,max(4.3-4.6*g*g+.6*g,2.15),13.3+.12*np.sin(i*3))),(0,0,0),(.10,.03,.07),(.5,.5,.5),1,0,8,6); m.own=PX
        P(m,'raju',4.7,15.0,.85,t,.5,browa=1.,brow=.4,smile=-.6,mopen=mo('r',t)*1.6,shR=.6+.2*np.sin(t*4),elR=1.0,openR=1,shL=.6,elL=1.0,openL=1,abdR=.35,abdL=.35,twR=-.7,twL=.7,hx=-.06)
        P(m,'babu',10.4,11.4,-.55-.15*pt,t,.2,maw=.8*mo('k',t),shR=.4+.75*pt,elR=.9-.5*pt,twR=.3,openR=0,shL=.4,elL=1.6,lid=.62,brow=.3,smile=.5,hy=.35*(1-pt),hx=.12*pt)
        e=float(smoother(k_(-.0)-.15,k_(.9),t)); s=smoother(-.3,4.8,u); return bigd(t,lerp(lerp((9.8,5.2,29.),(9.5,5.1,28.),s),(6.8,5.0,27.6),e)+shake(t,.02),lerp((5.6,3.3,13.8),(9.0,3.35,12.4),e),29,m,0,smc=(7.5,1,13),smr=8,**A)
    if k=='open':
        lockers(m,op=0); desk(m); P(m,'babu',10.6,10.6,-.3,0,.2,maw=.5,lid=1.2,browa=.8,shR=.5,shL=.5,elR=1.2,elL=1.2)
        a=float(sm(0,.26,u)); st=float(sm(.05,.25,u)*(1-sm(n(10.35),n(10.6),t))); pr=float(sm(n(13.0),n(13.3),t)); by=G; j=float(np.exp(-((t-n(13.05))/.35)**2))
        C_(m,lerp(-2,5.6,a),18.2,.12+.35*pr,t,s=3.1,shL=.5,abdL=.3+.9*pr,openL=1,shR=.4+1.25*st,elR=.6-.2*st,openR=1,abdR=.25+.1*st,brow=.8*st,sq=.12*np.exp(-((u-.28)/.07)**2))
        op=float(sm(n(13.35),n(13.7),t)); y=G+6*(1-float(np.clip((t-n(10.55))/.26,0,1))**2) if t>n(10.4) else 99
        if y<20:
            wb=.05*np.sin(t*34)*float(sm(n(11.4),n(11.9),t))*(1-op); M=TM(Rz(wb)@Ry(-.22),(10.0,y,17.4)); box3(m,M,REAL,(.42,.03,.08),(1.35,1.15,1.1)); m.own=REAL
            for q in(-1,1): m.box(M,(0,1.15,1.12),(1.36,.12,.02),GOLD,6)
            LM=M@TM(Rx(-1.9*op),(0,2.3,-1.1)); m.rbox(LM,(0,.12,1.1),(1.42,.14,1.18),.08,(.50,.04,.10),1); m.box(LM,(0,.13,2.27),(.22,.2,.05),GOLD,6); m.own=PX
            for i in range(26):
                a0=n(13.45)+i*.075; g=(t-a0)/.75
                if g<=0: continue
                an=i*2.4; R=1.0+1.9*((i*.618)%1); q=np.array([10.0+R*np.sin(an)*min(g,1)*1.05,0,18.2+1.2*np.cos(an)*min(g,1)+.8*min(g,1)]); q[1]=max(2.2+5.4*g-6.9*g*g,G+.05) if g<1.1 else G+.05
                rcoin(m,q,an,(t*9+i)*(g<1),r=.33)
        s=smoother(-.3,5.,u); return bigd(t,lerp((7.4,5.6,45.),(7.7,6.0,43.),s)+shake(t),(7.4,2.2,16.5),29,m,0,D=[(sign('q',[('?',300,(255,214,90),170)],300,340),TM(Rz(wb)@Ry(-.22),(10.0,y,17.4))@TM(p=(0,1.12,1.16)),.8,.9)] if y<20 else [],smc=(7.6,1,16),smr=8,**A)
    if k in('tula','crash','tilt'):
        L1=n(17.6); L2=n(20.3); fc=float(sm(n(24.2),n(25.2),t)); f=1-.25*fc
        if k=='tilt': tl_=.05+.20*float(1-np.exp(-u*3.2)*np.cos(u*7))
        else:
            wt=.20*float(sm(L1,L1+.25,t)); wl=.13*float(sm(L2+.1,L2+1.1,t)); tl_=-(wt-wl)*1.0+.12*fc+.05*np.exp(-max(t-L1,0)*2)*np.sin((t-L1)*8)*(t>L1)
        R=balance(m,(8,G,10),tl_)
        gb=TM(p=R[0])
        if t>L1-.3 or k!='tula': dy=drop(t,L1-.26,6,.28) if k=='tula' else 0; pair(m,R[0]+[0,dy-.0,0],.1+.15*np.sin(t*.8),1.05,f)
        for i in range(24):
            a=L2-.10+i*.042; g=float(np.clip((t-a)/.28,0,1)) if k=='tula' else 1.
            if g<=0: continue
            c=i%4; l=i//4; rcoin(m,R[1]+[.42*(1 if c%2 else -1),.07+l*.105+6*(1-g*g),.42*(1 if c//2 else -1)],i*.7,0,r=.40)
        D=[]
        if k=='crash':
            for i in range(22):
                g=(t-n(24.25)-.035*i)/.9
                if 0<g<1.5: m.own=INK; m.ell(TM(Rx(t*8+i)@Ry(t*5+i),(R[0][0]-1.2+.11*i,max(R[0][1]+2.0-7.5*g*g+1.2*g,G+.05),R[0][2]+.5+.5*np.sin(i*3))),(0,0,0),(.13,.035,.09),(.5,.5,.5),1,0,8,6); m.own=PX
        if k=='tilt':
            up=R[0]; H=TM(Rz(.10*np.sin(u*5)),(up[0]-.2,up[1]-.42,up[2]+1.75)); person(m,H@TM(p=(0,-1.42*2.0,0))@np.diag([2.0,2.0,2.0,1.]),dict(shR=3.05,shL=3.05,elR=.05,elL=.05,abdR=.05,abdL=.05,openR=1,openL=1,hipR=.5*np.sin(u*13),hipL=-.5*np.sin(u*13),kneeR=.5,kneeL=.5,browa=1.,brow=.6,smile=-.9,mopen=.9,lid=1.2,hx=.1),'raju')
            sit(m,'babu',R[1][0],R[1][2]+.15,R[1][1]+.62,.1,idle(t,.3,maw=.35+.35*abs(np.sin(t*9)),smile=1.,lid=.12,shR=.6,elR=1.5,shL=.6,elL=1.5,twR=.4,twL=-.4,bob=.02*abs(np.sin(t*9)),kneeR=.9,kneeL=.9),s=2.2)
        P(m,'raju',11.9,15.8,-.45,t,.5,browa=.5+.5*fc,smile=.7-1.5*fc,hx=-.22,shR=.2+1.2*fc,shL=.2+1.2*fc,elR=.3+1.6*fc,elL=.3+1.6*fc,openR=1,openL=1,lid=1+.2*fc,y=G,s=2.0) if k!='tilt' else 0
        P(m,'maa',4.1,15.9,.45,t,1.5,smile=.6-1.2*fc,browa=.3+.7*fc,hx=-.20,s=2.0,shR=.6+.5*fc,elR=1.6,shL=.6,elL=1.6) if k!='tilt' else 0
        if k=='crash': e=float(smoother(-.1,.8,u)); q=.22*np.exp(-(t-n(24.25))*4)*np.sin((t-n(24.25))*55) if t>n(24.25) else 0; return bigd(t,lerp((8,6.6,53),(6.9,6.4,43.),e)+shake(t)+[0,q,0],lerp((8,3.6,10),(6.6,3.8,10),e),29,m,0,smc=(7,2,11),smr=11,**A)
        if k=='tilt': s=smoother(-.3,2.6,u); return bigd(t,lerp((8.4,4.6,52.),(8.2,4.2,49.5),s)+shake(t),(8,3.7,10),30,m,0,smc=(8,2,11),smr=11,**A)
        s=smoother(-.4,5.4,u); return bigd(t,lerp((6.6,9.0,48.),(8,6.6,53),s)+shake(t),lerp((7.4,3.7,10),(8,3.6,10),s),29,m,0,smc=(8,2,11),smr=11,**A)
    if k=='same':
        m.own=INK; m.rbox(ID,(8,.55,12),(2.6,.70,1.9),.18,(.42,.42,.42),1); m.cyl(ID,(8,1.24,11.7),1.9,.12,(.75,.75,.74),1,40); m.rbox(TM(Rx(-.45),(8,.72,13.85)),(0,0,0),(1.15,.42,.08),.05,(.10,.10,.10),1); m.own=PX
        pair(m,(8,1.36,11.7),.35*np.sin(t*1.1),1.55,.75,1.,0.,.15)
        ph=float(sm(n(29.5),n(29.9),t)); C_(m,12.2,14.2,-.45,t,s=2.0,shR=.6+.8*ph,elR=.5,openR=1,abdR=.4,brow=-.3*ph,smile=.8-1.2*ph,lid=1.05*blink(t),lookx=-.5,looky=.4)
        s=smoother(-.3,3.6,u); return bigd(t,lerp((6.8,6.4,37.5),(7.7,5.8,35.),s)+shake(t),(8.4,1.7,12),29,m,0,D=[(sign('20g',[('20.0 g',150,(150,255,190),100)],560,210),TM(Rx(-.45),(8,.72,13.85))@TM(p=(0,0,.09)),1.05,.38)],smc=(8,1,12),smr=7,**A)
    if k=='rule':
        h=.27; gx,lx=5.5,10.3; gr=float(sm(.1,.9,u)); lim=n(41.0); up=float(sm(n(43.3),n(44.0),t)); ov_=n(45.0)
        ng=int(round(22*gr)); stackc(m,gx,G,11,ng,1.25,h); 
        if gr>.98: m.own=INK; m.cyl(ID,(gx,G+22*h,11),1.25,.12,(.6,.58,.5),1,30); m.own=PX
        nl=int(round(24*float(sm(.4,1.3,u))))
        for i in range(nl):
            x,y,z=lx,G+i*h,11.; r_=0.
            if i>=19 and t>n(41.9): q=float(sm(n(41.9),n(42.4),t)); x+=.10*np.sin(t*38+i)*q*(1-up); y+=(.25+.12*(i-19))*q
            if i>=19 and up>0: g=float(np.clip((t-n(43.4)-.09*(23-i))/.5,0,1)); g=g*g*(3-2*g); x=lerp(x,13.0,0); x,y,z=lerp(lx,8.0,g),lerp(y,G+.05+(i-19)*h,g)+1.8*np.sin(np.pi*g),lerp(11.,14.0,g)
            stackc(m,x,y,z,1,1.25,h)
        yl=G+19.125*h; a=float(np.clip((t-lim+.2)/.22,0,1)); 
        if a>0: y=yl+7*(1-a*a); m.own=REAL; m.box(ID,(7.9,y,12.5),(5.1*min(1,a*1.2),.055,.06),(.80,.03,.03),3); m.own=PX
        if t>ov_-.5: P(m,'raju',11.6,16.6,-.75,t,.5,browa=1.,smile=-.8,shR=1.4,shL=1.4,elR=1.9,elL=1.9,openR=1,openL=1,hx=.12,lid=1.15,y=G+5*(1-float(sm(ov_-.5,ov_-.2,t)))**2) 
        C_(m,3.4,17.0,.4,t,s=2.2,shL=.5+1.3*float(sm(n(39.6),n(40.0),t)*(1-sm(n(42.8),n(43.2),t))),ptL=1,elL=.4,abdL=.5,lookx=.3)
        e=float(smoother(n(43.2),n(44.4),t)); s=smoother(-.3,6.2,u); return bigd(t,lerp(lerp((8.,5.4,50.),(8,5.0,48.),s),(8.0,7.2,47.),e)+shake(t),lerp((7.75,2.5,11),(7.9,2.1,12.),e),30,m,0,smc=(8,1,12),smr=9,**A)
    if k=='crore':
        if 'wall' not in FL:
            q=Mesh()
            for j in range(30):
                for i in range(-9,18):
                    x,y=8+(i-4)*2.05,.85+j*1.68; locker(q,x,y,7.6,op=0); 
                    for zz in (0,): 
                        q.own=REAL; M=TM(Ry(.2),(x,y-.05,7.86)); q.tube(M,[(.40*np.sin(b),.40*np.cos(b),0) for b in np.linspace(0,2*np.pi,20)],.065,CG,6,0,7,False); q.tube(M,[(.18+.40*np.sin(b),-.04+.40*np.cos(b),.12) for b in np.linspace(0,2*np.pi,20)],.065,CG,6,0,7,False); q.own=PX
            FL['wall']=q.baked()
        m.merge(FL['wall']); P(m,'raju',7.0,11.,2.7,t,.5,hx=-.25,shR=.2,shL=.2); P(m,'maa',9.0,11.,-2.8,t,1.3,hx=-.25)
        rg=np.random.default_rng(4); w=u*13-3
        for j in range(30):
            for i in range(-9,18):
                d=np.hypot(i-4,j-1.5)+rg.random()*1.5
                if d<w and rg.random()<.62: p=pop(w,d,1.2); m.own=REAL; m.ell(ID,(8+(i-4)*2.05+.72,.85+j*1.68+.50,7.85),(.20*p,.20*p,.10),(.95,.04,.04),3,0,10,8); m.own=PX
        e=float(smoother(.1,5.2,u)); return bigd(t,lerp((8.,4.6,24.),(8.,25.,78.),e)+shake(t),lerp((8,3.4,8),(8.,19.,8),e),lerp(30,33,e),m,0,smc=lerp((8,3,9),(8,18,9),e),smr=float(lerp(9,30,e)),Tpx=8,**A)
    if k=='teen':
        lockers(m,op=0); D=[]
        for i,(x,c) in enumerate(((4.75,(30,60,120)),(8.,(20,100,80)),(11.25,(150,24,40)))):
            a=n(55.6)+i*.24; y=G+drop(t,a-.1,8,.26); 
            if t<a-.1: continue
            j=.06*np.sin(t*30)*(i==2)*float(sm(n(56.4),n(56.6),t)); M=TM(Rz(j),(x,y+4.75,12.0)); m.own=REAL; m.rbox(M,(0,0,0),(1.5,2.0,.16),.12,tuple((np.array(c)/255)**2.2*1.3),1); m.own=PX
            D.append((sign(f'n{i}',[(str(i+1),330,(255,240,205) if i<2 else (255,206,70),200)]+([('₹5,000 / DAY',58,(255,240,205),440)] if i==2 else []),420,500),M@TM(p=(0,0,.17)),1.45,1.75))
        hi=float(sm(n(55.5),n(55.8),t)); C_(m,8.,17.2,0,t,s=2.8,shR=.5+1.4*hi,shL=.35,elR=.5,openR=1,abdR=.3+.2*hi,abdL=.3+.5*(1-hi),openL=1)
        s=smoother(-.3,2.8,u); return bigd(t,lerp((8,5.8,48.),(8,5.6,45.5),s)+shake(t),(7.95,3.1,13),30,m,0,D=D,smc=(8,1,13),smr=9,**A)
    if k=='r1':
        lockers(m,op=0); m.own=INK; m.cyl(ID,(6.6,0,13.),1.5,1.7,(.5,.5,.48),1,30); m.cyl(ID,(6.6,1.7,13.),1.7,.14,(.3,.3,.3),1,30); m.own=PX; pair(m,(6.6,1.86,13.),.1,.95,1.)
        N0=n(57.95); w=float(sm(.0,.3,u)); hit=float(np.clip((t-N0+.10)/.14,0,1)); b=np.exp(-max(t-N0-.05,0)*4); sr=2.5*w-1.55*hit+.35*b*np.sin((t-N0)*30)*(t>N0)
        J=P(m,'babu',9.8,12.4,-.75,t,.2,shR=sr,elR=.25,abdR=.1,lid=1.1 if t>N0 else .7,browa=.9*(t>N0),brow=.4,smile=1.-1.8*float(sm(N0,N0+.2,t)),maw=.7*float(np.exp(-((t-N0-.25)/.3)**2)),shL=.4,elL=1.2,lean=.10*w)
        M=J['handR']@TM(p=(0,-.05,0)); m.own=INK; m.tube(M,[(0,-.0,-.05),(0,-.0,.42)],.028,(.3,.3,.3),1,0,10); m.cyl(M@TM(Rx(0),(0,-.14,.42)),(0,0,0),.10,.28,(.25,.25,.25),1,18); m.own=PX
        D=[]
        if t>N0-.12:
            a=float(np.clip((t-N0+.12)/.16,0,1)); y=4.7+7*(1-a*a); MM=TM(Rz(-.05+.04*b*np.sin(t*30)),(6.9,y+.2,14.9)); m.own=REAL; m.rbox(MM,(0,0,0),(2.35,1.0,.08),.06,(.86,.84,.76),0); m.own=PX; D=[(sign('notice',[('NOTICE',150,(176,28,30),95),('first. auction later.',58,(20,26,56),215)],800,330,None),MM@TM(p=(0,0,.09)),2.3,.95)]
        P(m,'raju',3.75,15.4,.8,t,.5,browa=.8-1.2*float(sm(N0+.3,N0+.8,t)),smile=-.6+1.4*float(sm(N0+.3,N0+.8,t)),shR=.4,elR=1.2,lid=1.1)
        s=smoother(-.3,3.4,u); return bigd(t,lerp((6.8,5.8,43.),(7.0,5.6,40.5),s)+shake(t,.02),(6.9,2.9,13),30,m,0,D=D,smc=(7,1,13),smr=8,**A)
    if k=='r2':
        c0=n(63.5); mv=float(smoother(c0,c0+.8,t)); m2=float(smoother(n(65.6),n(66.2),t)); 
        for i in range(26):
            a=S['r2']+.15+i*.032; g=float(np.clip((t-a)/.22,0,1)); 
            if g<=0: continue
            y=G+i*.2; x,z=8.,12.6
            if i<19: x=lerp(8.,11.1,mv);z=lerp(12.6,11.9,mv); y+=.0
            else: y=lerp(y,G+(i-19)*.2,float(sm(c0+.25,c0+.8,t)));x=lerp(8.,5.4,m2);z=lerp(12.6,14.6,m2)
            stackc(m,x,y+5*(1-g*g),z,1,.95,.2)
        P(m,'babu',12.6,13.3,-1.0+.3*mv,t,.2,shR=1.3,shL=1.3,elR=.5,elL=.5,openR=1,openL=1,abdR=-.05,abdL=.2,smile=1.,lid=.8)
        hp=float(sm(n(65.7),n(66.1),t)); b=abs(np.sin(t*5.5))*hp; P(m,'raju',3.4,15.4,.7,t,.5,y=G+.7*b,smile=.2+.8*hp,mopen=.6*hp,browa=.4*(1-hp),shR=1.2*(1-hp)+.3,abdR=.2+2.1*hp,abdL=.2+2.1*hp,openR=1,openL=1,elR=.3,elL=.3)
        s=smoother(-.3,4.2,u); return bigd(t,lerp((8,7.0,47.),(7.9,6.6,45.),s)+shake(t),(7.9,2.3,12.8),30,m,0,smc=(8,1,13),smr=8,**A)
    if k in('r3','late'):
        op=0; pd=n(69.4); dl=[n(71.6)+i*.33 for i in range(7)]; d=sum(t>=a for a in dl); L=lockers(m,op=0); D=[]
        gl=TM(p=(0,0,0)); flat(m,(7.5,1.94,8.4),.55,1.,1.); m.own=INK; [m.tube(ID,[(6.75+i*.30,1.75,8.95),(6.75+i*.30,3.25,8.95)],.045,(.4,.4,.4),1,0,8) for i in range(6)]; m.rbox(ID,(7.5,1.72,8.6),(.95,.06,.45),.03,(.4,.4,.4),1); m.rbox(ID,(7.5,3.28,8.6),(.95,.06,.45),.03,(.4,.4,.4),1); m.own=PX
        fl=max([float(np.exp(-((t-a)/.10)**2)) for a in dl]+[0]); lt=k=='late'; e=float(smoother(-.1,.8,u)) if lt else 0.
        M=TM(Rx(-.06),(4.2,4.3,9.6)); m.own=INK; m.rbox(M,(0,0,-.1),(1.45,1.75,.08),.06,(.9,.9,.88),0); m.own=PX
        dn=min(d,7); late_=[n(75.3)+i*.42 for i in range(9)]; ld=sum(t>=a for a in late_)
        D.append((sign(f'cal{dn}{ld}',[('DAY',96,(255,245,225),75),(str(dn+ld) if dn+ld else '0',330 if dn+ld<10 else 290,(170,25,30) if ld else (20,26,56),350)],560,620,None) if 0 else calp(dn+ld,ld>0),M@TM(p=(0,0,0)),1.4,1.7))
        if t>pd and not lt: D.append((sign('paid',[('LOAN',90,(16,110,70),70),('PAID',120,(16,110,70),170)],360,250,(250,242,222),.96,24,(16,110,70)),TM(Rz(.14),(11.0,6.1,10.0)),1.35*(2-pop(t,pd,.2)) if t<pd+.2 else 1.35,.94*(2-pop(t,pd,.2)) if t<pd+.2 else .94))
        bz=0 if not lt else 1
        P(m,'babu',10.7,11.2,-.35*bz,t,.2,lid=.45+.7*bz,smile=.8-1.6*bz,browa=.9*bz,hy=.5*np.sin(t*.7)*(1-bz),shR=.7+.5*bz*abs(np.sin(t*7.5)),elR=2.0-.9*bz,shL=.7,elL=2.0-.6*bz,twR=.9*(1-bz),twL=-.9*(1-bz),maw=.5*bz*abs(np.sin(t*4)),openR=bz,bob=.01*np.sin(t*20)*bz)
        got=0
        for q,a in enumerate(late_):
            for i in range(5):
                g=(t-a-.03*i)/.42
                if g<=0: continue
                x1,z1=(5.5+(q%3)*.8,14.6+(q//3)*.75); y1=G+.05+i*.12
                if g<1: rcoin(m,(lerp(9.8,x1,g),lerp(3.0,y1,g)+2.6*np.sin(np.pi*g),lerp(12.2,z1,g)),i,t*9+i,r=.36)
                else: rcoin(m,(x1,y1,z1),i*.6,0,r=.36)
        w=float(sm(n(70.8),n(72.),t)); P(m,'raju',3.4 if not lt else 3.5,14.8,.95-.0*e,t,.5,smile=.5-.9*w+1.6*e,browa=.7*w*(1-e),shR=.4+.9*e,elR=.5+.6*e,shL=.4+.9*e,elL=.5+.6*e,openR=1,openL=1,mopen=.6*e,lid=1.+.15*e)
        s=smoother(-.3,7.6,u); return bigd(t,lerp(lerp((7.6,6.4,44.5),(7.5,6.1,42.),s),(7.0,7.0,42.),e)+shake(t),lerp((7.5,2.8,11),(6.9,2.5,11.8),e),30,m,0,D=D,smc=(7.6,1,11.5),smr=9,**A)
    if k=='babu':
        L=lockers(m,op=1.7*float(sm(0,.15,u))); run=float(sm(k_(5.45),k_(6.2),t)); a=float(1-sm(k_(5.3),k_(5.5),t)); x=lerp(8.4,6.6,run);z=lerp(11.4,16.8,run); q=walk(u*18,.6*run*(1-float(sm(k_(6.15),k_(6.4),t))),.8*run); q.update(maw=.25+.7*mo('k',t),brow=1.,browa=.9,lid=1.28,hx=-.05,shR=lerp(1.5,2.3,a),shL=lerp(1.5,2.3,a),elR=lerp(.35,1.9,a),elL=lerp(.35,1.9,a),openR=1,openL=1,twR=.2,twL=-.2,abdR=.05+.35*a,abdL=.05+.35*a,lean=.12*run-.10*a,hz=.05*np.sin(t*16),hy=-.0)
        J=person(m,put_(x,z,-.35*run+.0,G+.10*abs(np.sin(u*18))*run),q,'babu'); 
        if t>k_(5.4): h=(J['handR'][:3,3]+J['handL'][:3,3])/2; pair(m,h+[-.05,.02,.25],-.3,.72,1.,1.,0.,.09)
        for i in range(10): # sweat
            g=((t*1.6+i*.37)%1.); c=J['head'][:3,3]+[0,1.2,0]; m.own=REAL; an=i*.7-3; m.ell(ID,c+[(1.0+1.1*g)*np.sin(an),.5+.9*g-1.6*g*g,.5],(.07,.11,.07),(.55,.80,1.),5,0,8,8); m.own=PX
        if run>.4: P(m,'raju',3.6,18.4,.95,t,.5,smile=1.,lid=1.1,shR=.9,shL=.9,elR=1.0,elL=1.0,openR=1,openL=1)
        s=float(smoother(k_(5.3),k_(6.4),t)); return bigd(t,lerp((8.3,5.4,25.5),(6.0,5.4,36.),s)+shake(t,.03),lerp((8.3,3.75,11.4),(5.7,3.0,16.4),s),31,m,0,smc=(7,1,14),smr=8,**A)
    if k=='maa':
        m=base_mesh(400,d=0); on=float(sm(m_(5.3),m_(5.9),t)); s=smoother(-.3,6.,u); 
        J=sit(m,'maa',4.0,2.0,1.45,.10,idle(t,1.3,smile=.4+.6*on,browa=.55-.2*on,mopen=mo('m',t)*1.3,shR=.75+.55*on,shL=.75+.55*on,elR=1.1,elL=1.1,twR=.4,twL=-.4,openR=1,openL=1,hx=.10,hy=.22-.1*on,lid=(1. if t<m_(8.4) else .1)*1.,tearR=float(np.clip((t-m_(5.6))/2.2,0,1))*(t>m_(5.6)),tearL=float(np.clip((t-m_(6.6))/2.2,0,1))*(t>m_(6.6)),blush=.6))
        q=idle(t,.5,smile=.6,browa=.6,mopen=mo('r',t)*1.4,shR=1.35-.1*on,shL=1.35-.1*on,elR=.35,elL=.35,openR=1,openL=1,abdR=.0,abdL=.0,hipR=1.45,kneeR=1.55,hipL=-.1,kneeL=1.65,ankL=.6,hx=-.22,hy=.0); R=person(m,put_(5.6,5.0,np.pi+.42,-.62),q,'raju'); h=(R['handR'][:3,3]+R['handL'][:3,3])/2
        if on<.98: w=on; tgt=(J['handR'][:3,3]+J['handL'][:3,3])/2; pair(m,lerp(h+[0,.05,0],tgt,w)+[0,.35*np.sin(np.pi*w),0],.2,.50*(1-.3*w),1.,1.,0.,.065)
        if on>.9: wear(m,J)
        return bigd(t,lerp((6.9,4.8,17.6),(5.6,4.4,14.6),s)+shake(t,.012),lerp((4.7,2.75,2.6),(4.35,3.0,2.4),s),29,m,400,smc=(4.5,1,3),smr=8,sunC=(1.,.80,.55),pp=dict(vig=.34,bloom=.5),**A)
    # cta / end
    m=base_mesh(400,d=1.9); hi=float(sm(n(82.2),n(82.5),t)); C_(m,8.,29.6,0,t,s=3.1,shL=.4,elL=.6,abdL=.45,openL=1,shR=.6+1.2*hi,elR=.8-.6*hi,ptR=hi>.3,abdR=.3,smile=1.)
    P(m,'raju',11.4,26.6,-.15,t,.5,smile=.9,abdR=2.2+.3*np.sin(t*7),openR=1,elR=.2,shR=.1); J=P(m,'maa',4.7,26.6,.15,t,1.3,smile=.9,shR=.9,shL=.9,elR=1.5,elL=1.5,abdR=.2,abdL=.2); wear(m,J)
    pair(m,(8,-.15,34.2),.15*np.sin(t),.8,1.,1.,0.,.10) if 0 else 0
    s=smoother(-.5,END-S['cta']+1.5,u); return bigd(t,lerp((8,11.5,53.),(8,14.5,55.5),s)+shake(t),lerp((8,1.7,26.),(8,.6,25.),s),36,m,400,smc=(8,0,22),smr=17,**A)
def calp(d,late):
    k=('cal',d,late)
    if k not in FL:
        L=ov.Lay(560,680); L.put(ov.rr(680,560,18),0,0,(250,246,232)); L.put(ov.rr(150,560,18),0,0,(176,28,30) if late else (20,26,56)); q=ov.mask('WORKING DAY','m',62); L.put(q,(560-q.shape[1])/2,75-q.shape[0]/2,(255,245,225)); q=ov.mask(str(d),'m',360 if d<10 else 300); L.put(q,(560-q.shape[1])/2,420-q.shape[0]/2,(176,28,30) if late else (20,26,56)); FL[k]=L
    return FL[k]
def overlay(im,t,lang):
    k=name(t); u=t-S[k]; ks=list(S.values()); nx=min([b for b in ks if b>t]+[DUR+9])
    if n(14.9)<t<S['r3']: chip(im,'₹5,000 / DAY RULE: AT THE END',float(sm(n(14.9),n(15.2),t)*(1-sm(S['r3']-.2,S['r3'],t))),t)
    if k=='hook':
        a=n(2.15)
        if t>a:
            al=float(sm(a,a+.12,t)*(1-sm(S['msg']-.15,S['msg'],t))); comp(im,panel(860,150),500,350,al)
            for i,q in enumerate(('SEP','OCT','NOV','DEC')): 
                on=t>a+.12+i*.24; lab(im,q,190+i*207,325,40,(190,200,225),al); lab(im,'PAID' if on else '...',190+i*207,378,46,GRN if on else (120,130,160),al,pop(t,a+.12+i*.24,.2) if on else 1.)
    elif k=='msg': bubble(im,(('BANK • GOLD LOAN',34,(90,100,110)),('Pay ₹49,000 more.',74,(176,28,30)),('Or your gold can be auctioned.',38,(30,36,60))),500,470,t,n(6.5),800,(176,28,30),S['galti'])
    elif k=='tula':
        a=n(18.9); 
        if t>n(17.3): v=300000; al=hud2(im,t,n(17.3),nx,'BANGLES (AUGUST)',inr(300000*float(sm(n(17.4),n(18.9),t))),'BANK LOAN',inr(240000*float(sm(n(20.3),n(21.9),t))) if t>n(20.2) else '...',GOLD_,CREAM)
    elif k=='crash':
        f=float(sm(n(24.2),n(25.2),t)); hud2(im,t,S[k]-1,nx,'BANGLES NOW',inr(300000-75000*f),'BANK LOAN','₹2,40,000',GOLD_ if f<.02 else PNK,CREAM)
        if t>n(25.8): stamp(im,[('GOLD PRICE  -25%',84),('August peak to December',38)],500,560,t,n(25.8),-.05)
    elif k=='same':
        for q,a,y in (('SAME BANGLES',n(27.26),320),('SAME WEIGHT',n(28.3),410)):
            if t>a: lab(im,q,500,y,64,(20,26,56),float(1-sm(n(29.4),n(29.6),t)),pop(t,a,.2))
        if t>n(29.6): v=300000-75000*float(sm(n(30.3),n(31.2),t)); hud1(im,t,n(29.6),nx,'PRICE',inr(v),GOLD_ if v>299999 else PNK,1.15)
    elif k=='tilt': hud2(im,t,S[k]-1,nx,'GOLD','₹2,25,000','LOAN','₹2,40,000',PNK,GOLD_)
    elif k=='rule':
        hud2(im,t,S[k]-1,n(43.0),"GOLD'S VALUE",'₹2,25,000','LOAN','₹2,40,000',GOLD_,CREAM)
        if t>n(41.0): pill(im,'85% LIMIT = ₹1,91,250',500,482,float(sm(n(41.),n(41.2),t)*(1-sm(n(42.95),n(43.15),t))))
        if t>n(43.15): hud1(im,t,n(43.15),nx,'₹2,40,000 − ₹1,91,250','ABOUT ₹49,000' if t>n(44.9) else '= ?',PNK,1.15)
    elif k=='crore' and t>n(49.0): f=float(sm(n(49.1),n(50.6),t)); hud1(im,t,n(49.0),nx,'ACTIVE GOLD-LOAN BORROWERS',f'{5.5*f:.1f} CRORE',GOLD_,1.2)
    elif k=='r2': hud2(im,t,n(62.0),nx,'SALE PRICE − LOAN','= SURPLUS','GOES TO','YOU' if t>n(65.6) else '...',CREAM,GRN,1.,pop(t,n(65.6),.2) if t>n(65.6) else 1.)
    elif k=='late':
        d=sum(t>=n(75.3)+i*.42 for i in range(9)); hud2(im,t,S[k],nx,'DAYS LATE',str(max(d,1)),'BANK OWES YOU',inr(5000*max(d,1)),CREAM,GOLD_,1.,.9+.1*pop(t,n(75.3)+(max(d,1)-1)*.42,.2))
        if t>n(78.0): stamp(im,[('₹5,000 PER DAY',92),('RBI rule, if the delay is the lender’s fault' if 0 else "RBI rule, when the delay is the lender's fault",34)],500,560,t,n(78.0),-.04,(16,110,70))
    if k=='end': endcard(im,t,S['end'],'Example uses round numbers, interest left out.','85% limit: gold loans up to ₹2.5 lakh.')
    return im
def frame(t,res=(1080,1920),ss=2,lang='en',ui=True):
    im=scene(t,res,ss)
    if ui: im=captions(overlay(im,t,lang),t,CAPS[lang])
    return im
if __name__=='__main__': main(frame)
