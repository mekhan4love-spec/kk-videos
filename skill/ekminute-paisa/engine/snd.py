# instruments and effects, all synthesised here
import numpy as np
from scipy.signal import butter,sosfiltfilt,lfilter,fftconvolve
import tl
from tl import T,DUR
sr=48000;N=int(DUR*sr);rng=np.random.default_rng(2)
mus=np.zeros((N,2));fx=np.zeros((N,2));wet=np.zeros((N,2))
hz=lambda m:440*2**((m-69)/12)
def filt(x,lo=None,hi=None,o=2):
    if lo:x=sosfiltfilt(butter(o,lo,'hp',fs=sr,output='sos'),x,axis=0)
    if hi:x=sosfiltfilt(butter(o,hi,'lp',fs=sr,output='sos'),x,axis=0)
    return x
def env(n,a=.002,r=.03): e=np.ones(n);k=max(1,int(a*sr));q=max(1,int(r*sr));e[:k]=np.linspace(0,1,k);e[-q:]*=np.linspace(1,0,q);return e
def pan(x,p): th=(p+1)*np.pi/4;return np.stack([x*np.cos(th),x*np.sin(th)],1)*1.2
def add(b,x,t,g=1.,p=0.):
    x=x if x.ndim==2 else pan(x,p);i=int(t*sr)
    if i<0:x=x[-i:];i=0
    k=min(len(x),N-i)
    if k>0:b[i:i+k]+=x[:k]*g
norm=lambda x:x/(np.abs(x).max()+1e-9)
C={}
def memo(f):
    def g(*a,**k):
        q=(f.__name__,a,tuple(sorted(k.items())))
        if q not in C:C[q]=f(*a,**k)
        return C[q]
    return g
tt=lambda d:np.arange(int(d*sr))/sr
@memo
def pluck(m,d=.9,br=.55,bend=0.): # one-string tumbi
    f=hz(m);P=sr/f;p=int(P-.5);x=np.zeros(int(d*sr));r=np.random.default_rng(m);ex=r.uniform(-1,1,p);ex=np.convolve(ex,np.ones(max(1,int((1-br)*6)))/max(1,int((1-br)*6)),'same');x[:p]=ex;a=np.zeros(p+2);a[0]=1;g=.996;a[p]=-g*(.5+.0);a[p+1]=-g*.5;y=lfilter([1],a,x);y=filt(y,150,7000);y=y+.35*np.tanh(3*y);return norm(y*np.exp(-tt(d)*3.0)[:len(y)]*env(len(y),.001,.05))
