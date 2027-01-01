from usets import *
n=lambda s:T('n',s)
S=dict(hook=0.,ext=n(7.25)-.10,stmt=n(11.4)-.10,split=n(14.95)-.12,trick=n(19.1)-.10,long=n(22.7)-.10,twice=n(27.75)-.10,box=n(31.95)-.10,fix=n(38.9)-.10,send=n(44.3)-.10,end=END+.10)
name,_=runner(S)
CAPS=dict(en=mkcaps([
 ('n',0,2.9,"*$1,240* of Christmas."),('n',3.3,4.45,"Pay only the *minimum*"),('n',4.6,6.95,"and you're still paying|for it in *2034.*"),
 ('n',7.35,9.35,"The way out is printed|*on your bill.*"),('n',9.6,11.1,"Where? *At the end.*"),
 ('n',11.5,12.75,"Mia's first *minimum:*"),('n',13.0,14.4,"just over *$35.*"),
 ('n',15.0,17.3,"But *$23* goes to *interest.*"),('n',17.55,18.85,"*$12* to Christmas."),
 ('n',19.15,20.0,"*The trick:*"),('n',20.0,22.5,"as the balance shrinks,|so does the *minimum.*"),
 ('n',22.75,24.35,"*7 years, 8 months.*"),('n',24.6,27.5,"*$2,475* paid."),
 ('n',27.8,29.4,"Christmas, *twice.*"),('n',29.5,30.55,"Once for *the kids.*"),('n',30.7,31.75,"Once for *the bank.*"),
 ('n',32.0,32.85,"*The way out:*"),('n',32.9,34.85,"the *Minimum Payment|Warning* box."),('n',35.0,37.1,"It shows a|*36-month* payment."),('n',37.25,38.55,"About *$48.*"),
 ('n',38.95,39.95,"Pay that *monthly.*"),('n',40.05,41.6,"Done in *3 years.*"),('n',41.8,44.1,"*$762* kept."),
 ('n',44.35,46.8,"Send this to whoever did|the *Christmas shopping.*")]))
APR='22.36%'
PAYS=[35.51,35.18,34.86,34.53,34.21,33.90,33.58,33.27,32.96,32.66,32.36,32.06,31.79]
def sched(k): # minimum payment of month k (1..92), from sums.py
    import numpy as _n
    return float(_n.interp(k,[1,6,12,24,33,36,91,92],[35.51,33.76,31.79,28.18,25.3,25.0,25.0,22.22]))
GIFTS=[(-2.2,.9,.75,.6,.65,(.85,.10,.10),(.95,.85,.30),.3),(-.6,1.9,.6,.85,.55,(.12,.42,.20),(.95,.92,.90),-.2),(1.5,1.7,.8,.5,.7,(.15,.35,.80),(.95,.80,.25),.5),
       (2.6,.4,.55,.55,.55,(.95,.80,.20),(.80,.10,.10),.1),(.6,-.6+3.0,.9,.45,.6,(.55,.20,.65),(.95,.95,.95),-.4),(-2.6,2.6,.55,.45,.5,(.95,.95,.92),(.80,.10,.10),.7),
       (3.0,2.5,.6,.7,.5,(.85,.10,.10),(.12,.42,.20),-.3),(-1.3,3.5,.7,.4,.5,(.15,.35,.80),(.95,.95,.95),.2),(1.9,3.6,.5,.35,.45,(.12,.42,.20),(.95,.80,.25),0.)]
def pile(m,cx,cz,f=1.,own_of=None,s=1.):
    """the gift pile; own_of(i) -> REAL/INK per gift"""
    for i,(dx,dz,w,h,d,c,r,y) in enumerate(GIFTS): gift(m,cx+dx*s,cz+dz*s,w*s,h*s,d*s,c,r,own_of(i) if own_of else REAL,y)
