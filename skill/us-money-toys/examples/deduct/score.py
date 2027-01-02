from snd import *
from engcore import lerp,smoother
from tl import END
import film as F
S=F.S; a_=F.a_; b_=F.b_; at=F.at
def pops(t0,t1,n=10,g=.03):
    r=np.random.default_rng(5)
    for i in range(n): add(fx,snap(),t0+(t1-t0)*r.random(),g,r.uniform(-.8,.8))
def drain(t0,t1,g=.05):
    for i in range(14): b=t0+(t1-t0)*i/14; add(mus,marim(79-i,.3),b,g*.9); add(fx,coinc(i,.25),b,g*.7,np.sin(i))
def run():
    # 1 New Year party groove, then the meter drains: falling notes, wah wah
    groove(0.,at(1,.45),116,.48,RIFF2,1,1,1); pops(0.,at(1,.4),14,.035); add(fx,ding(91,1.2),.04,.07)
    add(fx,whoosh(.35,.5),at(0,.3),.06)
    drain(at(1,.25),at(1,.62),.06); add(mus,pad((40,47,52,55),3.0,900),at(1,.5),.12)
    for i,q in enumerate((46,45,44,41)): add(mus,tuba(q,.26 if i<3 else .8),at(1,.62)+i*.22,.05)
    # 2 meet Jake: light funk
    a=S['ext']; groove(a+.05,S['hoop']-.05,104,.22,RIFF,.8,1,.9,lead=.8); add(fx,ding(88,1.0),at(4,.1),.07)
    # 3 driveway basketball: dribble, swoosh, crash
    a=S['hoop']; groove(a+.05,F.at(7,.35),104,.20,RIFF,.9,1,1)
    for i in range(int((F.at(6,.3)-a)/.29)): add(fx,thud(70,.25),a+.1+i*.29,.10)
    add(fx,whoosh(.5,.5,400,4000),F.at(6,.3),.08); add(fx,thud(45,.9),F.at(7,.35),.32); add(fx,boing(.3,300,120),F.at(7,.38),.06)
    add(mus,pad((38,45,50,53),2.5,800),F.at(7,.4),.12)
    # 4 the ER and the bill
    a=S['bill']; add(fx,whoosh(.35,.6),at(8,.35),.10); add(fx,stampf(),at(8,.66),.14); add(mus,pad((43,50,55,59),3.0,1400),a,.10)
    add(fx,ding(84,.8),a_(9),.05); add(fx,boing(),a_(10)+.05,.08)
    for i,q in enumerate((46,45,44,41)): add(mus,tuba(q,.26 if i<3 else .7),a_(11)+.1+i*.22,.045)
    # 5 the meter fills with Jake's coins
    a=S['why']; groove(a+.1,S['june']-.05,96,.22,None,.7,1,.6,keys=True)
    for i in range(12): add(fx,coinc(i,.3),at(12,.1)+(at(12,.6)-at(12,.1))*i/12,.05,-.3)
    # 6 June: more coins, then the plan's grey coins
    a=S['june']; groove(a+.05,S['reset']-.05,100,.24,RIFF,.8,1,.8); add(fx,whoosh(.35,.6),a_(15),.09); add(fx,stampf(),a_(15)+.35,.12)
    for i in range(8): add(fx,coinc(i+20,.3),at(16,.05)+(at(16,.45)-at(16,.05))*i/8,.05)
    add(fx,ding(91,1.0),at(16,.45),.06)
    for i in range(5): add(fx,coinc(i+40,.3),at(16,.6)+(at(16,1.)-at(16,.6))*i/5,.05,.3)
    for i in range(10): add(fx,coinc(i+50,.4),a_(17)+(at(17,.7)-a_(17))*i/10,.05,.6); add(mus,marim(67+(i%5)*2,.3),a_(17)+(at(17,.7)-a_(17))*i/10,.03)
    # 7 next January: reset
    a=S['reset']; add(mus,pad((40,47,52,55),3.4,900),a,.06); pops(a,at(18,.4),5,.015); drain(at(18,.45),at(18,.9),.03)
    add(mus,tuba(31,1.0),at(18,.92),.05)
    # 8 the checkup is free: bright turn
    a=S['free']; add(fx,whoosh(.35,.6),a,.08); add(fx,ding(91,1.2),a_(20),.09); groove(a_(20),S['send']-.05,110,.28,RIFF2,1,1,1)
    add(fx,whoosh(.35,.6),a_(21),.08); add(fx,stampf(),at(21,.5),.16); add(fx,ding(96,1.4),at(21,.52),.07)
    # 9 send-off
    a=S['send']; groove(a,END+.2,110,.18,RIFF2,1,1,1); add(fx,ding(88,1.0),at(23,.3),.07)
    e=S['end']
    for i,q in enumerate((67,70,72,74,79)): add(mus,pluck(q,1.2),e+i*.08,.12,-.4+.2*i)
    add(mus,kick(),e,.4); add(mus,bassn(43,1.0),e+.32,.30); add(mus,snare(),e+.32,.18)
if __name__=='__main__': run();save()
