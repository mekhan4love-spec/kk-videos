from kit import *
n=lambda s:T('n',s); r=lambda s:T('r',s); k_=lambda s:T('k',s)
S=dict(hook=0.,comp=k_(19.87)-.10,one=n(8.88)-.10,two=n(16.35)-.10,rel=n(22.36)-.08,lock=n(26.2)-.10,late=n(31.72)-.06,three=n(35.94)-.10,tees=n(45.34)-.10,gone=n(52.06)-.06,save=n(55.6)-.10,dele=k_(24.45)-.08,end=END+.10)
name,_=runner(S)
CAPS=dict(en=mkcaps([
 ('n',0,1.18,"From *1 January,*"),('n',1.2,3.95,"your bank *can't do*|*these 3 things.*"),('n',3.98,5.4,"And the *third one*"),('n',5.44,7.9,"will make you go check|your *policy papers.*"),
 ('k',19.87,22.3,"Want a loan? You must|buy insurance too."),('k',22.45,23.75,"It's *compulsory!*"),('r',9.89,12.65,"But sir... I only|wanted a *loan.*"),
 ('n',8.9,9.95,"*Number 1.*"),('n',10.16,12.1,"This forcing? *Over.*"),('n',12.24,15.4,"Pushing insurance with|a loan is *now banned.*"),
 ('n',16.35,17.3,"*Number 2.*"),('n',17.48,18.88,"Recovery calls."),('n',18.92,20.6,"*Not before 8 am.*"),('n',20.76,22.25,"*Not after 7 pm.*"),('n',22.36,25.3,"And harassing your relatives?|*Completely banned.*"),
 ('n',26.2,28.8,"And if they lock|your *EMI phone,*"),('n',28.9,31.65,"once you pay, they must unlock|it *within 1 hour.*"),('n',31.72,34.95,"Or the lender pays you|*₹250 for every hour.*"),
 ('n',35.94,37.25,"Now, *number 3.*"),('n',37.36,38.45,"*The biggest one.*"),('n',38.56,40.45,"Sold you a policy|*with a lie?*"),('n',40.52,43.45,"If that's proven, you get|your money back."),('n',43.52,44.42,"*100% of it.*"),
 ('n',45.34,48.35,"But there's one condition|*nobody tells you.*"),('n',48.42,52.0,"Complain within *30 days*|of getting the papers."),('n',52.06,53.4,"*30 days gone?*"),('n',53.48,55.0,"It gets much harder."),
 ('n',55.6,57.7,"So *save this video.*"),('n',57.74,59.68,"After 1 January,|at the bank..."),('n',59.72,60.95,"*just show them this.*"),('k',24.5,27.25,"This video... please|*delete it, no?*")]))
G=-.15
def cal(top,num,yr,red):
    k=('kal',top,num)
    if k not in FL:
        L=ov.Lay(700,860); L.put(ov.rr(860,700,20),0,0,(250,246,232)); L.put(ov.rr(170,700,20),0,0,(176,28,30) if red else (20,26,56))
        for tx,z,c,y in ((top,120,(255,245,225),85),(num,430,(176,28,30) if red else (20,26,56),470),(yr,110,(40,46,80),770)): q=ov.mask(tx,'m',z); L.put(q,(700-q.shape[1])/2,y-q.shape[0]/2,c)
        FL[k]=L
    return FL[k]
def board(m,M,w,h,own=INK,d=.10,c=(.9,.88,.80)): o=m.own;m.own=own; m.rbox(M,(0,0,-d),(w,h,d),.06,c,1); m.own=o
def card(m,x,y,z,i,j=0.,s=1.,own=REAL):
    c=((20,60,130),(20,100,80),(160,20,36))[i]; M=TM(Rz(j),(x,y,z)); o=m.own;m.own=own; m.rbox(M,(0,0,0),(1.5*s,1.9*s,.15),.12,tuple((np.array(c)/255)**2.2*1.3),1); m.own=o
    return (sign(f'c{i}',[(str(i+1),360,(255,240,205) if i<2 else (255,206,70),240)],420,520),M@TM(p=(0,0,.165)),1.4*s,1.75*s)
def lockshape(m,M,op=0.,own=REAL,s=1.):
    o=m.own;m.own=own; M=M@np.diag([s,s,s,1.]); m.rbox(M,(0,0,0),(.95,.78,.34),.16,(1.,.58,.10),6); m.cyl(M@TM(Rx(np.pi/2),(0,.08,.30)),(0,0,0),.17,.08,(.08,.05,.03),1,18); m.rbox(M,(0,-.20,.35),(.07,.22,.04),.03,(.08,.05,.03),1)
    Q=M@TM(p=(-.55,.70+.45*op,0))@TM(Ry(-.75*op)); m.tube(Q,[(0,-.1,0),(0,.55,0)]+[(.55-.55*np.cos(a),.55+.55*np.sin(a),0) for a in np.linspace(.2,np.pi-.2,12)]+[(1.1,.55,0),(1.1,-.1 if op<.1 else .25,0)],.13,(.72,.74,.76),6,0,12); m.own=o