def bub(im,t,a,b,rows,x,y,col=(16,110,70),w=560):
    if a<=t<=b: bubble(im,rows,x,y,t,a,w,col,b)
def stack(m,x,z,k,own=REAL,h=.2,r=.95,drop_=None):
    for i in range(int(np.ceil(k))):
        f=min(1,k-i); c=CG if own==REAL else (.6,.58,.5); o=m.own;m.own=own; m.cyl(TM(Ry(i*.6),(x,G0_+i*h,z)),(0,0,0),r,h*.93*f,c,6 if own==REAL else 1,30); m.own=o
def paper(m,M,w,h,own=REAL): o=m.own;m.own=own; m.rbox(M,(0,0,-.05),(w,h,.05),.04,(.97,.97,.95),0); m.own=o
STMT=lambda:sign('stmt1',[('HOLIDAY REWARDS CARD',40,(20,40,80),70),('Statement closing date 01/05/2027',28,(80,90,100),140),('New balance                $1,240.00',40,(20,30,40),250),('Minimum payment due       $35.51',44,(176,28,30),350),('Payment due date            02/01/2027',36,(20,30,40),450),('Purchase APR                    22.36%',36,(20,30,40),540)],760,720)
WARN=lambda:sign('warn',[('Minimum Payment Warning: If you make only',30,(20,20,20),50),('the minimum payment each period, you will pay',30,(20,20,20),92),('more in interest and it will take you longer',30,(20,20,20),134),('to pay off your balance.',30,(20,20,20),176),
  ('If you pay...          Payoff in      Total paid',28,(80,90,100),256),('Only the minimum       8 years         $2,475',36,(176,28,30),330),('$48                        3 years        $1,713',40,(20,110,70),420),('                          (Savings = $762)',32,(20,110,70),488),('EXAMPLE  |  no new charges',24,(80,90,100),560)],800,600)
