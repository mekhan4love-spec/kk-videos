from snd import *
import film as F
S=F.S;n,r,k=F.n,F.r,F.k_
MN=[67,None,None,67,70,None,67,None,72,None,70,67,None,65,67,None]
def paper(d=.5): return norm(noise(d,1200,8000,lambda t:np.sin(np.pi*t)**.6*(.6+.4*np.sin(t*70))))
def bell(d=.55): t=tt(d);return norm((np.sin(2*np.pi*1320*t)+np.sin(2*np.pi*1660*t))*(.5+.5*np.sign(np.sin(2*np.pi*22*t)))*env(len(t),.004,.05))
def shutter(d=.25): t=tt(d);return norm(filt(rng.standard_normal(len(t)),300,4000)*(.5+.5*np.sign(np.sin(2*np.pi*70*t)))*env(len(t),.01,.03))
def tick(k_=0): return tilec(6+k_%2)
def run():
    # 1 midnight: a page comes off, a gong, and the clock starts
    add(fx,ding(55,2.4),.0,.30);add(mus,dha(50,.8),.0,.55);add(fx,paper(.75),.12,.20);add(wet,rev(thud(46,.6)),.95,.8);add(fx,thud(46,.9),.95,.55)
    groove(1.0,n(3.98)-.05,118,.85,MN,1.1,1,1)
    for i in range(3): b=n(1.75)+i*.30+.26;add(fx,thud(80-9*i,.45),b,.42,-.5+.5*i);add(mus,marim(67+(0,3,7)[i],.5),b,.13)
    a=n(4.);add(mus,pad((43,50,55,58),n(7.95)-a+.2,1300),a,.15);t=a
    for i in range(24):
        t+=.24*(.94**i)+.035
        if t>n(7.9):break
        add(mus,dha(),t,.12+.012*i);add(fx,tick(i),t,.06)
    for i in range(12): add(fx,ding(91+(i%3)*2,.5),n(5.4)+i*.13,.03,.5)
    # 2 compulsory
    a=S['comp'];add(fx,thud(50,.6),a,.4);[add(mus,tuba(q,.24),a+.2+i*.30,.12) for i,q in enumerate((43,42,41,38)*3)];b=k(20.1);add(fx,noise(.9,150,1400,lambda t:np.sin(np.pi*t)**.6)/3.3,b,.17,.4)
    for i in range(10): add(fx,coinc(i,.18),b+i*.09,.06,.2)
    add(fx,stampf(),k(22.5),.36);[add(mus,pluck(q,1.1),S['comp']+(r(9.85)-S['comp'])+.1+i*.3,.09) for i,q in enumerate((62,65,63,58,60,62,58)) ]
    # 3 the chain
    a=S['one'];add(fx,ding(79,1.),n(8.75)-.15,.07);c=n(10.2);add(fx,whoosh(.4,.9),c-.4,.2);add(fx,thud(70,.6),c,.55)
    for i in range(11): add(fx,coinc(i,.3),c+.02+i*.035,.12,rng.uniform(-.5,.5));add(fx,tilec(i),c+.7+i*.05,.10,rng.uniform(-.6,.6))
    add(fx,slide(300,1100,.4),c+.1,.06);add(fx,slide(1100,250,.38),c+.48,.06);l=c+.85;add(fx,thud(38,1.3),l,.8);add(wet,rev(thud(55,.5)),l,1.1);add(fx,boing(.5,300,160),l+.1,.10)
    groove(l+.35,S['two']-.05,124,.9,RIFF2,1,1,1.1);add(fx,stampf(),n(14.7)+.12,.42)
    # 4 the phone at dawn
    a=S['two'];
    for i in range(3): add(fx,bell(),a+.05+i*.72,(.06,.022,.022)[i],-.4)
    for i in range(14): add(fx,tick(i),a+i*.25,.08)
    b=n(19.1);add(fx,shutter(.28),b-.12,.22,.4);add(fx,thud(60,.5),b+.12,.42,.3)
    b=n(20.0);add(fx,shutter(.3),b,.16,.4);[add(mus,marim(q,.5),b+i*.08,.10) for i,q in enumerate((67,71,74,79))];groove(b+.1,n(21.2),124,.7,RIFF,1,1,1)
    b=n(21.42);add(fx,shutter(.25),b-.2,.26,.4);add(fx,thud(42,1.1),b,.70,.2);add(wet,rev(thud(60,.4)),b,.8)
    a=S['rel']
    for i in range(3): add(fx,bell(.6),a+.05+i*.68,.085,-.5+.5*i)
    b=n(24.45);add(fx,ding(91,1.3),b,.15);add(fx,stampf(),b+.12,.42);groove(b+.1,S['lock']-.05,124,.8,RIFF2)
    # 5 the lock
    a=S['lock'];b=n(27.55)+.24;add(fx,whoosh(.3,.7),b-.3,.18);add(fx,thud(56,.8),b,.6);add(fx,tilec(1),b+.02,.4);add(mus,pad((41,48,53,56),2.,900),b,.13)
    for i in range(9): add(fx,coinc(i,.5),n(28.95)+i*.07+.45,.09,-.3)
    for i in range(14): add(fx,tick(i),n(29.4)+i*.11,.09);add(mus,marim(60+i,.25),n(29.4)+i*.11,.07)
    b=n(30.9);add(fx,tilec(2),b,.4);add(fx,ding(88,1.4),b+.1,.16);[add(mus,pluck(q,1.),b+.1+i*.06,.11) for i,q in enumerate((67,71,74,79))]
    a=S['late'];groove(a+.05,S['three']-.12,128,.85,MN,1.1,1,1)
    for i in range(8): b=n(32.0)+i*.34+.30;add(fx,thud(90,.25),b,.16);add(fx,coinc(i,.6),b,.13);add(mus,marim(67+i,.4),b,.10)
    # 6 number three
    a=S['three'];b=a+.30;add(fx,thud(36,1.8),b,.9);add(wet,rev(thud(48,.7)),b,1.2);add(mus,pad((43,50,55,58,62),3.0,1500),a,.17);[add(mus,heart(),a+.75+i*.62,.40) for i in range(3)];add(fx,noise(1.2,400,7000,lambda t:t**2.2)/3.2,n(38.5)-1.2,.16)
    b=n(38.5);groove(b,n(40.55)-.05,112,.6,MN,.9,1,.8);add(fx,stampf(),n(39.6),.40)
    b=n(40.6);add(fx,slide(200,1300,.45),b-.1,.09);add(fx,whoosh(.5,.6),b-.1,.2);add(fx,boing(.5,240,520),b+.35,.09);groove(b+.4,S['tees']-.05,132,.95,RIFF2,1.1,1,1.2)
    for i in range(46): add(fx,coinc(i,.45),b+.42+i*.062+.6,.065,.2+.3*rng.random())
    add(fx,stampf(),n(43.5)+.12,.46);add(fx,ding(91,1.4),n(43.5)+.2,.12)
    # 7 thirty days, falling
    a=S['tees'];[add(fx,tilec(i),a+.05+i*.02,.06,-.5+i/30) for i in range(30)];add(mus,pad((43,50,55,58),3.2,1000),a,.13);sneak=0
    g0=n(48.5);g1=n(52.6)
    for i in range(30):
        b=g0+(i+.5)*(g1-g0)/30;add(fx,tilec(29-i),b,.13,-.5+.2*(i%6));add(mus,marim(79-i,.3),b,.075)
        if i%2==0: add(mus,dha(),b,.14+.008*i)
        if i>19: add(mus,na(520+20*(i-20)),b,.10)
    for i in range(7): add(fx,tick(i),n(52.75)+i*.1,.10)
    b=n(53.55)+.14;add(fx,thud(40,1.3),b,.85);add(wet,rev(thud(58,.5)),b,1.1);add(fx,tilec(0),b+.03,.3)
    # 8 save it
    a=S['save'];groove(a,S['dele']-.10,120,.85,RIFF2,1,1,1);b=n(56.6)+.26;add(fx,thud(72,.5),b,.42);add(fx,ding(91,1.4),b,.17);add(fx,ding(96,1.2),b+.1,.12)
    b=n(59.5);add(fx,slide(900,300,.3),b,.05)
    a=S['dele'];[add(mus,tuba(q,.26),a+.1+i*.33,.11) for i,q in enumerate((43,42,41,38,43,42,41,38))];[add(mus,marim(q,.3),a+.26+i*.33,.06,.3) for i,q in enumerate((63,62,60,58,63,62,60))]
    e=S['end']
    for i,q in enumerate((67,71,74,79,83)): add(mus,pluck(q,1.4),e+i*.09,.15,-.4+.2*i);add(mus,marim(q,1.0),e+i*.09,.10)
    add(mus,dha(),e,.40);add(mus,bassn(43,1.2),e+.36,.30);add(mus,dha(),e+.36,.4);add(fx,ding(55,2.),e+.36,.12)
if __name__=='__main__': run();save()