@memo
def marim(m,d=.5): t=tt(d);f=hz(m);return norm((np.sin(2*np.pi*f*t)*np.exp(-t*7)+.35*np.sin(2*np.pi*f*3.98*t)*np.exp(-t*22)+.12*np.sin(2*np.pi*f*9.9*t)*np.exp(-t*55))*env(len(t)))
@memo
def bassn(m,d=.32): t=tt(d);f=hz(m);return norm(np.tanh(1.8*(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)*np.exp(-t*9)))*np.exp(-t*4.5)*env(len(t),.004,.05))
@memo
def dha(f0=70,d=.42,bend=1.7): t=tt(d);f=f0*(1+bend*np.exp(-t*28));y=np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*8);y+=.35*filt(np.random.default_rng(1).standard_normal(len(t)),300,2500)*np.exp(-t*90);return norm(y*env(len(t)))
@memo
def ge(f0=88,d=.34): t=tt(d);f=f0*(1+.55*np.sin(np.clip(t/.18,0,1)*np.pi)**2);return norm(np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*7)*env(len(t),.004,.05))
@memo
def na(f=410,d=.16): t=tt(d);y=sum(a*np.sin(2*np.pi*f*h*t)*np.exp(-t*k) for h,a,k in((1,1,26),(1.5,.7,30),(2.05,.6,36),(2.9,.4,50)));y+=.8*filt(np.random.default_rng(3).standard_normal(len(t)),1500,8000)*np.exp(-t*120);return norm(y*env(len(t),.0008,.03))
@memo
def coinc(k=0,d=.9): t=tt(d);b=1+.035*((k*7)%9-4);y=sum(a*np.sin(2*np.pi*f*b*t+f)*np.exp(-t*q) for f,a,q in((2310,.5,9),(3920,1.,7),(5630,.8,9),(7480,.55,12),(9900,.35,18),(12400,.2,26)));y+=.5*filt(np.random.default_rng(k).standard_normal(len(t)),4000,None)*np.exp(-t*300);return norm(y*env(len(t),.0005,.1))
@memo
def tilec(k=0): t=tt(.12);f=900+130*(k%8);y=np.sin(2*np.pi*f*t)*np.exp(-t*60)+.6*np.sin(2*np.pi*f*2.63*t)*np.exp(-t*85)+.6*filt(np.random.default_rng(k).standard_normal(len(t)),700,6000)*np.exp(-t*160);return norm(y*env(len(t),.0005,.02))
@memo
def reed(m,d,vib=.006): # shehnai-ish
    t=tt(d);ph=2*np.pi*hz(m)*(t+vib*np.sin(2*np.pi*5.6*t)/(2*np.pi*5.6)*np.clip(t/.12,0,1));y=sum(np.sin(h*ph)*a for h,a in zip(range(1,14),(.5,.8,1.,.9,.7,.55,.4,.3,.22,.16,.12,.08,.05)));return norm(filt(y,350,5200)*env(len(t),.018,.05))