# ----------------------------------------------------------------- scenes
def scene(t,res,ss):
    k=name(t); A=dict(res=res,ss=ss); u=t-S[k]; m=bare(); D=[]
    if k=='hook':
        # the gifts were bought on the card: one by one they turn into the bank's grey ink while the payoff year rolls on
        g0,g1=.35,n(6.6); nd=len(GIFTS)*float(smoother(g0,g1,t)); own_of=lambda i: INK if i<nd else REAL
        xtree(m,8,12.6,1.0); pile(m,8,14.2,own_of=own_of)
        sad=float(sm(n(4.6),n(6.0),t))
        P(m,'jake',3.6,15.6,.45,t,.5,smile=1.-1.5*sad,browa=sad,shR=.5+1.6*(1-sad),elR=.4,openR=1,s=2.3)
        P(m,'mia',12.4,15.8,-.45,t,.2,smile=1.-1.5*sad,browa=sad,shL=.4,elL=1.6,ptL=1,s=2.2)
        ccard(m,TM(Ry(.35)@Rx(-.08),(11.9,G0_+.02,19.2)))
        s=smoother(-.3,n(7.0),t); return bigd(t,lerp((8,10.5,50),(8,9.6,45.5),s)+shake(t),lerp((8,3.0,14),(8,3.0,14.3),s),33,m,0,smc=(8,1,14),smr=12,**A)
    if k=='ext':
        yard(m); suburb(m,TM(p=(0,0,0))); lights(m,TM(p=(0,0,0)),-5.8,5.8,4.05,4.35); lights(m,TM(p=(0,0,0)),6.2,12.2,3.85,4.0); wreath(m,TM(p=(-.6,2.55,4.16)))
        fl=float(sm(n(7.6),n(7.9),t)); mailbox(m,15.6,10.4,flag=1-fl)
        up=float(sm(n(7.9),n(8.6),t)); m.own=REAL; m.rbox(TM(Rz(.3*up),(15.6-.8*up,2.05+.7*up,10.2+.7*up)),(0,0,0),(.42,.02,.28),.01,(.97,.97,.95),0); m.own=PX
        P(m,'mia',14.5,11.1,.7,t,.2,shR=.5+1.6*up,elR=.6,openR=1,smile=.8,s=2.4,lookx=.5)
        P(m,'jake',10.8,10.6,.35,t,.5,shR=2.5,elR=.4+.35*np.sin(t*8),openR=1,smile=1.,s=2.5)
        s=smoother(-.3,4.,u); return bigd(t,lerp((9.6,6.8,42),(10.2,6.2,39),s)+shake(t),lerp((9.6,3.4,6),(10.6,3.2,6),s),40,m,0,smc=(8,0,5),smr=20,**A)
    if k=='stmt':
        a=float(sm(0,.35,u)); M=TM(Rz(-.03)@Rx(-.05),(8,4.4-8*(1-a),15)); paper(m,M,2.8,2.7)
        D=[(STMT(),M@TM(p=(0,.1,.01)),2.6,2.46)]
        hl=float(sm(n(13.0),n(13.6),t))
        if hl>0: m.own=REAL; m.box(M,(-2.3+2.3*hl,-.16,.06),(2.3*hl,.22,.01),(1.,.92,.25),3); m.own=PX
        ez=float(sm(n(14.45)+.05,n(14.45)+.3,t))
        P(m,'mia',12.2,18.4,-.45,t,.2,smile=.7+.3*ez,shR=.4+2.2*ez,elR=.3,openR=1,s=2.0,y=G0_+.25*hop(t,n(14.45)+.05,1.,.35))
        P(m,'jake',3.8,18.4,.4,t,.5,smile=.6,s=2.0)
        s=smoother(-.3,3.,u); return bigd(t,lerp((8,4.9,31),(8,4.8,29.6),s)+shake(t),(8,4.6,15),34,m,0,D=D,smc=(8,1,15),smr=9,**A)
    if k=='split':
        # one $35.51 minimum as coins of $1: 23.11 slide to the bank, 12.40 to the gifts
        c0=S['split']+.1; c1=n(15.2); nn=35.51*float(np.clip((t-c0)/(c1-c0),0,1))
        i1=n(15.9); i2=n(17.2); j1=n(17.7); j2=n(18.6); gi=23.11*float(np.clip((t-i1)/(i2-i1),0,1)); gj=12.40*float(np.clip((t-j1)/(j2-j1),0,1))
        left=nn-gi-gj; h=.105
        stack(m,8,14,left,REAL,h,.8); stack(m,5.3,14.6,gi,INK,h,.8); stack(m,10.7,14.6,gj,REAL,h,.8)
        pile(m,12.9,13.2,s=.5)
        ch=float(sm(i1,i1+.4,t)); P(m,'officer',3.2,16.3,.45,t,.3,smile=.4+.6*ch,shR=.4+1.4*ch,elR=.6,openR=1,shL=.4,s=2.1)
        P(m,'mia',13.0,16.9,-.5,t,.2,smile=.6-1.4*float(sm(i1,i2,t)),browa=float(sm(i1,i2,t)),shL=.4,s=2.0)
        s=smoother(-.3,5.,u); return bigd(t,lerp((8,9.5,52),(8,9.0,50.),s)+shake(t),(8,2.4,14.5),34,m,0,smc=(8,1,15),smr=10,**A)
    if k=='trick':
        # a row of monthly minimums: each stack is lower than the one before, until the $25 floor
        ks=[1,6,12,18,24,30,36,48,60,72,84]; a0=n(20.0); a1=n(22.4)
        for i,kk in enumerate(ks):
            f=float(sm(a0+(a1-a0)*i/len(ks),a0+(a1-a0)*(i+.6)/len(ks),t)); x=2.3+i*.95
            if f>0: stack(m,x,14.5,sched(kk)/2.5*f,REAL,.2,.42)
        P(m,'officer',7.0,10.2,-.3,t,.3,smile=1.,shR=1.2,elR=1.6,s=2.0)
        s=smoother(-.3,4.,u); return bigd(t,lerp((7.0,9,48),(7.0,8.4,46),s)+shake(t),(7.0,2.6,14.5),33,m,0,smc=(8,1,15),smr=12,**A)
    if k=='long':
        # 92 payments in a line into the distance
        go=float(smoother(S['long'],n(27.3),t)); NP=92
        for i in range(NP):
            z=16.5-i*.55; vis=float(np.clip(go*NP-i,0,1))
            if vis<=0: break
            hh=sched(i+1)/25.*.9; m.own=REAL; m.cyl(TM(p=(8,G0_,z)),(0,0,0),.24,hh*vis,CG,6,16); m.own=PX
        for j in range(8):
            if go*NP>j*12: m.own=REAL; m.box(ID,(6.9,.05,16.5-j*12*.55),(.5,.03,.05),(.2,.3,.3),1); m.own=PX
        tired=float(sm(n(24.6),n(26.0),t))
        P(m,'jake',7.1,17.6,.2,t,.5,smile=-.6*tired,browa=tired,s=1.9,lean=.15*tired); P(m,'mia',9.9,18.0,-.2,t,.2,smile=-.6*tired,browa=tired,s=1.85)
        s=smoother(-.3,6.,u); return bigd(t,lerp((12,12,35),(11,14,33),s)+shake(t),lerp((8,1.0,2),(8,.4,-6),s),40,m,0,smc=(8,0,5),smr=30,**A)
    if k=='twice':
        tw=float(sm(n(28.6),n(29.2),t)); xtree(m,4.6,12.2,.7); pile(m,4.6,13.6,s=.8)
        if tw>0: xtree(m,11.6,12.2,.7,INK); pile(m,11.6,13.6,own_of=lambda i:INK,s=.8*tw)
        P(m,'jake',1.4,16.4,.4,t,.5,smile=.2,browa=.4,shR=.5,s=2.0); P(m,'mia',7.0,16.6,.1,t,.2,smile=.0,browa=.5,s=1.95)
        ch=float(sm(n(30.9),n(31.2),t)); P(m,'officer',12.0,17.8,-.45,t,.3,smile=1.,shR=.4+2.2*ch,shL=.4+2.2*ch,elR=.3,elL=.3,openR=1,openL=1,s=2.1,y=G0_+.3*hop(t,n(31.0),1.,.4))
        s=smoother(-.3,4.,u); return bigd(t,lerp((8,9.4,48),(8,9.0,46),s)+shake(t),(8,2.8,14.3),33,m,0,smc=(8,1,14),smr=12,**A)
    if k=='box':
        a=float(sm(0,.35,u)); M=TM(Rz(.02)@Rx(-.05),(8,4.5-8*(1-a),15)); paper(m,M,2.9,2.3)
        D=[(WARN(),M@TM(p=(0,0,.01)),2.75,2.06)]
        hl=float(sm(n(37.3),n(37.9),t)); w1=float(sm(n(33.0),n(33.6),t))
        if w1>0: m.own=REAL; m.box(M,(0,1.40,.055),(2.62,.62,.006),(1.,.96,.70),3); m.own=PX
        if hl>0: m.own=REAL; m.box(M,(-2.5+2.5*hl,-.75,.06),(2.5*hl,.2,.01),(.75,1.,.70),3); m.own=PX
        P(m,'mia',12.5,18.6,-.4,t,.2,shL=.4+1.3*hl,ptL=1,elL=.2,smile=.4+.6*hl,s=1.95); P(m,'jake',3.5,18.6,.4,t,.5,smile=.5+.5*hl,s=2.0)
        s=smoother(-.3,6.,u); return bigd(t,lerp((8,4.8,32.5),(8,4.6,31),s)+shake(t),(8,4.5,15),34,m,0,D=D,smc=(8,1,15),smr=9,**A)
    if k=='fix':
        back=len(GIFTS)*float(smoother(n(40.0),n(41.5),t)); own_of=lambda i: REAL if i<back else INK
        xtree(m,8,12.6,1.0); pile(m,8,14.2,own_of=own_of)
        cp=float(sm(n(41.9),n(43.5),t)); stack(m,5.9,17.4,19*cp,REAL,.16,.6)
        cheer=float(sm(n(41.4),n(41.7),t)); hp_=abs(np.sin(t*7))*cheer
        P(m,'jake',3.6,15.6,.45,t,.5,smile=.4+.6*cheer,shR=.4+2.3*cheer,shL=.4+2.3*cheer,elR=.3,elL=.3,openR=1,openL=1,y=G0_+.3*hp_,s=2.3)
        P(m,'mia',11.4,16.4,-.45,t,.2,smile=.4+.6*cheer,shR=.4+2.3*cheer,shL=.4+2.3*cheer,elR=.3,elL=.3,openR=1,openL=1,y=G0_+.3*abs(np.sin(t*7+1))*cheer,s=2.2)
        s=smoother(-.3,6.,u); return bigd(t,lerp((8,10.5,50),(8,9.6,46),s)+shake(t),(8,3.0,14.3),33,m,0,smc=(8,1,14),smr=12,**A)
    # send: the street at night-ish, lights on, neighbours bring gifts
    yard(m); suburb(m,TM(p=(0,0,0))); lights(m,TM(p=(0,0,0)),-5.8,5.8,4.05,4.35); lights(m,TM(p=(0,0,0)),6.2,12.2,3.85,4.0); wreath(m,TM(p=(-.6,2.55,4.16))); mailbox(m,15.6,10.4)
    hi=float(sm(n(44.5),n(44.9),t))
    P(m,'jake',6.6,10.4,-.3,t,.5,shR=1.1+.4*hi,elR=1.6,s=2.3,smile=.9); P(m,'mia',8.4,10.7,-.4,t,.2,shL=2.4*hi,elL=.4+.3*np.sin(t*9),openL=1,smile=1.,s=2.2)
    P(m,'sam',1.0,10.0,.3,t,.4,shR=1.0,shL=1.0,elR=1.2,elL=1.2,smile=.9,s=2.3); gift(m,1.3,11.0,.5,.4,.4,(.12,.42,.20),(.95,.85,.3),REAL,0.,1.55)
    P(m,'rosa',3.3,10.2,.1,t,.6,shL=2.5*hi,elL=.15,abdL=1.1,openL=1,smile=1.,s=2.2)
    m.own=REAL; phone(m,TM(Rx(-.3),(8.85,2.55,11.2))); m.own=PX
    s=smoother(-.4,END-S['send']+2.,u); return bigd(t,lerp((4.6,5.8,33),(4.8,7.4,35),s)+shake(t),lerp((4.6,2.8,7),(4.8,2.6,6),s),38,m,0,smc=(5,0,7),smr=18,**A)