def clockf(m,p,R,hh,g=0.,own=REAL): # g: how much of the allowed part is lit
    x,y,z=p; o=m.own;m.own=own; F=TM(Rx(np.pi/2),p); m.cyl(F,(0,-.12,0),R*1.08,.2,(.10,.16,.34),1,60); m.cyl(F,(0,.05,0),R,.06,(.96,.94,.88),1,60)
    for i in range(12): a=i*np.pi/6; m.box(TM(Rz(-a),p),(0,R*.86,.14),(.05 if i%3 else .09,R*.08,.03),(.05,.06,.12),1)
    # 24 hour ring round the face is too much to read; two hands and a label do the job
    a=2*np.pi*hh/12; m.rbox(TM(Rz(-a),p),(0,R*.26,.20),(.10,R*.32,.04),.03,(.05,.06,.12),1); b=2*np.pi*(hh%1); m.rbox(TM(Rz(-b),p),(0,R*.36,.26),(.065,R*.44,.04),.03,(.05,.06,.12),1); m.cyl(F,(0,.24,0),.16,.10,(.80,.05,.05),1,20); m.own=o
def scene(t,res,ss):
    k=name(t); A=dict(res=res,ss=ss); u=t-S[k]; m=bare(); D=[]
    if k=='hook':
        M=TM(Rx(-.05),(8,6.3,9)); board(m,M,3.9,4.75); D.append((cal('JANUARY','1','2027',True),M@TM(p=(0,0,.012)),3.75,4.6)); 
        g=(t-.12)/1.0
        if g<1.3: # the last page of the year comes off
            f=max(g,0); Q=TM(Rz(-.5*f*f)@Rx(-.05-.9*f*min(f,1)),(8+3.5*f*f,6.3-1.2*f-7*f*f*f,9.05+3.2*f)); D.append((cal('DECEMBER','31','2026',False),Q@TM(p=(0,0,.03)),3.75,4.6))
        lean=float(sm(n(4.0),n(4.4),t)); jt=float(sm(n(1.2),n(1.35),t)); q=dict(browa=1.,brow=.5,lid=1.25*blink(t),maw=.30+.12*np.sin(t*9),shR=2.35+.12*np.sin(t*15),shL=2.35-.12*np.sin(t*15),elR=1.5,elL=1.5,openR=1,openL=1,twR=.2,twL=-.2,abdR=.45,abdL=.45,hy=.5*np.sin(t*3)*(1-lean)+.45*lean,hx=-.05,bob=.012*np.sin(t*24)); P(m,'babu',8.,13.4,0,t,.2,s=2.4,**q)
        for i,x in enumerate((4.7,8.,11.3)):
            a=n(1.75)+i*.30; 
            if t<a-.05: continue
            y=G+1.55+drop(t,a,7,.26); j=.07*np.sin(t*32)*(i==2)*lean; D.append(card(m,x,y,17.2,i,j,.82)); 
        if t>n(5.4): # light escapes from the third
            for i in range(14): an=i*np.pi/7+t*.8; gg=(t*1.3+i*.37)%1; m.own=REAL; m.ell(ID,(11.3+(1.5+1.0*gg)*np.sin(an),G+1.6+(1.7+1.*gg)*np.cos(an),17.2),(.075*(1-gg)+.01,)*3,(1.,.75,.2),3,0,8,6); m.own=PX
        e=float(smoother(n(3.9),n(5.4),t)); s=smoother(-.4,4.,t); return bigd(t,lerp(lerp((8,6.6,46),(8,6.2,50.),s),(9.9,4.8,41.),e)+shake(t),lerp(lerp((8,3.6,12),(8,2.7,12),s),(9.6,1.6,15),e),30,m,0,D=D,smc=(8,2,13),smr=11,**A)
    if k in('comp','one'):
        cut=n(10.2); br=float(np.clip((t-cut)/.6,0,1)) if k=='one' else 0.; fly=float(np.clip((t-cut-.10)/.75,0,1)) if k=='one' else 0.; land=cut+.85; hit=k=='one' and t>land
        away=float(smoother(n(13.0),n(14.6),t)) if k=='one' else 0.
        lx=5.9-1.6*away; Ml=TM(Ry(.12),(lx,G,16.2)); box3(m,Ml,REAL,(.95,.56,.10),(1.05,.80,.85)); D.append((sign('loan',[('LOAN',150,(20,26,56),75)],420,150),Ml@TM(p=(0,.82,.875)),.86,.31))
        pul=float(sm(k_(20.1),k_(21.3),t)) if k=='comp' else 1.; ix,iz=lerp(15.5,10.2,pul),15.6; iy=G
        if fly>0: ix,iz,iy=lerp(10.2,10.9,fly),lerp(15.6,12.0,fly),G+1.62*fly+5.5*np.sin(np.pi*fly)
        sq=float(np.exp(-max(t-land,0)*5)*np.cos((t-land)*22))*.12 if hit else 0.
        Mi=TM(Ry(-.15)@Rz(.0 if fly in(0.,1.) else 6.28*fly),(ix,iy,iz))@np.diag([1+sq*.5,1-sq,1+sq*.5,1.]); box3(m,Mi,INK,(.70,.70,.68),(1.75,1.55,1.3)); D.append((sign('ins',[('INSURANCE',116,(120,20,40),75)],700,150),Mi@TM(p=(0,1.6,1.325)),1.6,.35))
        if br<=0: 
            a_=np.array([lx+1.0,.9,16.7]); b_=np.array([ix-1.7,1.2,16.4]); mid=(a_+b_)/2-[0,.9-.3*(1-pul),0]; chainl(m,[a_,(a_+mid)/2-[0,.18,0],mid,(b_+mid)/2-[0,.18,0],b_],11,.11)
        else: # the chain gives way
            for i in range(11): 
                x0=lerp(6.9,8.5,i/10); v=(i-5)*.55; f=(t-cut); y=max(.5+6.5*f*(1-.08*abs(i-5))-10*f*f,G+.10); x=x0+v*min(f,.75)*1.6; m.own=INK; m.tube(TM(Rx(1.3 if y<=G+.11 else t*9+i)@Ry(t*7*(f<.75)+i),(x,y,16.9+.35*np.sin(i*2)*min(f,1))),[(.16*np.cos(b),.23*np.sin(b),0) for b in np.linspace(0,6.28,14)],.065,(.45,.45,.45),1,0,8,False); m.own=PX
        if not hit: P(m,'babu',10.8,11.8,-.25,t,.2,maw=.8*mo('k',t) if k=='comp' else .5*(br>0),shR=.5+1.1*float(sm(k_(22.3),k_(22.6),t)),abdR=.2,elR=.5,openR=0,shL=1.0,elL=.8,brow=.4,smile=.9 if br<=0 else -.8,lid=1. if br<=0 else 1.3,hx=-.5*float(np.sin(np.pi*fly)),s=2.7,y=G)
        else: # flat under his own box
            Q=TM(Ry(-.2),(10.9,G,12.6)); person(m,Q@np.diag([2.9,1.05,2.9,1.]),dict(shR=1.5,shL=1.5,abdR=1.2,abdL=1.2,elR=.2,elL=.2,openR=1,openL=1,hipR=.0,lid=.1 if (t*1.2)%1<.7 else .5,maw=.35,browa=1.,hz=.1*np.sin(t*4),hx=.1),'babu')
            for i in range(5): an=t*3+i*1.257; m.own=REAL; m.ell(ID,(10.9+2.2*np.sin(an),G+2.1,12.8+1.6*np.cos(an)),(.12,.12,.12),(1.,.72,.1),3,0,8,6); m.own=PX
        hp=float(sm(land,land+.3,t)) if k=='one' else 0.; b=abs(np.sin(t*6))*hp*(1-away)
        P(m,'raju',3.5-1.4*away*0,14.6 if k=='comp' else 14.6,.75,t,.5,y=G+.6*b,browa=.9*(1-hp),brow=.3,smile=-.6+1.6*hp,mopen=max(mo('r',t)*1.6,.6*hp),shR=.7+.3*np.sin(t*4)*(1-hp)+1.*hp*0,elR=1.0-.7*hp,elL=1.0-.7*hp,shL=.7,abdR=.3+1.9*hp,abdL=.3+1.9*hp,openR=1,openL=1,twR=-.6*(1-hp),twL=.6*(1-hp),lid=1.1)
        q=.25*np.exp(-(t-land)*6)*np.sin((t-land)*55) if hit else 0.
        e=float(smoother(r(9.7),r(10.2),t)*(1-smoother(n(8.7),n(9.0),t))); s=smoother(-.3,11.,t-S['comp']); return bigd(t,lerp(lerp((7.7,5.8,48.5),(7.6,5.8,47.),s),(5.5,5.0,35.),e)+shake(t)+[0,q,0],lerp((7.6,2.3,14),(5.2,1.9,14.8),e),30,m,0,D=D,smc=(7.8,1,14),smr=9,**A)
    if k in('two','rel'):
        a8=n(19.4); hh=float(np.interp(t,[S['two'],n(17.3),n(18.95),n(19.9),n(20.6),n(21.2),n(22.3)],[4.2,5.2,6.6,8.0,14.,19.,19.8])); ng=float(np.interp(hh,[4,7.2,8.2,17.5,19.2,20],[1,1,0,0,1,1])) if k=='two' else .0
        Lg=dict(sunI=lerp(2.7,.85,ng),skyI=lerp(.62,.50,ng),skyC=lerp(np.array((.60,.72,1.)),np.array((.34,.46,1.)),ng))
        if k=='two':
            clockf(m,(6.0,6.9,9.5),2.3,hh%12); shut=float(max(1-sm(n(20.0),n(20.25),t),sm(n(21.22),n(21.42),t))) if t>n(18.92) else float(sm(n(18.95),n(19.2),t))
            m.own=INK # a rolling shutter between him and you
            for x in (8.6,14.2): m.box(ID,(x,2.6,15.2),(.12,2.75,.14),(.3,.3,.3),1)
            m.rbox(ID,(11.4,5.5,15.2),(3.0,.38,.36),.1,(.5,.5,.5),1)
            for i in range(17):
                y=5.2-i*.32
                if y>5.2-5.35*shut: m.rbox(ID,(11.4,y,15.2),(2.75,.145,.07),.05,(.72,.72,.70),1,3)
            m.own=PX
            rg=1-shut; call=t<n(18.95) or shut<.5; J=P(m,'babu',11.4,13.6,-.3,t,.2,maw=.35+.35*abs(np.sin(t*11)),shR=1.25,elR=2.15,abdR=.55,twR=.2,shL=.5+.6*abs(np.sin(t*7)),elL=1.0,openL=0,brow=-.7,browa=-.9,smile=-.7,lid=.9); phone(m,J['handR']@TM(Ry(1.2),(0,-.06,.05))@np.diag([.28,.28,.28,1.]),INK,(.8,.8,.8))
            sl=ng>.5 and shut>.5; J=P(m,'raju',5.0,16.2,.45,t,.5,lid=.10 if sl else 1.1,smile=.5 if sl else -.6,browa=0. if sl else .9,shR=1.25,elR=2.1,abdR=.5,twR=.2,hz=.25 if sl else .05*np.sin(t*20)*rg,hx=.10,shL=.3)
            phone(m,J['handR']@TM(Ry(1.2),(0,-.06,.05))@np.diag([.28,.28,.28,1.]))
            for i in range(6): # rings from the ringing phone
                if not sl: gg=(t*2.2+i/3)%1; m.own=REAL; c=J['head'][:3,3]+[-.95,1.0,.3]; m.tube(TM(p=c),[((.3+.9*gg)*np.cos(b),(.3+.9*gg)*np.sin(b),0) for b in np.linspace(2.4,3.9,8)],.045*(1-gg)+.005,(.9,.1,.08),3,0,8); m.own=PX
            D.append((sign('hh%d'%(int(hh)*2+int(hh%1>=.5)),[((f'{(int(hh)-1)%12+1}:{"30" if hh%1>=.5 else "00"} '+('AM' if hh<12 else 'PM')),130,(20,26,56) if 8<=hh<19 else (176,28,30),75)],620,150,(250,244,226),1.,30),TM(p=(6.0,4.1,10.2)),1.6,.39))
            q=.18*np.exp(-(t-n(21.42))*6)*np.sin((t-n(21.42))*55) if t>n(21.42) else 0.
            s=smoother(-.3,5.,u); return bigd(t,lerp((8,6.2,48),(8,6.0,46.),s)+shake(t)+[0,q,0],(8,3.35,13.5),30,m,0,D=D,smc=(8,1,14),smr=10,**Lg,**A)
        off=float(sm(n(24.45),n(24.6),t)); w=1-off
        for who,x,z,yaw,sd in (('maa',3.6,14.6,.25,1.3),('wife',6.2,13.2,.05,3.),('kid',8.6,14.8,-.1,2.),('dadi',11.2,13.4,-.2,.7)):
            J=P(m,who,x,z,yaw,t,sd,smile=-.7+1.6*off,browa=.9*w,brow=.4,lid=1.15 if w>.5 else 1.,shR=1.25,elR=1.55,twR=.35,shL=.5+.9*w,elL=1.3*w+.3,openL=1,hx=.12,mopen=.4*w,hz=.04*np.sin(t*24+sd)*w); phone(m,J['handR']@TM(Rx(-1.2),(0,-.08,.05))@np.diag([.34,.34,.34,1.])@TM(Rz(.10*np.sin(t*60)*w)),REAL,(1.,.25,.2) if w>.5 else (.3,.8,.5))
            c=J['head'][:3,3]
            for i in range(3):
                gg=(t*2.4+i/3+sd)%1
                if w>.5: m.own=REAL; m.tube(TM(p=c+[0,1.45+.5*gg,.1]),[((.2+.45*gg)*np.cos(b),(.12+.25*gg)*np.sin(b),0) for b in np.linspace(.6,2.54,8)],.045*(1-gg)+.005,(.9,.1,.08),3,0,8); m.own=PX
        if off>0: P(m,'babu',13.6,11.0-.0,-.5,t,.2,s=2.2,smile=-.9,browa=1.,shR=.3,shL=.3,hx=.3)
        s=smoother(-.3,3.,u); return bigd(t,lerp((7.5,6.0,49.),(7.6,5.8,47.),s)+shake(t),(7.5,2.1,14),30,m,0,smc=(8,1,14),smr=9,**A)
    if k in('lock','late'):
        pay=n(28.95); ul=n(30.9); lt=k=='late'; hr=[n(32.0)+i*.34 for i in range(8)]; nh=sum(t>=a for a in hr); op=float(sm(ul,ul+.25,t))*(not lt); sh=.05*np.sin(t*44)*float(np.exp(-((t-n(27.7))/.25)**2))
        M=TM(Ry(-.10)@Rz(sh),(6.6,3.85,13.0)); m.own=REAL; m.rbox(M,(0,0,0),(2.1,3.7,.18),.32,(.03,.03,.04),2); m.own=PX; lit=op>.5; key='on' if lit else 'off'; D.append((sign('phn'+key,[('UNLOCKED',86,(255,255,255),130)] if lit else [('LOCKED',100,(255,120,100),130),('EMI due',56,(200,205,220),800)],560,1000,(20,120,80) if lit else (24,28,44)),M@TM(p=(0,0,.185)),1.92,3.45))
        dy=drop(t,n(27.55),7,.24); lockshape(m,M@TM(p=(0,-.35+dy,.62)),op,s=1.05) if t>n(27.55) else 0
        if not lt:
            for i in range(9):
                g=(t-pay-i*.07)/.45
                if 0<g<1: rcoin(m,(lerp(11.6,7.8,g),lerp(2.6,3.4,g)+2.0*np.sin(np.pi*g),lerp(16.,13.6,g)),i,t*9+i,r=.34)
            hp=op; P(m,'raju',11.7,16.0,-.65,t,.5,browa=.9*(1-hp),smile=-.6+1.6*hp,mopen=.6*hp,shR=.5+.9*float(sm(pay-.15,pay,t))*(1-hp),abdR=.2+2.*hp,abdL=.2+2.*hp,shL=.5,elR=.4,elL=.5,openR=1,openL=1,y=G+.6*abs(np.sin(t*6))*hp)
        else:
            P(m,'babu',11.4,13.2,-.35,t,.2,smile=-.9,browa=1.,brow=.5,lid=1.2,maw=.35*abs(np.sin(t*5)),shR=.6+.9*abs(np.sin(t*9)),elR=.6,openR=1,shL=.5,elL=1.6)
            for q_,a in enumerate(hr):
                g=float(np.clip((t-a)/.30,0,1))
                if g>0: x1,y1,z1=9.4,G+q_*.2,14.6; m.own=REAL; m.cyl(TM(Ry(q_)@Rx((1-g)*9),(lerp(11.0,x1,g),lerp(3.2,y1,g)+1.6*np.sin(np.pi*g),lerp(14.2,z1,g))),(0,0,0),.75,.19,CG,6,30); m.own=PX
            P(m,'raju',3.0,17.0,.6,t,.5,smile=.8,shR=.5,elR=1.9,shL=.5,elL=1.9,twR=.8,twL=-.8,s=2.3)
        s=smoother(-.3,8.,t-S['lock']); return bigd(t,lerp((8,6.0,47),(8,5.8,45.),s)+shake(t),(7.9,2.9,14),30,m,0,D=D,smc=(8,1,14),smr=9,**A)
    if k=='three':
        rv=n(38.5); 
        if t<rv: # the third card turns out to be a door
            D.append(card(m,8,G+3.4+drop(t,S['three']+.02,7,.28),13,2,.05*np.sin(t*30)*float(sm(n(37.3),n(37.6),t)),1.55)); C_(m,4.4,17.0,.35,t,s=2.3,shL=1.7,elL=.2,abdL=.4,ptL=1); P(m,'raju',11.9,16.4,-.5,t,.5,browa=.6,lid=1.2,shR=.6,shL=.6,elR=1.6,elL=1.6,hx=-.1)
            for i in range(16): an=i*np.pi/8+t*.6; gg=(t*1.1+i*.37)%1; m.own=REAL; m.ell(ID,(8+(2.5+1.4*gg)*np.sin(an),G+3.4+(3.1+1.4*gg)*np.cos(an),13),(.10*(1-gg)+.01,)*3,(1.,.75,.2),3,0,8,6); m.own=PX
            s=smoother(-.2,2.2,u); return bigd(t,lerp((8,5.6,49),(8,5.0,43.),s)+shake(t),(8,2.9,14),30,m,0,D=D,smc=(8,2,14),smr=9,**A)
        pr=n(40.6); fl=float(smoother(pr-.1,pr+.45,t)); sw=.16*np.sin((t-pr)*8.5)*fl
        # caught lying: hung by the heels until every rupee is back
        top=np.array([8.6,11.5,13.]); 
        if fl<.02: P(m,'babu',9.2,13.0,-.35,t,.2,maw=.4+.4*abs(np.sin(t*10)),smile=1.,shR=1.3,elR=.5,openR=1,shL=.8,elL=1.2,lid=.8); 
        else:
            M=TM(Rz(sw),top)@TM(Rz(np.pi*fl),(0,-lerp(11.6,4.4,fl),0))@TM(Ry(-.35*(1-fl)-.0),(0,0,0))@np.diag([S0,S0,S0,1.]); person(m,M,dict(shR=.3+.3*np.sin(t*9),shL=.3-.3*np.sin(t*9),abdR=.5,abdL=.5,elR=.3,elL=.3,openR=1,openL=1,maw=.6+.2*np.sin(t*12),lid=1.3,browa=1.,hipR=.05,hipL=-.05),'babu'); foot=(M@np.array([0,.05,0,1]))[:3]; m.own=INK; m.tube(ID,[foot,lerp(foot,top,.5),top+[0,4,0]],.08,(.5,.45,.4),1,0,10); m.own=PX
        M=TM(Rz(.05),(5.2,5.9,12.2)); board(m,M,1.55,2.0,INK,.05); D.append((sign('pol'+str(t>n(39.6)),[('POLICY',110,(20,26,56),80),('“guaranteed',50,(90,96,120),230),('double money”',50,(90,96,120),300)]+([('LIE',190,(176,28,30),480)] if t>n(39.6) else []),520,640),M@TM(p=(0,0,.01)),1.5,1.9))
        cnt=0
        for i in range(46): # what comes back
            a=pr+.42+i*.062; g=(t-a)/.62
            if g<=0: continue
            c=i%6; l=i//6; x1,z1=6.9+(c%3)*.95,15.0+(c//3)*.95; y1=G+.05+l*.13; sx=8.6+.9*np.sin(i*2.1); 
            if g<1: rcoin(m,(lerp(sx,x1,g),lerp(4.4,y1,g*g),lerp(13.2,z1,g)),t*5+i,(t*10+i),r=.40)
            else: rcoin(m,(x1,y1,z1),i*.6,0,r=.42)
        hp=float(sm(n(42.0),n(42.4),t)); P(m,'raju',4.2,16.6,.6,t,.5,y=G+.6*abs(np.sin(t*6))*hp,browa=.8*(1-hp),smile=-.4+1.4*hp,mopen=.6*hp,shR=.5+.3*(1-hp),elR=.9*(1-hp)+.2,elL=.9*(1-hp)+.2,shL=.5,abdR=.2+2.0*hp,abdL=.2+2.0*hp,openR=1,openL=1)
        s=smoother(-.1,6.,t-rv); return bigd(t,lerp((7.8,6.2,48),(7.8,6.0,46.),s)+shake(t),(7.8,3.0,14),30,m,0,D=D,smc=(8,1.5,14),smr=9,**A)
    if k in('tees','gone'):
        g0=n(48.5); g1=n(52.6); left=30-30*float(np.clip((t-g0)/(g1-g0),0,1)) if t>g0 else 30.; 
        for i in range(30):
            c,l=i%6,i//6; x,y=8+(c-2.5)*1.32,8.2-l*1.22; a=g0+(i+.5)*(g1-g0)/30; f=t-a; ap=pop(t,S['tees']+.05+i*.02,.2)
            if ap<=0: continue
            if f>0: y=y+1.5*f-9*f*f; 
            if y<G-.5: continue
            M=TM(Rx(3*max(f,0))@Rz(1.5*max(f,0)*(-1)**i),(x,y,12+2.5*max(f,0)))@np.diag([ap,ap,1.,1.]); m.own=REAL if f<0 else INK; m.rbox(M,(0,0,0),(.58,.52,.10),.08,((.05,.42,.30) if i<20 else (.95,.55,.05) if i<26 else (.80,.04,.04)),1,3); m.own=PX
            if f<.05: D.append((sign(f'd{i}',[(str(i+1),76,(255,250,235),50)],110,100),M@TM(p=(0,0,.105)),.55,.50))
        cl=float(np.clip((t-n(53.55))/.14,0,1))**2 if k=='gone' else 0.; X=8. # the refund chest
        M=TM(p=(X,G,15.2)); m.own=REAL; m.rbox(M,(0,.62,0),(1.7,.66,1.0),.10,(.42,.20,.07),1); [m.box(M,(sx*1.2,.62,1.0),(.14,.66,.03),GOLD,6) for sx in(-1,1)]; Q=M@TM(Rx(-1.75*(1-cl)),(0,1.28,-1.0)); m.rbox(Q,(0,.18,1.0),(1.74,.20,1.04),.12,(.50,.24,.08),1); [m.box(Q,(sx*1.2,.18,2.03),(.14,.21,.03),GOLD,6) for sx in(-1,1)]
        for i in range(16): m.own=REAL; rcoin(m,(X+1.35*np.sin(i*2.4)*((i*.618)%1),1.22+.05*(i%3)-.12*cl,15.2+.7*np.cos(i*2.4)*((i*.618)%1)),i,.3*np.sin(i),r=.36)
        m.own=PX; go=k=='gone'; P(m,'raju',4.0,16.4,.55,t,.5,browa=.7+.3*go,brow=.4,smile=.1-1.0*go,lid=1.15,shR=.8+.7*go,elR=1.1-.6*go,shL=.8+.7*go,elL=1.1-.6*go,openR=1,openL=1,mopen=.6*go,hx=-.15*(1-go)); P(m,'babu',12.1,14.8,-.4,t,.2,smile=1.,lid=.75 if go else 1.,hx=-.1,shR=.6,shL=.6,elR=2.0,elL=2.0,twR=.9,twL=-.9,hz=.06*np.sin(t*3),maw=.35*abs(np.sin(t*9))*go)
        q=.18*np.exp(-(t-n(53.72))*6)*np.sin((t-n(53.72))*55) if t>n(53.72) else 0.; s=smoother(-.3,8.,t-S['tees']); return bigd(t,lerp((8,6.4,49),(8,6.0,46.),s)+shake(t)+[0,q,0],(8,3.3,13.5),30,m,0,D=D,smc=(8,2,13.5),smr=9.5,**A)
    if k in('save','dele'):
        kn=k=='dele'; counter(m,11.6,12.6,1.2,1.0,2.0) if not kn else 0; m.merge(bankwall())
        if not kn:
            st=float(sm(n(59.0),n(59.5),t)); y=G+3.6+drop(t,n(56.6),8,.26); 
            if t>n(56.5): # the bookmark you tap
                b=1+.10*np.exp(-max(t-n(56.95),0)*6)*np.sin((t-n(56.95))*30)*(t>n(56.95)); M=TM(Ry(.25*np.sin(t*2)),(8,y+2.4,14.4))@np.diag([b,b,1.,1.]); m.own=REAL
                m.rbox(M,(0,.35,0),(1.0,1.15,.18),.10,(1.,.60,.08),1)
                for sg in(-1,1): 
                    for i in range(7): w=1.0*(1-i/7); m.box(M,(sg*(1.0-w/2),-.85-i*.13,0),(w/2,.07,.17),(1.,.60,.08),1)
                m.own=PX
            J=P(m,'raju',5.2,15.6,.75,t,.5,smile=.9,lid=1.,shR=.6+.95*st,elR=1.3-1.15*st,shL=.3,brow=.3,browa=-.2); phone(m,J['handR']@TM(Rx(-1.5+0*st),(0,-.10,.05))@TM(Ry(np.pi*0))@np.diag([.42,.42,.42,1.]),REAL,(1.,.8,.3))
            P(m,'babu',11.4,10.8,-.45,t,.2,lid=1.+.3*st,browa=st,smile=.6-1.5*st,maw=.55*st,shR=.5+1.6*st,shL=.5+1.6*st,elR=1.6,elL=1.6,openR=1,openL=1,lean=-.1*st)
            s=smoother(-.3,5.,u); return bigd(t,lerp((8,5.8,46.5),(8.1,5.6,44.),s)+shake(t),(8,2.9,14),30,m,0,smc=(8,1.5,13.5),smr=9,**A)
        sh=float(np.sin(t*5)); person(m,put_(9.7,15.6,-.42,-1.25,2.9),idle(t,.2,maw=.65*mo('k',t),browa=1.,brow=.7,smile=-.8,lid=1.25*blink(t),hipR=.1,hipL=.1,kneeR=1.65,kneeL=1.65,ankR=.7,ankL=.7,shR=1.25+.06*sh,shL=1.25+.06*sh,elR=1.15,elL=1.15,twR=.62,twL=-.62,hx=-.12,hz=.12*np.sin(t*2.2)),'babu')
        J=P(m,'raju',4.9,16.0,.75,t,.5,smile=1.,lid=.9,shR=.5,elR=2.0,abdR=.2,shL=.2,brow=.3,hx=.10); phone(m,J['handR']@TM(Rx(-1.2),(0,-.10,.05))@np.diag([.40,.40,.40,1.]))
        for i in range(8): gg=(t*1.4+i*.37)%1; m.own=REAL; an=i*.8-2.8; m.ell(ID,(9.5+(1.2+gg)*np.sin(an),3.6+gg-1.5*gg*gg,16.4),(.08,.12,.08),(.55,.8,1.),5,0,8,8); m.own=PX
        s=smoother(-.3,3.,u); return bigd(t,lerp((8,5.4,45),(8.2,5.0,40.),s)+shake(t),lerp((8,2.6,14.5),(8.1,2.3,15),s),30,m,0,smc=(8,1,15),smr=8,**A)
    # end: a new year for everyone
    M=TM(Rx(-.05),(8,6.0,8)); board(m,M,3.9,4.75); D.append((cal('JANUARY','1','2027',True),M@TM(p=(0,0,.012)),3.75,4.6)); C_(m,8,18.5,0,t,s=2.8,smile=1.,shR=1.6,abdR=.9,openR=1,elR=.3,shL=1.6,abdL=.9,openL=1,elL=.3)
    for who,x,z,yaw,sd in (('raju',4.0,16.2,.3,.5),('maa',12.0,16.2,-.3,1.3)): P(m,who,x,z,yaw,t,sd,smile=1.,mopen=.5,abdR=2.2+.3*np.sin(t*7+sd),abdL=.3,openR=1,elR=.2,y=G+.5*abs(np.sin(t*5+sd)))
    s=smoother(-.4,3.,u); return bigd(t,lerp((8,6.4,48),(8,6.8,51),s)+shake(t),(8,3.3,13),30,m,0,D=D,smc=(8,2,13),smr=11,**A)