@memo
def tuba(m,d): t=tt(d);ph=2*np.pi*hz(m)*t;y=sum(np.sin(h*ph)*a for h,a in zip(range(1,9),(1,.8,.6,.42,.3,.2,.12,.08)));return norm(filt(y*(1-.3*np.exp(-t*20)),40,900)*env(len(t),.03,.07))
def noise(d,lo,hi,sh): t=np.linspace(0,1,int(d*sr));return filt(rng.standard_normal(len(t)),lo,hi)*sh(t)
def whoosh(d=.5,pk=.6,lo=300,hi=5000): return norm(noise(d,lo,hi,lambda t:np.where(t<pk,(t/pk)**2,((1-t)/(1-pk))**1.6)))
def boing(d=.32,a=260,b=640): t=tt(d);f=a+(b-a)*np.clip(t/d,0,1)**.7+30*np.sin(2*np.pi*18*t);return norm(np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*4)*env(len(t),.005,.06))
def slide(a,b,d): t=tt(d);f=a*(b/a)**(t/d);return norm((np.sin(2*np.pi*np.cumsum(f)/sr)+.2*np.sin(4*np.pi*np.cumsum(f)/sr))*env(len(t),.02,.06))
def thud(f=52,d=.7): t=tt(d);y=np.sin(2*np.pi*np.cumsum(f*(1+1.4*np.exp(-t*30)))/sr)*np.exp(-t*7)+.7*filt(rng.standard_normal(len(t)),60,900)*np.exp(-t*22);return norm(np.tanh(1.6*y)*env(len(t)))
def stampf(): return norm(np.r_[thud(80,.35)]+.6*np.pad(tilec(2),(0,int(.35*sr)-len(tilec(2)))))
def munch(k): r=np.random.default_rng(k);t=tt(.07);return norm(filt(r.standard_normal(len(t)),350+100*(k%3),2600)*np.exp(-t*50)*(1+np.sin(2*np.pi*90*t)))
def snore(): t=tt(1.1);a=np.sin(np.pi*t/1.1)**1.5;return norm(filt(rng.standard_normal(len(t))*(.5+.5*np.sign(np.sin(2*np.pi*31*t))),90,850)*a)
ir=np.stack([filt(np.random.default_rng(90+c).standard_normal(int(1.1*sr)),250,6500)*np.exp(-tt(1.1)*6.5) for c in(0,1)],1);ir/=4*np.sqrt((ir**2).sum(0))
def rev(x): x=x if x.ndim==2 else pan(x,0);return np.stack([fftconvolve(x[:,c],ir[:,c]) for c in(0,1)],1)
# ---------- the groove. 16 steps to a bar
RIFF=[67,None,67,71,None,67,74,None,72,71,None,67,69,None,67,None]; RIFF2=[67,None,71,74,None,79,None,77,76,None,74,None,71,72,74,None]
BL=[43,43,48,50]
def groove(t0,t1,bpm,lv=1.,mel=RIFF,perc=1.,bs=1.,hat=1.,tr=0,kick=True,double=False,lead=1.):
    st=60/bpm/4;i=0
    while t0+i*st<t1-.03:
        t=t0+i*st;b=(i//16);s=i%16;last=t0+(i+1)*st>=t1-.03
        sw=t+(st*.12 if s%2 else 0)
        if perc:
            if s in(0,10) or(double and s in(4,8,14)): add(mus,dha(),t,.34*lv*perc)
            if s in(6,14): add(mus,ge(),t,.20*lv*perc)
            if s in(4,12,7,15): add(mus,na(410 if s!=15 else 470),sw,(.20 if s in(4,12) else .10)*lv*perc,.25)
            if s in(2,3,9,11): add(mus,na(560),sw,.055*lv*perc,.35)
        if hat and s%2==0: add(mus,coinc(s//2,.25),sw,(.030 if s%4 else .045)*lv*hat,-.35)
        if bs and s in(0,3,6,10,12): add(mus,bassn(BL[b%4]-0+tr+(12 if s==6 else 0)),t,.26*lv*bs)
        if mel is not None and lead:
            m=mel[s]
            if m: add(mus,pluck(m+tr+[0,0,5,7][b%4]*(1 if b%4<3 else 0)-(5 if b%4==3 else 0),.6),sw,.17*lv*lead,-.1)
        i+=1

def tiles(f,a,b,g,every=1):
    ts=np.arange(a,b,1/480);o=np.array([f(q) for q in ts]);k=np.floor(o/every);ix=np.where(np.diff(k)!=0)[0]
    for j,i in enumerate(ix): add(fx,tilec(int(k[i])),ts[i]+.02,g*(.8+.4*rng.random()),rng.uniform(-.6,.6))
def buzz(d=.5): t=tt(d);return norm((np.sign(np.sin(2*np.pi*165*t))*.5+np.sin(2*np.pi*82*t))*(.55+.45*np.sign(np.sin(2*np.pi*24*t)))*env(len(t),.005,.03))
def ding(m=84,d=1.2): t=tt(d);f=hz(m);return norm(sum(a*np.sin(2*np.pi*f*h*t)*np.exp(-t*k) for h,a,k in((1,1,4),(2.76,.5,7),(5.4,.25,11)))*env(len(t),.001,.1))
def heart(): y=np.zeros(int(.65*sr)); a,b=dha(52,.3),dha(46,.3); y[:len(a)]+=a; q=int(.20*sr); y[q:q+len(b)]+=.7*b; return norm(y)
def pad(ms,d,lp=1400): # soft strings
    t=tt(d);y=np.zeros((len(t),2))
    for i,m in enumerate(ms):
        for q in (-.04,.05): f=hz(m+q);v=sum(np.sin(2*np.pi*f*h*t+h*i+q*50)/h**1.3 for h in range(1,9));y+=pan(v,q*14)
    return filt(y,120,lp)*env(len(t),min(.5,d*.3),min(.8,d*.35))[:,None]/(np.abs(y).max()+1e-9)
def save(): np.savez(tl.D+'/au/stems.npz',mus=mus.astype(np.float32),fx=fx.astype(np.float32),wet=wet.astype(np.float32));print('stems')
