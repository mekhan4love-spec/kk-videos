from snd import *
import film as F
S=F.S;n,r,k=F.n,F.r,F.k_
SNK=[60,None,63,None,66,None,63,None,60,None,63,None,69,None,66,None]
def scrape(d): t=tt(d);return norm(filt(rng.standard_normal(len(t)),120,1500)*(.55+.45*np.sin(2*np.pi*19*t))*env(len(t),.06,.12))
def sneak(t0,t1,st=.2,g=.12):
    i=0
    while t0+i*st<t1-.05:
        q=SNK[i%16]
        if q: add(mus,marim(q,.35),t0+i*st,g,.2);
        if i%4==0: add(mus,tuba((36,42,41,39)[(i//4)%4],.16),t0+i*st,g*.8)
        i+=1
def run():
    # 1 a party that is slightly too loud
    add(mus,dha(),.0,.42)
    for i,q in enumerate((67,71,74,79)): add(mus,reed(q,.22 if i<3 else .7),.02+i*.10,.09)
    add(fx,norm(filt(rng.standard_normal(int(.12*sr)),800,9000)*np.exp(-tt(.12)*40)),.0,.25);groove(.45,k(10.35)-.05,124,.85,RIFF2,1,1,1.2);groove(k(10.35),S['arre']-.06,124,.8,RIFF,1,1,1.2)
    a=k(10.35);add(fx,norm(filt(rng.standard_normal(int(.12*sr)),800,9000)*np.exp(-tt(.12)*40)),a,.20);[add(fx,slide(500,900,.18),a+.02+i*.14,.03) for i in range(2)]
    a=k(10.4);b=r(4.7);add(fx,scrape(b-a),a,.17);add(fx,thud(60,.5),b,.25)
    # 2 don't thank him
    a=S['arre'];q=tt(1.);add(fx,norm(filt(rng.standard_normal(int(.35*sr))*np.sin(2*np.pi*np.linspace(9,2,int(.35*sr))*tt(.35)*6),600,6000)*env(int(.35*sr))),a-.02,.16)  # needle off
    add(fx,boing(),a+.2,.10);sneak(a+.35,n(3.6),.2,.10)
    for i in range(15): b=n(3.6)+i*.085+.22;add(fx,thud(95-3*i,.35),b,.24,-.3);add(fx,coinc(i,.4),b,.08,-.3);add(mus,marim(72-i,.25),b,.08)
    add(mus,tuba(36,1.),n(5.2),.16)
    # 3 the envelope
    a=S['open'];add(fx,whoosh(.4,.6),a,.15);groove(a+.1,S['map']-.05,112,.66,SNK,.9,1,.8);add(fx,ding(88,1.4),n(8.04),.12)
    for i in range(6): add(fx,tilec(2),n(9.7)+i*.12,.05)
    # 4 two hundred and forty stones, each one a note going up
    a=n(12.5);L=n(17.3)-a;g=np.array([0,2,4,7,9]);groove(S['map']+.05,S['rate']-.05,116,.6,None,.8,1,.9)
    for i in range(240):
        b=a+L*(i/240)**.9;add(fx,tilec(i),b,.032,.7*np.sin(i*.09))
        if i%6==0: j=i//6;add(mus,marim(50+int(g[j%5])+12*(j//5)//2,.35),b,.075,.6*np.sin(i*.09))
    a=n(17.7);add(fx,whoosh(.9,.5),a,.12);b=n(20.3)+.12;add(fx,thud(55,.8),b,.45);[add(mus,pluck(q,1.3),b+i*.07,.12) for i,q in enumerate((67,71,74,79))];add(fx,ding(91,1.6),b,.10)
    # 5 the rate goes up twice
    a=S['rate'];add(fx,slide(700,380,.4),a,.04);add(fx,thud(70,.4),a+.42,.3);sneak(a+.5,S['lever']-.05,.2,.11)
    for b in (n(24.4),n(25.6)): add(fx,ding(76,.8),b,.13);add(fx,stampf(),b,.30);add(fx,slide(400,900,.25),b,.05)
    # 6 on tiptoe
    a=S['lever'];sneak(a+.1,n(32.2),.22,.13)
    for i in range(5): add(fx,tilec(0),n(31.9)+i*.10,.07)
    b=n(32.6);add(fx,slide(260,120,.35),b,.10);add(fx,tilec(1),b+.3,.22);e=n(33.9);add(fx,scrape(e-b),b+.1,.24);add(mus,pad((41,47,53,56),2.2,900),b,.13);add(fx,thud(48,.8),e+.05,.4)
    # 7 one, ten, thirty-nine
    a=S['plus'];add(mus,heart(),a,.36);c=lambda q:float(np.interp(q,[n(35.6),n(35.9),n(36.4),n(36.9),n(37.4),n(39.2)],[0,1,1,10,10,39]))
    tiles(c,a,S['age'],.26);ts=np.arange(a,S['age'],1/480);o=np.array([c(q) for q in ts]);ix=np.where(np.diff(np.floor(o))!=0)[0]
    for j,i in enumerate(ix): add(mus,marim(48+j//2,.25),ts[i],.09,.2);add(mus,na(400+j*10),ts[i],.07)
    add(fx,scrape(1.5),n(37.4),.18);add(fx,thud(42,1.1),n(39.2),.55)
    # 8 twenty years in three seconds
    a=S['age'];groove(a,n(43.4)-.05,132,.8,RIFF2,1,1,1.1)
    for i in range(12): add(fx,tilec(i%3),a+.05+i*.235,.08)
    b=n(43.45);add(fx,slide(500,160,.5),b,.08);add(fx,scrape(.7),b,.22);a=S['kahan'];add(mus,tuba(38,.8),a+.0,.13);add(fx,norm(noise(1.4,300,900,lambda t:np.sin(np.pi*t))),a+.2,.05)
    a=S['aage'];add(fx,boing(),a,.09);[add(mus,tuba(q,.2),a+.3+i*.27,.10) for i,q in enumerate((43,43,42,38,43,43,42,38))];add(fx,scrape(1.0),a+1.0,.10)
    b=n(45.35);add(fx,stampf(),b,.32);add(mus,pad((43,50,55,58),1.6,900),b,.12)
    # 9 the sum
    a=S['hisab'];groove(a+.05,n(56.4),112,.62,RIFF,.8,1,.9)
    for i in range(40): add(fx,coinc(i,.25),a+.27+i*.016,.035,-.4);add(fx,coinc(i+5,.25),a+.57+i*.016,.035,.4)
    for i in range(3): add(fx,coinc(i,.7),n(49.45)+.16*i+.26,.14,.4);add(mus,marim(72+4*i,.4),n(49.45)+.16*i+.26,.10,.4)
    for i in range(11): add(fx,coinc(i,.4),n(51.2)+(n(52.2)-n(51.2))*i/11,.07,-.4);add(mus,marim(60+i,.3),n(51.2)+(n(52.2)-n(51.2))*i/11,.07,-.4)
    for i in range(31): b=n(54.9)+(n(56.1)-n(54.9))*i/31;add(fx,coinc(i,.35),b,.06,.4);add(mus,marim(48+i,.25),b,.07,.4)
    add(mus,heart(),n(56.5),.42);add(mus,heart(),n(57.3),.42);b=n(58.2)+.12;add(fx,thud(38,1.4),b,.75);add(wet,rev(thud(50,.5)),b,1.);add(fx,stampf(),b,.36)
    # 10 the rule: the tune turns major
    a=S['rbi'];add(mus,pad((43,50,55,59),2.6,1500),a,.14);groove(n(61.1),S['msg']-.05,116,.8,RIFF2,1,1,1);add(fx,ding(88,1.4),n(61.2),.12);b=n(64.9);add(fx,ding(91,1.6),b,.14);add(fx,boing(),n(65.1),.09);b=n(66.7);add(fx,slide(160,320,.3),b-.2,.09);add(fx,tilec(1),b+.1,.3);add(fx,thud(64,.5),b+.1,.35)
    # 11 the one line, key by key
    a=S['msg'];add(fx,whoosh(.4,.6),a,.17);add(mus,pad((43,50,55,59,62),4.6,1400),a,.13);groove(a+.3,S['yaar']-.1,104,.42,None,.8,1,.8)
    for s0,s1,c_ in ((69.96,71.35,24),(71.76,72.55,17)):
        for i in range(c_): add(fx,tilec(5+i%3),n(s0)+(n(s1)-n(s0))*i/c_,.10,.1)
    b=n(72.6)+.12;add(fx,whoosh(.35,.4,900,8000),b,.17);add(fx,ding(91,1.2),b+.12,.14);add(fx,ding(96,1.2),b+.22,.10)
    # 12 push it back
    a=S['yaar'];groove(a+.05,a+2.45,146,.95,RIFF,1.1,1,1.2,2,double=True);add(fx,scrape(2.2),a+.15,.17)
    for i in range(39): add(fx,tilec(39-i),a+.2+2.1*i/39,.045)
    b=a+2.40;add(fx,thud(52,.9),b,.6);add(fx,ding(91,1.4),b,.12);[add(mus,pluck(q,1.2),b+i*.06,.11) for i,q in enumerate((67,71,74,79))]
    a=S['cta'];groove(a+.1,n(79.7),116,.72,RIFF2);add(fx,whoosh(.35,.6),a,.13);add(fx,stampf(),n(75.9),.3);b=n(79.8);add(fx,scrape(S['end']-b+.9),b,.18);sneak(b,S['end']-.05,.2,.10);e=S['end']
    for i,q in enumerate((67,71,74,79,83)): add(mus,pluck(q,1.4),e+i*.09,.15,-.4+.2*i);add(mus,marim(q,1.0),e+i*.09,.10)
    add(mus,dha(),e,.40);add(mus,bassn(43,1.2),e+.36,.30);add(mus,dha(),e+.36,.4)
if __name__=='__main__': run();save()