def bankwall():
    if 'bw' not in FL: q=Mesh(); babubank(q,8,3.); FL['bw']=q.baked()
    return FL['bw']
def overlay(im,t,lang):
    k=name(t); u=t-S[k]; ks=list(S.values()); nx=min([b for b in ks if b>t]+[DUR+9])
    if n(5.9)<t<S['three']: chip(im,'NO. 3: CHECK YOUR POLICY',float(sm(n(6.0),n(6.3),t)*(1-sm(S['three']-.2,S['three'],t))),t)
    if k=='one':
        if t>n(14.7): stamp(im,[('BANNED',120),('forcing insurance with a loan',42)],500,470,t,n(14.7),-.06)
    elif k=='two':
        if t>n(18.0): hud1(im,t,n(18.0),nx,'RECOVERY CALLS ALLOWED ONLY','8 AM to 7 PM',GOLD_,1.1)
    elif k=='rel':
        if t>n(24.5): stamp(im,[('NO CALLS TO',62),('FAMILY OR FRIENDS',74)],500,440,t,n(24.5),-.05,w=780)
    elif k=='lock':
        if t>n(28.9): f=float(np.clip((t-n(29.4))/(n(30.9)-n(29.4)),0,1)); hud2(im,t,n(28.9),nx,'YOU PAID','PENDING EMI','UNLOCK WITHIN',f'{int(60*(1-f)):02d} min' if f<1 else 'DONE',CREAM,GOLD_ if f<1 else GRN,.86)
    elif k=='late': nh=max(1,sum(t>=n(32.0)+i*.34 for i in range(8))); hud2(im,t,S[k],nx,'HOURS LATE',str(nh),'LENDER OWES YOU',inr(250*nh),CREAM,GOLD_,1.,.9+.1*pop(t,n(32.0)+(nh-1)*.34,.2))
    elif k=='three' and t>n(43.5): stamp(im,[('100% MONEY BACK',88),('when mis-selling is proven',42)],500,430,t,n(43.5),-.05,(16,110,70),860)
    elif k in('tees','gone') and t>n(48.4): g0,g1=n(48.5),n(52.6); L=int(np.ceil(30-30*float(np.clip((t-g0)/(g1-g0),0,1)))); hud1(im,t,n(48.4),nx if k=='gone' else nx+9,'DAYS LEFT TO COMPLAIN',str(L),GRN if L>10 else GOLD_ if L>4 else PNK,1.2)
    elif k=='save' and t>n(56.9): hud1(im,t,n(56.9),nx,'IN FORCE FROM','1 JANUARY 2027',GOLD_,1.1)
    if k=='end': endcard(im,t,S['end'],'RBI rules in force from 1 Jan 2027. 30 days applies','where no other complaint window is set.')
    return im
def frame(t,res=(1080,1920),ss=2,lang='en',ui=True):
    im=scene(t,res,ss)
    if ui: im=captions(overlay(im,t,lang),t,CAPS[lang])
    return im
if __name__=='__main__': main(frame)
