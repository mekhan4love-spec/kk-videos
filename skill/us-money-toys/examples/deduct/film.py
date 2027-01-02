from usets import *
import spec as SPEC
SP=SPEC.SP # source start/end (s) of each spoken sentence in vo/n.wav
a_=lambda i:T('n',SP[i][0]); b_=lambda i:T('n',SP[i][1])
def at(i,f): return a_(i)+(b_(i)-a_(i))*f
S=dict(hook=0.,ext=a_(2)-.10,hoop=a_(5)-.10,bill=a_(8)-.10,why=a_(12)-.10,june=a_(13)-.10,reset=a_(18)-.10,free=a_(19)-.10,send=a_(23)-.10,end=END+.10)
name,_=runner(S)
def cp(i,tx,f0=0.,f1=1.): return ('n',SP[i][0]+(SP[i][1]-SP[i][0])*f0,SP[i][0]+(SP[i][1]-SP[i][0])*f1,tx)
CAPS=dict(en=mkcaps([
 ('n',0,SP[0][1],"*Happy New Year.*"),cp(1,"Your health insurance just|*forgot* every dollar",0,.5),cp(1,"you paid toward|your *deductible.*",.5,1),
 cp(2,"Meet *Jake.*"),cp(3,"Good job, good insurance,",0,.45),cp(3,"deductible: *$1,955.*",.45,1),
 cp(4,"So what does it actually|pay for *in January?*"),
 cp(5,"*January 3rd.*"),cp(6,"Driveway basketball."),cp(7,"*One bad landing.*"),
 cp(8,"The ER bill: *$1,200.*"),cp(9,"Is he covered?"),cp(10,"*Sure.*"),cp(11,"He still pays|*all $1,200.*"),
 cp(12,"The deductible is the part|*you pay first,*",0,.5),cp(12,"before insurance pays|for most care.",.5,1),
 cp(13,"So when does insurance|*finally pay?*"),cp(14,"*June.*"),cp(15,"Another bill: *$2,000.*"),
 cp(16,"Jake pays the last *$755*|of his deductible,",0,.55),cp(16,"then *20%* of the rest.",.55,1),cp(17,"Insurance pays *$996.*"),
 cp(18,"And next January, the meter|goes back to *zero.*"),
 cp(19,"So is anything|*free* right now?"),cp(20,"*Yes.*"),cp(21,"Your yearly *checkup* and many|screenings are *free* in network,",0,.6),cp(21,"even before|the deductible.",.6,1),
 cp(22,"Book yours *this week,*",0,.45),cp(22,"before a surprise bill|*books you.*",.45,1),
 cp(23,"Send this to the friend|who says *\"I'm covered\"*",0,.5),cp(23,"and hasn't seen a doctor|in *three years.*",.5,1)]))
