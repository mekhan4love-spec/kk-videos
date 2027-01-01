from snd import *
from engcore import lerp,smoother
from tl import END
import film as F
S=F.S; n=F.n
def bell(k=0): # a sleigh-bell shake
    t=tt(.22); r=np.random.default_rng(k); y=sum(np.sin(2*np.pi*f*t+r.random()*6)*np.exp(-t*(18+r.random()*10)) for f in r.uniform(4200,7600,7)); y=y*(1+.8*np.sign(np.sin(2*np.pi*28*t))); return norm(y*env(len(t),.002,.05))
def bells(t0,t1,st=.29,g=.03):
    i=0
    while t0+i*st<t1: add(fx,bell(i),t0+i*st,g*(1 if i%2 else .6),.3*np.sin(i)); i+=1
def sneak(t0,t1,st=.21,g=.11):
    i=0; L=[43,None,46,None,48,None,46,None,43,None,41,None,43,None,None,None]
    while t0+i*st<t1-.05:
        q=L[i%16]
        if q: add(mus,tuba(q-12,.18),t0+i*st,g)
        if i%2==0: add(mus,snap(),t0+i*st+st,g*.6,.3)
        i+=1
def run():
    # 1 a happy holiday groove with bells that sours as the gifts go grey
    groove(0.,n(3.2),112,.50,RIFF2,1,1,1); bells(0.,n(3.2),.268,.035)
    add(fx,ding(91,1.2),.05,.07)
    a=n(3.3); add(fx,slide(600,140,.5),a,.05); add(mus,pad((40,47,52,55),3.8,900),a,.12)
    for i in range(len(F.GIFTS)): b=.35+(n(6.6)-.35)*(i+.5)/len(F.GIFTS); add(fx,tilec(i),max(b,a),.05,np.sin(i))
    for i in range(8): add(fx,tilec(i+3),n(3.4)+i*(n(6.4)-n(3.4))/8,.03,-.3)
    add(mus,tuba(31,1.2),n(6.5),.18); add(fx,thud(48,.9),n(6.5),.3)
    # 2 the mailbox
    a=S['ext']; groove(a+.05,S['stmt']-.05,112,.11,RIFF,.8,1,.9,lead=.8); bells(a+.05,S['stmt']-.1,.536,.010); add(fx,whoosh(.35,.5),n(7.9),.08); add(fx,ding(88,1.0),n(9.7),.08)
    # 3 the statement: 'Easy!'
    a=S['stmt']; add(fx,whoosh(.35,.6),a,.10); add(mus,pad((43,50,55,59),3.4,1500),a,.10); add(fx,boing(),n(14.45)+.08,.08)
    # 4 coins split
    a=S['split']; groove(a+.1,S['trick']-.05,96,.26,None,.7,1,.6,keys=True)
    c0,c1=a+.1,n(15.2)
    for i in range(36): b=c0+(c1-c0)*i/35.5; add(fx,coinc(i,.3),b,.05,-.2+.4*np.sin(i))
    i1,i2=n(15.9),n(17.2); add(fx,whoosh(i2-i1+.2,.5,300,3000),i1,.06,-.5)
    for i in range(23): b=i1+(i2-i1)*i/23.11; add(fx,coinc(i+40,.3),b+.1,.05,-.6)
    j1,j2=n(17.7),n(18.6)
    for i in range(12): b=j1+(j2-j1)*i/12.4; add(fx,coinc(i+70,.4),b+.1,.06,.6); add(mus,marim(72+(i%5)*2,.3),b+.1,.03,.6)
    # 5 the minimum shrinks: sneaky bass, falling tones
    a=S['trick']; sneak(a+.05,S['long']-.1,.22,.07)
    for i in range(11): b=n(20.0)+(n(22.4)-n(20.0))*i/11; add(mus,marim(76-i,.3),b,.05); add(fx,coinc(i,.25),b,.04)
    # 6 the long line: a slow walk
    a=S['long']; add(mus,pad((38,45,50,53),5.2,900),a,.13)
    for i in range(24): b=a+.2+i*(n(27.3)-a-.2)/24; add(fx,tilec(i),b,.025,np.sin(i*.7))
    add(mus,tuba(33,.9),n(24.4),.14); add(fx,ding(79,1.6),n(25.3),.06)
    # 7 Christmas twice: the bank's pile pops in, wah wah
    a=S['twice']; sneak(a+.05,S['box']-.1,.24,.08); add(fx,boing(.3,260,700),n(28.6),.10); add(fx,stampf(),n(28.9),.18)
    for i,q in enumerate((46,45,44,41)): add(mus,tuba(q,.30 if i<3 else .9),n(30.8)+i*.27,.05)
    add(fx,bell(3),n(31.05),.05); add(fx,bell(5),n(31.2),.05)
    # 8 the warning box: bright turn
    a=S['box']; add(fx,whoosh(.35,.6),a,.10); add(fx,ding(91,1.2),n(33.0),.08); groove(n(33.0),S['fix']-.05,108,.36,RIFF2,1,1,1,double=False); add(fx,ding(96,1.4),n(37.3),.08)
    # 9 the fix: bells come back, coins land
    a=S['fix']; groove(a+.05,S['send']-.05,112,.26,RIFF2,1,1,1); bells(a+.05,S['send']-.1,.268,.035)
    for i in range(len(F.GIFTS)): add(mus,marim(67+(i*2)%12,.35),n(40.0)+(n(41.5)-n(40.0))*i/9,.05)
    add(fx,ding(96,1.4),n(41.5),.08)
    for i in range(19): b=n(41.9)+(n(43.5)-n(41.9))*i/19; add(fx,coinc(i,.3),b,.05,.3*np.sin(i))
    # 10 send-off
    a=S['send']; groove(a,END+.2,112,.18,RIFF2,1,1,1); bells(a,END,.536,.02); add(fx,ding(88,1.0),n(44.6),.07)
    e=S['end']
    for i,q in enumerate((67,70,72,74,79)): add(mus,pluck(q,1.2),e+i*.08,.12,-.4+.2*i)
    add(mus,kick(),e,.4); add(mus,bassn(43,1.0),e+.32,.30); add(mus,snare(),e+.32,.18); add(fx,bell(9),e+.32,.06)
if __name__=='__main__': run();save()
