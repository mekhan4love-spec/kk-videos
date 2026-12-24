from snd import *
import film as F
S=F.S;n,r,k,m_=F.n,F.r,F.k_,F.m_
LAM=[74,None,72,71,None,69,71,None,67,None,None,66,67,None,None,None] # the bangles' tune
F_=[67,None,None,70,None,None,67,None,72,None,70,None,67,None,65,None]
def tune(t0,seq,st,inst,g,d=1.2,tr=0): [add(mus,inst(q+tr,d),t0+i*st,g,.15*(-1)**i) for i,q in enumerate(seq) if q]
def run():
    # 1 hook: bangles ring, a heartbeat, and the sum gets paid month by month
    add(fx,ding(91,1.6),.02,.16);add(fx,ding(86,1.6),.10,.11);add(mus,bassn(43,1.2),.02,.34);add(mus,dha(),.02,.42)
    add(mus,pad((55,62,67,70),7.2),0.,.11); groove(.55,S['msg']-.1,104,.62,[67,None,70,None,None,67,None,None,65,None,67,None,None,None,62,None],1.,1,.6)
    g=n(1.45);add(fx,whoosh(.45,.6),g,.16);sl=n(2.0)+.15;add(fx,thud(62,.5),sl,.5);add(fx,tilec(1),sl+.03,.3);add(fx,ding(79,.9),sl-.25,.07)
    for i in range(4): a=n(2.15)+i*.24+.22;add(fx,coinc(i,.6),a,.13);add(mus,marim(67+(0,3,7,12)[i],.4),a,.12)
    a=n(4.83);add(fx,buzz(.32),a-.05,.12);add(fx,buzz(.32),a+.42,.12);add(fx,ding(84,.7),a,.12);b=n(5.0);add(fx,thud(44,1.1),b,.5);add(wet,rev(thud(50,.5)),b,.7)
    for i in range(3): add(mus,heart(),n(7.0)-.1+i*.85,.42)
    add(mus,pad((43,50,55,58),3.4,900),n(7.0)-.2,.12)
    # 2 whose fault
    for i,q in enumerate((62,None,65,None,63,None,58)): 
        if q:add(mus,pluck(q,1.1),S['galti']+.2+i*.27,.10)
    a=k(1.35);add(fx,slide(1500,500,.5),a,.04)
    for i in range(10): add(fx,tilec(i),a+.45+i*.07,.06,.3)
    for i,q in enumerate((55,54,53,50)): add(mus,tuba(q-12,.22 if i<3 else .6),k(1.8)+i*.21,.13)
    # 3 wait
    o=S['open'];add(fx,whoosh(.35,.7),o-.1,.16);q=tt(.16);[add(wet,rev(np.sin(2*np.pi*np.cumsum(900*(1+1.2*q/.12))/sr)*np.exp(-q*30)),o+.32+d,.35) for d in(0,.14)]
    a=n(10.55)+.26;add(fx,thud(48,.8),a,.55);groove(a+.05,S['tula']-.05,112,.72,F_,1.,1,.9)
    for i in range(7): add(fx,tilec(2),n(11.4)+i*.13,.05,.3)
    a=n(13.35);add(fx,ding(88,1.8),a,.15);add(fx,whoosh(.6,.4,800,8000),a-.15,.10)
    for i in range(26): add(fx,coinc(i,.6),n(13.45)+i*.075+.68,.05,.2+.5*rng.random())
    # 4 the scale: plucked, even-handed
    groove(S['tula'],S['crash']-.05,108,.66,RIFF,.8,1,.8);a=n(17.6);add(fx,thud(70,.5),a,.36);add(fx,ding(86,1.3),a,.15)
    for i in range(24): add(fx,coinc(i,.35),n(20.3)-.10+i*.042+.28,.055,.45);
    for i in range(12): add(mus,marim(55+i,.25),n(20.3)+.15+i*.084,.05,.4)
    # 5 the fall: everything stops, then the floor goes
    c=n(24.25);add(fx,slide(1600,90,1.05),c-.10,.12);add(fx,thud(36,1.6),c+.55,.85);add(wet,rev(thud(48,.6)),c+.55,1.1)
    for i in range(22): add(fx,tilec(i),c+.035*i+.75,.05,-.5)
    add(fx,stampf(),n(25.8)+.12,.36);[add(mus,heart(),S['crash']+.02+i*.62,.40) for i in range(1)]
    add(mus,pad((41,48,53,56),3.6,800),n(25.0),.12)
    a=S['same'];[add(mus,marim(q,.5),a+.1+i*.29,.10,.3*(-1)**i) for i,q in enumerate((62,65,69,65,62,65,68,65,62,60)) ];add(fx,coinc(1,.5),n(28.3),.08)
    for i in range(10): add(fx,tilec(9-i),n(30.3)+i*.075,.07)
    add(mus,tuba(38,.9),n(31.2),.14)
    a=S['tilt'];add(fx,slide(300,900,.5),a,.05);add(fx,boing(.5,180,420),a+.15,.11);groove(a+.1,S['rule']-.05,120,.7,RIFF2,1,1,1)
    # 6 the rule
    a=S['rule'];groove(a+.1,n(43.3)-.1,112,.62,RIFF,.8,1,.9)
    for i in range(22): add(fx,coinc(i,.25),a+.1+i*.036,.035,-.4);add(fx,coinc(i+3,.25),a+.4+i*.04,.035,.4)
    l=n(41.0);add(fx,whoosh(.3,.8),l-.32,.18);add(fx,thud(58,.6),l,.45);add(fx,stampf(),l,.2)
    for i in range(6): add(fx,tilec(1),n(41.9)+i*.085,.07,.4)
    for i in range(5): add(fx,whoosh(.4,.6,500,3000),n(43.4)+.09*i,.05);add(fx,thud(90,.3),n(43.4)+.09*i+.48,.22);add(fx,coinc(i,.6),n(43.4)+.09*i+.48,.09)
    for i,q in enumerate((58,57,56,51)): add(mus,tuba(q-12,.22 if i<3 else .7),n(45.0)+i*.22,.14)
    # 7 five and a half crore: opens out
    a=S['crore'];add(fx,whoosh(3.4,.75,150,2600),a+.1,.16);add(mus,pad((43,50,55,58,62),6.2,1500),a,.17)
    ts=np.cumsum(np.linspace(.32,.035,46));ts=ts[ts<4.6]
    for i,q in enumerate(ts): add(fx,ding(79+(0,3,7,10)[i%4],.35),a+.4+q,.035,rng.uniform(-.8,.8))
    for i in range(22): add(mus,dha(),a+.15+i*.256,.10+.012*i)
    add(fx,thud(38,1.2),n(49.5),.5)
    # 8 three things
    a=S['teen'];groove(a+.05,S['r3']-.05,116,.78,RIFF2,1,1,1)
    for i in range(3): b=n(55.6)+i*.24+.16;add(fx,thud(74-8*i,.4),b,.34,-.4+.4*i);add(mus,marim(67+4*i,.5),b,.13)
    a=n(57.95);add(fx,slide(500,300,.25),S['r1']+.05,.05);add(fx,whoosh(.25,.8),a-.25,.2);add(fx,stampf(),a,.55);add(wet,rev(tilec(3)),a+.03,.6)
    for i in range(14): add(fx,coinc(i,.3),S['r2']+.3+i*.06,.045)
    a=n(63.5);add(fx,noise(.8,200,1800,lambda t:np.sin(np.pi*t)**.7)/3.4,a,.12);add(fx,noise(.6,200,1800,lambda t:np.sin(np.pi*t)**.7)/3.4,n(65.6),.12);add(fx,coinc(5,1.2),n(66.0),.14);[add(mus,marim(q,.6),n(66.0)+i*.07,.10) for i,q in enumerate((67,71,74,79))]
    # 9 that rule
    a=S['r3'];add(fx,ding(91,1.8),n(68.0),.15);groove(a+.05,n(70.8)-.05,112,.55,F_,.8,1,.7);add(fx,stampf(),n(69.4)+.14,.36)
    for i in range(7): b=n(71.6)+i*.33;add(fx,noise(.16,900,6000,lambda t:np.sin(np.pi*t))/3,b-.04,.13,-.4);add(mus,marim(62+i,.3),b,.12);add(mus,dha(),b,.16+.03*i)
    a=S['late'];groove(a,S['babu']-.1,124,.95,RIFF2,1.1,1,1.2)
    for q in range(9):
        b=n(75.3)+q*.42
        if b>S['babu']-.3: break
        for i in range(5): add(fx,coinc(i+q,.45),b+.03*i+.42,.075,-.3)
        add(mus,marim(67+q,.4),b+.42,.10)
    add(fx,stampf(),n(78.0)+.14,.36)
    # 10 he runs
    a=S['babu'];[add(mus,tuba(q-12,.3),a+.1+i*.24,.10) for i,q in enumerate((62,61,60,59,58))];b=k(5.45);groove(b,k(7.5),150,.9,None,1.1,1,1.2,2,double=True);add(fx,slide(300,1400,.35),b-.05,.06)
    for i in range(9): add(fx,tilec(i%4),b+.05+i*.10,.09)
    add(fx,ding(90,1.2),b+.1,.10)
    # 11 home. nothing but strings and the bangles' own ring
    a=S['maa'];P_=((43,55,59,62),(40,55,59,64),(48,55,60,64),(50,54,57,62));d=(S['cta']-a+.2)/4
    for i,q in enumerate(P_): add(mus,pad(q,d+.8,1700),a-.1+i*d,.20)
    tune(a+.15,[None,None,74,None,72,71,None,69,71,None,67,None,None,69,71,None,74,None,None,79],.265,lambda q,d:pluck(q,1.6),.11)
    b=m_(5.9);[add(fx,ding(q,1.9),b+i*.09,.10,.2*(-1)**i) for i,q in enumerate((91,95,98,86))]
    a=S['cta'];groove(a+.05,S['end']-.05,116,.72,RIFF2);e=S['end']
    for i,q in enumerate((67,71,74,79,83)): add(mus,pluck(q,1.4),e+i*.09,.15,-.4+.2*i);add(mus,marim(q,1.0),e+i*.09,.10)
    add(mus,dha(),e,.40);add(mus,bassn(43,1.2),e+.36,.30);add(mus,dha(),e+.36,.4);add(fx,ding(91,1.6),e+.72,.10);add(fx,ding(95,1.6),e+.84,.08)
if __name__=='__main__': run();save()