D_=1955.
NAVY=(20,40,80); GREY=(80,90,100); DARK=(20,30,40); RED_=(176,28,30); GREEN_=(20,110,70)
ERB=lambda:sign('erb',[('EMERGENCY DEPARTMENT',42,NAVY,70),('Date of service  01/03/2027',28,GREY,135),('Exam, X-ray, ankle brace',34,DARK,215),('Insurance price          $1,200.00',34,DARK,290),('Plan paid                       $0.00',34,DARK,352),('Applied to deductible   $1,200.00',30,GREY,414),('YOU OWE         $1,200.00',48,RED_,505),('EXAMPLE BILL',24,GREY,585)],760,640)
JUNB=lambda:sign('junb',[('HOSPITAL OUTPATIENT CENTER',38,NAVY,70),('Date of service  06/14/2027',28,GREY,130),('Insurance price          $2,000.00',34,DARK,205),('Rest of deductible          $755.00',32,DARK,265),('Your 20% coinsurance    $249.00',32,DARK,322),('Plan paid                     $996.00',34,GREY,385),('YOU OWE         $1,004.00',48,RED_,480),('EXAMPLE BILL',24,GREY,560)],760,620)
CHKB=lambda:sign('chkb',[('PREVENTIVE VISIT',44,NAVY,70),('Yearly checkup, in-network',32,DARK,150),('Before deductible: covered',32,DARK,215),('YOU OWE              $0.00',52,GREEN_,320),('Most plans. Check yours.',26,GREY,400)],760,460)
CAL=lambda mo,d,y,key:sign('cal'+key,[(mo,56,(250,250,250),60),(d,200,(20,26,40),245),(y,44,GREY,400)],560,460)
CALBG=lambda:sign('calbg',[],560,460,(250,248,242))
def paper(m,M,w,h,own=REAL): o=m.own;m.own=own; m.rbox(M,(0,0,-.05),(w,h,.05),.04,(.97,.97,.95),0); m.own=o
def calendar(m,M,mo,d,y,key,D):
    paper(m,M,1.55,1.3); m.own=REAL; m.box(M,(0,1.02,.01),(1.5,.24,.02),(.78,.10,.10),1); m.own=PX
    for sx in (-.9,.9): m.tube(M,[(sx,1.3,.02),(sx,1.45,.05)],.04,(.3,.3,.3),6,0,6)
    D.append((CAL(mo,d,y,key),M@TM(p=(0,0,.03)),1.50,1.23))
def easel(m,x,z,h=4.0):
    m.own=REAL
    for sx in (-.7,.7): m.tube(ID,[(x+sx,G0_,z+.3),(x+sx*.4,G0_+h+1.2,z-.1)],.07,(.45,.30,.16),1,0,8)
    m.tube(ID,[(x,G0_,z-1.0),(x,G0_+h+1.0,z-.15)],.07,(.45,.30,.16),1,0,8); m.own=PX
def stack(m,x,z,k,own=REAL,h=.2,r=.6):
    for i in range(int(np.ceil(k))):
        f=min(1,k-i); c=CG if own==REAL else (.6,.58,.5); o=m.own;m.own=own; m.cyl(TM(Ry(i*.6),(x,G0_+i*h,z)),(0,0,0),r,h*.93*f,c,6 if own==REAL else 1,30); m.own=o
def bub(im,t,a,b,rows,x,y,col=(16,110,70),w=560):
    if a<=t<=b: bubble(im,rows,x,y,t,a,w,col,b)