def overlay(im,t,lang):
    k=name(t); ks=list(S.values()); nx=min([b for b in ks if b>t]+[DUR+9])
    if n(9.6)<t<n(32.3): chip(im,'THE WAY OUT IS ON YOUR BILL',float(sm(n(9.6),n(9.9),t)*(1-sm(n(32.0),n(32.3),t))),t)
    if k=='hook':
        yr=int(np.interp(t,[.3,n(6.4)],[2027,2034])); mo_=('JAN' if yr==2027 else 'SEP' if yr==2034 else '')
        hud2(im,t,-1,nx,'HOLIDAY CHARGES','$1,240','PAYING MINIMUMS UNTIL',(mo_+' '+str(yr)).strip(),GOLD_,PNK,1.,1.+.1*pop(t,n(6.4)))
        if t>n(5.0): pill(im,'AT 22.36% APR, NO NEW CHARGES',500,505,float(sm(n(5.0),n(5.2),t)))
    elif k=='ext': pill(im,'FIRST STATEMENT OF THE YEAR',500,345,float(sm(S[k],S[k]+.25,t)))
    elif k=='stmt': bub(im,t,n(14.45)+.08,nx,(('MIA',30,(190,140,10)),("Easy!",70,(20,26,56))),700,1330,(210,160,20),360)
    elif k=='split':
        if t<n(15.85): hud1(im,t,S[k]+.05,n(15.9),'MINIMUM PAYMENT','$'+f"{35.51*float(np.clip((t-S[k]-.1)/(n(15.2)-S[k]-.1),0,1)):.2f}",GOLD_)
        else: hud2(im,t,n(15.85),nx,'TO INTEREST','$'+f"{23.11*float(np.clip((t-n(15.9))/(n(17.2)-n(15.9)),0,1)):.2f}",'TO CHRISTMAS','$'+f"{12.40*float(np.clip((t-n(17.7))/(n(18.6)-n(17.7)),0,1)):.2f}",PNK,GRN)
        pill(im,'1 COIN = $1   |   APR 22.36% (FED AVERAGE)',500,505,float(sm(S[k]+.2,S[k]+.4,t)))
    elif k=='trick':
        kk=int(np.interp(t,[n(20.0),n(22.4)],[1,84])); hud2(im,t,S[k],nx,'MONTH',str(kk),'MINIMUM DUE','$'+f"{sched(kk):.2f}",CREAM,GOLD_)
        if t>n(21.6): pill(im,'IT BOTTOMS OUT AT A $25 FLOOR IN THIS EXAMPLE',500,505,float(sm(n(21.6),n(21.8),t)))
    elif k=='long':
        hud2(im,t,S[k],nx,'TIME TO PAY OFF','7 YRS 8 MOS' if t>n(24.3) else '...','TOTAL PAID',usd(2475*float(np.clip((t-n(24.5))/(n(25.3)-n(24.5)),0,1))),PNK,GOLD_)
        pill(im,'92 MONTHLY PAYMENTS',500,505,float(sm(S[k]+.3,S[k]+.5,t)))
    elif k=='twice':
        hud2(im,t,S[k],nx,'THE GIFTS','$1,240','THE INTEREST','$1,235' if t>n(28.7) else '...',GRN,PNK)
        bub(im,t,n(31.05),nx,(('CARD COMPANY',30,(90,100,110)),("Merry Christmas to us!",52,(20,26,56))),640,640,(90,100,110),600)
    elif k=='box': pill(im,"EXAMPLE. YOUR OWN STATEMENT SHOWS YOUR NUMBERS.",500,330,float(sm(n(33.6),n(33.8),t)))
    elif k=='fix':
        if t<n(41.7): hud2(im,t,S[k],n(41.75),'PAY EVERY MONTH','$48','DONE IN','3 YEARS' if t>n(40.5) else '...',GOLD_,GRN)
        else: hud2(im,t,n(41.7),nx,'INTEREST','$473','KEPT','$'+f"{int(762*float(np.clip((t-n(41.9))/(n(43.5)-n(41.9)),0,1))):,}",CREAM,GRN)
        if t>n(42.0): pill(im,'1 COIN = $40',500,505,float(sm(n(42.0),n(42.2),t)))
    if k=='end' or t>=S['end']: endcard(im,t,S['end'],'Example: $1,240 at 22.36% APR (Fed avg, Q3 2026), no new charges.','Minimum = 1% + interest, $25 floor. Your card may differ.')
    return im
def frame(t,res=(1080,1920),ss=2,lang='en',ui=True):
    im=scene(t,res,ss)
    if ui: im=captions(overlay(im,t,lang),t,CAPS[lang])
    return im
if __name__=='__main__': main(frame)
