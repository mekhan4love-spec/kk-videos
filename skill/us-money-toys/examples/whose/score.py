from snd import *
from engcore import lerp,smoother
from tl import END
import film as F
S=F.S; n=F.n
def scrape(d): t=tt(d);return norm(filt(rng.standard_normal(len(t)),120,1500)*(.55+.45*np.sin(2*np.pi*19*t))*env(len(t),.06,.12))
def sneak(t0,t1,st=.21,g=.11):
    i=0; L=[43,None,46,None,48,None,46,None,43,None,41,None,43,None,None,None]
    while t0+i*st<t1-.05:
        q=L[i%16]
        if q: add(mus,tuba(q-12,.18),t0+i*st,g)
        if i%2==0: add(mus,snap(),t0+i*st+st,g*.6,.3)
        i+=1
def run():
    # 1 proud homeowners: a bright funk groove, one coin tick per payment
    groove(0.,n(5.75),104,.55,RIFF2,1,1,1)
    ts=np.linspace(0,n(1.5),24)
    for i,b in enumerate(ts): add(fx,coinc(i,.3),b+.02,.05,np.sin(i))
    add(fx,ding(88,1.2),n(1.55),.08)
    for i in range(10): add(fx,coinc(i+3,.35),n(2.4)+i*.18,.05,.3*np.sin(i))
    # the needle comes off, near silence before the number
    a=n(5.8); add(fx,norm(filt(rng.standard_normal(int(.35*sr))*np.sin(2*np.pi*np.linspace(9,2,int(.35*sr))*tt(.35)*6),600,6000)*env(int(.35*sr))),a-.02,.15)
    add(fx,slide(600,140,.5),a+.05,.06)
    own=lambda q:float(lerp(400,23,smoother(n(6.0),n(8.7),q))); tiles(own,n(6.0),n(8.7),.05,6)
    add(mus,pad((40,47,52,55),3.2,900),n(6.1),.12); add(mus,tuba(31,1.2),n(8.75),.20); add(fx,thud(48,.9),n(8.75),.35)
    # 2 the front yard: light and hopeful
    a=S['ext']; groove(a+.05,S['kit']-.05,104,.42,RIFF,.8,1,.9,lead=.8); add(fx,ding(91,1.0),n(10.3),.08); add(fx,whoosh(.4,.6),n(10.15),.10)
    # 3 kitchen / bedroom / bathroom: sneaky bass, the loan officer pops up
    sneak(S['kit']+.05,S['why']-.1,.21,.045)
    add(fx,boing(),n(14.95),.12); add(fx,stampf(),n(15.15),.22)
    add(fx,boing(.30,320,700),n(16.78),.11); add(fx,slide(300,500,.25),n(16.9),.04)
    add(fx,ding(84,.8),n(18.9)+.15,.08)
    for i,q in enumerate((46,45,44,41)): add(mus,tuba(q,.32 if i<3 else .9),n(19.05)+i*.30,.05)  # wah wah
    add(fx,thud(60,.5),n(19.15),.25)
    # 4 the sum: coins drop, then most of them slide to the bank
    a=S['why']; groove(n(20.7),n(32.0),92,.55,None,.7,1,.6,keys=True)
    c0,c1=n(22.95),n(25.3)
    for i in range(22): b=c0+(c1-c0)*i/21.74; add(fx,coinc(i,.35),b,.07,-.2+.4*np.sin(i)); add(mus,marim(60+i%12,.25),b,.03)
    i1,i2=n(26.3),n(28.6); add(fx,whoosh(i2-i1+.2,.5,300,3000),i1,.07,-.5)
    for i in range(19): b=i1+(i2-i1)*i/19.23; add(fx,coinc(i+30,.3),b+.12,.06,-.6)
    j1,j2=n(29.8),n(31.0)
    for i in range(3): b=j1+(j2-j1)*i/2.51; add(fx,coinc(i+60,.6),b+.12,.10,.6); add(mus,marim(72+3*i,.4),b+.12,.06,.6)
    add(mus,tuba(36,.6),n(31.4),.12)
    # 5 the bank eats first
    a=S['owe']; add(mus,pad((41,48,53,56),4.3,1000),a,.12); sneak(a+.1,S['fix']-.1,.24,.09)
    for i in range(7): add(fx,munch(i),n(34.85)+i*.15,.20)
    add(fx,whoosh(.4,.5),n(34.8),.10)
    # 6 the fix: the tune turns happy
    a=S['fix']; add(fx,whoosh(.35,.6),n(37.3),.12); add(fx,ding(91,1.2),n(37.5),.10)
    groove(n(37.3),S['stmt']-.05,110,.50,RIFF2,1,1,1,double=False)
    for i in range(7): add(fx,whoosh(.45,.4,500,6000),n(41.0)+i*.18,.06,np.sin(i)); add(fx,slide(400+60*i,900+60*i,.3),n(41.0)+i*.18,.025)
    add(fx,ding(96,1.4),n(42.4),.10)
    cp0,cp1=n(43.2),n(45.0)
    for i in range(25): b=cp0+(cp1-cp0)*i/25; add(fx,coinc(i,.3),b,.06,.3*np.sin(i)); add(mus,marim(60+(i*2)%14,.25),b,.025)
    # 7 the statement and the send-off
    a=S['stmt']; add(fx,whoosh(.35,.6),a,.10); add(mus,pad((43,50,55,59),3.0,1500),a,.10); add(fx,scrape(.5),n(46.4),.10)
    a=S['send']; groove(a,END+.2,108,.18,RIFF2,1,1,1); add(fx,ding(88,1.0),n(48.7),.08)
    e=S['end']
    for i,q in enumerate((67,70,72,74,79)): add(mus,pluck(q,1.2),e+i*.08,.12,-.4+.2*i)
    add(mus,kick(),e,.4); add(mus,bassn(43,1.0),e+.32,.30); add(mus,snare(),e+.32,.18)
if __name__=='__main__': run();save()