# ----------------------------------------------------------------- scenes
def scene(t,res,ss):
    k=name(t); A=dict(res=res,ss=ss); u=t-S[k]; m=bare(); D=[]
    if k=='hook':
        # New Year: the meter was full at $1,955 on Dec 31; on "forgot" it drains to zero
        dr=float(smoother(at(1,.25),at(1,.62),t)); flip=float(sm(at(0,.3),at(0,.9),t))
        gauge(m,8,13.2,D_*(1-dr),H=6.4)
        easel(m,11.9,11.6); Mc=TM(Rx(-.12)@Ry(-.25),(11.9,4.5,11.9)); calendar(m,Mc,'DECEMBER' if flip<.5 else 'JANUARY','31' if flip<.5 else '1','2026' if flip<.5 else '2027','a' if flip<.5 else 'b',D)
        sad=float(sm(at(1,.45),at(1,.8),t)); ch=1-sad
        J=P(m,'jake',4.7,15.6,.40,t,.5,smile=1.-1.6*sad,browa=sad,shR=.4+2.2*ch,shL=.4+2.2*ch*float(t<.2 or ch>.5),elR=.3,elL=.3,openR=1,openL=1,s=2.3,y=G0_+.25*abs(np.sin(t*7))*ch); hat(m,J)
        J=P(m,'mia',11.0,16.8,-.45,t,.2,smile=1.-1.6*sad,browa=sad,shL=.4+2.0*ch,elL=.4,openL=1,s=2.2,y=G0_+.25*abs(np.sin(t*7+1))*ch); hat(m,J,(.30,.60,.95))
        confetti(m,t,1,15,11,18,top=12.,n=int(80*(1-.9*sad)))
        s=smoother(-.3,b_(1)+.3,t); return bigd(t,lerp((8,10.2,47),(8,9.2,43),s)+shake(t),lerp((8,3.6,14),(8,3.4,14.2),s),33,m,0,D=D,smc=(8,1,14),smr=12,**A)
    if k=='ext':
        yard(m); suburb(m,TM(p=(0,0,0))); hoop(m,17.6,4.9); mailbox(m,15.0,10.6); suv(m,TM(Ry(.0),(20.4,0,6.0)),col=(.18,.30,.45))
        wv=float(sm(a_(2),a_(2)+.4,t))
        J=P(m,'jake',10.6,10.4,.2,t,.5,shR=.5+2.0*wv,elR=.4+.4*np.sin(t*8)*wv,openR=1,smile=1.,s=2.5)
        P(m,'mia',8.4,10.2,.3,t,.2,smile=.9,shL=.5,s=2.4,lookx=.5)
        m.own=REAL; ccard(m,J['handL']@TM(Rx(np.pi/2)@Rz(.0),(0,-.12,.05))@np.diag([.18,.18,.18,1.]),col=(.10,.45,.55)); m.own=PX
        s=smoother(-.3,b_(4)-S['ext'],u); return bigd(t,lerp((9.8,6.6,41),(10.6,5.6,35),s)+shake(t),lerp((9.8,3.4,6),(10.6,3.0,7),s),40,m,0,smc=(8,0,5),smr=20,**A)
    if k=='hoop':
        # driveway basketball, January 3rd: a jump shot and a bad landing
        yard(m); suburb(m,TM(p=(0,0,0))); hoop(m,17.6,4.9); suv(m,TM(Ry(.0),(22.2,0,8.6)),col=(.18,.30,.45))
        j0=at(6,.3); land=at(7,.35); jp=hop(t,j0,1.8,land-j0)
        fall=float(sm(land,land+.35,t))
        bx=np.interp(t,[j0,land],[19.2,18.0]); by=G0_+4.6+jp+ (np.interp(t,[j0,land],[0,3.5])*(1-np.interp(t,[j0,land],[0,1]))*1.6 if j0<t<land else 0)
        if t<j0: by=G0_+1.4+abs(np.sin(t*7))*1.2; bx=19.6
        if t>land: bx=17.9+ (t-land)*1.5; by=G0_+.42+abs(np.sin((t-land)*6))*max(0,1.5-(t-land)*1.2)
        ball(m,(bx,by,10.0 if t<land else 10.5))
        if fall<1:
            J=P(m,'jake',19.6,10.0,-.2,t,.5,y=G0_+jp,shR=.6+2.6*float(t>j0-.2),shL=.6+2.6*float(t>j0-.2),elR=.5,elL=.5,kneeR=.5*float(t<j0),kneeL=.5*float(t<j0),lean=fall*.8,smile=.8-1.8*fall,browa=fall,s=2.4)
        else:
            J=sit(m,'jake',19.6,10.2,G0_+.35,-.2,dict(hipR=1.4,hipL=1.4,kneeR=.2,kneeL=1.4,shR=.8,elR=1.2,smile=-1.,browa=1.,mopen=.6),s=2.4)
        run=float(sm(land+.1,land+.9,t)); P(m,'mia',np.interp(run,[0,1],[14.4,16.8]),10.6,.4,t,.2,smile=-.8*run,browa=run,s=2.3,**walk(t*12,.35*run,.5*run))
        s=smoother(-.3,b_(7)-S['hoop'],u); return bigd(t,lerp((16.5,6.2,35),(17.6,4.8,30),s)+shake(t,.03+.10*float(sm(land,land+.1,t)*(1-sm(land+.1,land+.4,t)))),lerp((17.5,4.8,6),(18.0,3.2,8),s),40,m,0,smc=(18,0,8),smr=14,**A)
    if k=='bill':
        # the ER, then the bill lands: plan paid $0
        m.box(ID,(8,-.12,8),(20,.06,16),(.52,.53,.55),0); hospital(m,TM(p=(8,0,2.5)))
        for i in range(-3,4): m.box(ID,(8+i*2.6,-.055,12.5),(.06,.004,1.6),(.95,.95,.92),0)
        m.own=REAL; m.box(TM(p=(8,3.62,7.2)),(0,0,0),(2.5,.42,.06),(.75,.08,.08),1); m.own=PX; D.append((sign('ems',[('EMERGENCY',64,(255,255,255),45)],600,90),TM(p=(8,3.62,7.27)),2.3,.35))
        a=float(sm(at(8,.35),at(8,.65),t)); M=TM(Rz(-.03)@Rx(-.05),(8,4.2-9*(1-a),14.5)); paper(m,M,2.7,2.27)
        if a>0: D.append((ERB(),M@TM(p=(0,0,.01)),2.6,2.19))
        J=sit(m,'jake',4.4,17.0,G0_+.35,.5,dict(hipR=1.4,hipL=1.4,kneeR=.2,kneeL=1.2,shR=.5+1.6*float(sm(a_(9),a_(9)+.3,t)),elR=.6,smile=-.3,browa=.6),s=2.0); brace(m,J,'R')
        ins=float(sm(a_(10),a_(10)+.3,t)); P(m,'officer',11.6,17.2,-.45,t,.3,smile=1.,shR=.4+2.0*ins,elR=.3,openR=1,s=2.0,y=G0_+.3*hop(t,a_(10),1.,.4))
        s=smoother(-.3,b_(11)-S['bill'],u); return bigd(t,lerp((8,6.5,42),(8,5.6,40),s)+shake(t),lerp((8,4.0,6),(8,4.1,13),s),37,m,0,D=D,smc=(8,1,12),smr=12,**A)
    if k=='why':
        # Jake's coins go into the meter: $1,200 of $1,955
        f=float(smoother(at(12,.1),at(12,.6),t)); gauge(m,8,13.2,1200*f,H=6.4); stack(m,5.9,15.6,12*(1-f),REAL,.2,.6)
        J=P(m,'jake',4.4,16.4,.45,t,.5,smile=-.3,browa=.5,s=2.2); brace(m,J,'R')
        P(m,'officer',11.7,16.4,-.45,t,.3,smile=1.,shL=1.0,elL=1.5,s=2.1)
        s=smoother(-.3,b_(12)-S['why'],u); return bigd(t,lerp((8,9.6,46),(8,8.8,43),s)+shake(t),(8,3.5,14),33,m,0,smc=(8,1,14),smr=12,**A)
    if k=='june':
        # June: $2,000. $755 fills the meter, then 20% Jake, 80% the plan
        g1=float(smoother(at(16,.05),at(16,.45),t)); gauge(m,7.0,12.2,1200+755*g1,H=6.4)
        a=float(sm(a_(15),a_(15)+.35,t)*(1-sm(at(16,.0),at(16,.15),t))); M=TM(Rz(.02)@Rx(-.05),(8,4.2-9*(1-a),16.0));
        if a>0: paper(m,M,2.7,2.2); D.append((JUNB(),M@TM(p=(0,0,.01)),2.6,2.13))
        c1=float(smoother(at(16,.6),at(16,1.),t)); c2=float(smoother(a_(17),at(17,.7),t))
        stack(m,9.8,12.6,2.49*c1,REAL,.2,.55); stack(m,11.4,12.6,9.96*c2,INK,.2,.55)
        J=P(m,'jake',4.4,16.0,.45,t,.5,smile=-.2+.9*c2,s=2.1); brace(m,J,'R')
        P(m,'officer',12.9,11.4,-.5,t,.3,smile=.4-1.2*c2,browa=c2,shR=.4+1.0*c2,elR=.9,s=2.05)
        s=smoother(-.3,b_(17)-S['june'],u); return bigd(t,lerp((8.6,9.6,47),(8.6,9.2,45.5),s)+shake(t),(8.6,3.0,13),35,m,0,D=D,smc=(8,1,14),smr=12,**A)
    if k=='reset':
        dr=float(smoother(at(18,.45),at(18,.9),t)); gauge(m,8,13.2,D_*(1-dr),H=6.4)
        easel(m,11.9,11.6); Mc=TM(Rx(-.12)@Ry(-.25),(11.9,4.5,11.9)); calendar(m,Mc,'JANUARY','1','2028','c',D)
        J=P(m,'jake',5.2,15.6,.40,t,.5,smile=-.2-.8*dr,browa=dr,shR=.5,s=2.3); hat(m,J)
        confetti(m,t,1,15,11,18,top=12.,n=25,seed=9)
        s=smoother(-.3,b_(18)-S['reset'],u); return bigd(t,lerp((8,9.6,45),(8,9.0,42),s)+shake(t),(8,3.5,14),33,m,0,D=D,smc=(8,1,14),smr=12,**A)
    if k=='free':
        # the doctor's office: the yearly checkup, $0
        m.own=REAL; m.box(ID,(8,-.1,12),(12,.05,9),(.82,.84,.86),7); m.box(ID,(8,4.5,5.2),(12,4.7,.1),(.78,.86,.88),0); m.own=PX
        sash_z(m,12.6,1.3,2.4,5.4,5.32); m.own=REAL; m.rbox(ID,(2.6,3.6,5.45),(1.0,1.3,.12),.04,(.85,.86,.88),1); m.own=PX
        exam_table(m,6.0,11.0); J=sit(m,'jake',6.0,11.2,2.05,.1,dict(smile=.5+.5*float(t>a_(20)),shR=.5,elR=.5),s=2.1)
        P(m,'drb',9.6,12.4,-.5,t,.3,smile=.9,shR=.4+1.4*float(sm(a_(20),a_(20)+.3,t)),elR=.5,openR=1,s=2.15)
        a=float(sm(a_(21),a_(21)+.35,t)); M=TM(Rz(-.02)@Rx(-.05),(8.6,6.9-9*(1-a),13.6))
        if a>0: paper(m,M,2.2,1.34); D.append((CHKB(),M@TM(p=(0,0,.01)),2.1,1.28))
        s=smoother(-.3,b_(22)-S['free'],u); return bigd(t,lerp((8,7.6,41),(8,7.2,38),s)+shake(t),(8,4.6,12),36,m,0,D=D,smc=(8,1,11),smr=12,**A)
    # send: the street; Mia points at the friend who "is covered"
    yard(m); suburb(m,TM(p=(0,0,0))); hoop(m,17.6,4.9); mailbox(m,15.0,10.6)
    pt=float(sm(at(23,.25),at(23,.45),t))
    J=P(m,'jake',6.8,10.4,-.2,t,.5,shR=1.2,elR=1.5,s=2.3,smile=.9); brace(m,J,'R')
    P(m,'mia',8.6,10.7,-.4,t,.2,shL=1.6*pt,elL=.1,ptL=1,abdL=.2,smile=1.,s=2.2)
    P(m,'sam',12.6,10.2,-.3,t,.4,shR=2.2,elR=.5,openR=1,smile=1.,s=2.3,browa=-.3)
    m.own=REAL; ball(m,(13.3,G0_+.42,11.0)); m.own=PX
    s=smoother(-.4,END-S['send']+2.,u); return bigd(t,lerp((9.6,5.8,33),(9.8,7.2,35),s)+shake(t),lerp((9.6,2.8,7),(9.8,2.6,6),s),38,m,0,smc=(9,0,7),smr=18,**A)
def overlay(im,t,lang):
    k=name(t); ks=list(S.values()); nx=min([b for b in ks if b>t]+[DUR+9])
    if at(4,.2)<t<at(20,.4): chip(im,'WHAT DOES IT PAY IN JANUARY?',float(sm(at(4,.2),at(4,.4),t)*(1-sm(at(20,.2),at(20,.4),t))),t)
    if k=='hook':
        dr=float(smoother(at(1,.25),at(1,.62),t)); hud1(im,t,-1,nx,'PAID TOWARD YOUR DEDUCTIBLE',usd(D_*(1-dr)),GOLD_ if dr<.99 else PNK,1.+.1*pop(t,at(1,.62)))
        if t>at(1,.55): pill(im,'IF YOUR PLAN YEAR STARTS JAN 1',500,505,float(sm(at(1,.55),at(1,.7),t)))
    elif k=='ext':
        hud2(im,t,S[k],nx,'DEDUCTIBLE','$1,955','PLAN PAYS IN JAN.','?' if t>a_(4) else '...',GOLD_,CREAM)
        pill(im,'AVERAGE SINGLE DEDUCTIBLE, JOB PLANS (KFF 2026)',500,505,float(sm(at(3,.4),at(3,.6),t)))
    elif k=='hoop': pill(im,'SUNDAY, JANUARY 3',500,345,float(sm(S[k],S[k]+.25,t)))
    elif k=='bill':
        bub(im,t,a_(9),at(10,.2),(('JAKE',30,(190,40,30)),("I'm covered, right?",60,(20,26,56))),330,420,(200,40,30),520)
        bub(im,t,a_(10),nx,(('HIS INSURANCE',30,(90,100,110)),("Sure! You pay it all.",56,(20,26,56))),660,560,(90,100,110),560)
    elif k=='why':
        f=float(smoother(at(12,.1),at(12,.6),t)); hud2(im,t,S[k],nx,'DEDUCTIBLE MET',usd(1200*f),'STILL TO GO',usd(D_-1200*f),GOLD_,PNK)
        pill(im,'FULL METER = $1,955',500,505,float(sm(S[k]+.2,S[k]+.4,t)))
    elif k=='june':
        if t<at(16,.55): hud2(im,t,S[k],at(16,.6),'JUNE BILL','$2,000','DEDUCTIBLE LEFT',usd(755*(1-float(smoother(at(16,.05),at(16,.45),t)))),CREAM,PNK)
        else: hud2(im,t,at(16,.55),nx,'JAKE PAYS','$1,004' if t>at(16,.9) else '$755','PLAN PAYS',usd(996*float(smoother(a_(17),at(17,.7),t))),GOLD_,CREAM)
        if t>at(16,.55): pill(im,'20% COINSURANCE (EXAMPLE)  |  1 COIN = $100',500,505,float(sm(at(16,.55),at(16,.7),t)))
    elif k=='reset': hud1(im,t,S[k],nx,'PAID TOWARD YOUR DEDUCTIBLE',usd(D_*(1-float(smoother(at(18,.45),at(18,.9),t)))),GOLD_)
    elif k=='free':
        if t>at(21,.5): stamp(im,(('FREE',100),('IN-NETWORK',40)),850,540,t,at(21,.5),-.12,GREEN_,430)
        if t>a_(22): pill(im,'BOOK YOUR CHECKUP THIS WEEK',500,345,float(sm(a_(22),a_(22)+.25,t)))
    if k=='end' or t>=S['end']: endcard(im,t,S['end'],'Example: $1,955 deductible (KFF 2026 avg, single), 20% coinsurance,','in-network prices. Plans and plan years differ: check yours.')
    return im
def frame(t,res=(1080,1920),ss=2,lang='en',ui=True):
    im=scene(t,res,ss)
    if ui: im=captions(overlay(im,t,lang),t,CAPS[lang])
    return im
if __name__=='__main__': main(frame)
