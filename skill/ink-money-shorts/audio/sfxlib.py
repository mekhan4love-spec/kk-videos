"""sfxlib.py — every sound effect is synthesised here (no audio files). In your sfx.py: `from sfxlib import *`,
place sounds with P(sound, seconds, dB, pan) and finish with save(). M = marks (line times), C = cuts (scene starts)."""
import json,sys,numpy as np, soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;M=json.load(open('marks.json'));C=json.load(open('cuts.json'));END=M['end'];N=int(END*SR);rng=np.random.default_rng(7);out=np.zeros((N+SR*3,2))
def Tm(d): return np.arange(int(d*SR))/SR
def bp(x,a,b,o=2): return sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,a): return sosfilt(butter(2,a,'low',fs=SR,output='sos'),x)
def hp(x,a): return sosfilt(butter(2,a,'high',fs=SR,output='sos'),x)
def nz(d): return rng.standard_normal(int(d*SR))
def put(x,f,db=-12,pan=0,ref=True):
    x=np.asarray(x,float); 
    if ref: x=x/(np.abs(x).max()+1e-9)
    x=x*10**(db/20); i=int(f/30*SR); 
    if i<0: x=x[-i:]; i=0
    e=min(len(x),len(out)-i); out[i:i+e,0]+=x[:e]*(1-max(0,pan)); out[i:i+e,1]+=x[:e]*(1+min(0,pan))
def popc(b=1): t=Tm(.05); f=rng.uniform(700,1900)*b; return np.sin(2*np.pi*f*t*(1-t*4))*np.exp(-t*130)+.8*bp(nz(.05),1200,6500)*np.exp(-t*190)
def pops(f0,f1,rate,db,var=5):
    f=f0
    while f<f1: put(popc(),f,db-rng.uniform(0,var),rng.uniform(-.7,.7)); f+=rng.exponential(30/rate)
def whoosh(d=.4,a=300,b=5000,pk=.55): 
    t=Tm(d);x=nz(d);y=np.zeros_like(x);K=12
    for k in range(K):
        c=a*(b/a)**(k/(K-1)); w=np.exp(-((t/d-(k/(K-1))*.9)**2)/(2*.012)); y+=bp(x,c*.7,min(c*1.4,20000))*w
    return y*np.sin(np.pi*np.clip(t/d,0,1))**1.1
def thud(f=70,d=.4): t=Tm(d); return np.sin(2*np.pi*(f*t+f*1.6*(1-np.exp(-t*28))/28))*np.exp(-t*11)+.35*lp(nz(d),900)*np.exp(-t*45)
def stamp(): t=Tm(.5); return thud(62,.5)*1+.9*bp(nz(.5),500,5000)*np.exp(-t*55)+.3*bp(nz(.5),200,900)*np.exp(-t*16)
def coin(p=1): t=Tm(.7); return sum(a*np.sin(2*np.pi*f*p*t)*np.exp(-t*k) for f,a,k in((2637,1,7),(3951,.8,8),(5274,.35,11),(7100,.25,16)))*(1-np.exp(-t*1500))
def bell(): t=Tm(1.4); return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,a,k in((2093,1,3.2),(4186*1.01,.5,5),(5600,.35,8),(8300,.2,13)))
def chaching(): x=np.zeros(int(1.0*SR)); a=bp(nz(.06),1500,7000)*np.exp(-Tm(.06)*50); x[:len(a)]+=a; b=bell(); k=int(.09*SR); x[k:]+=b[:len(x)-k]*.8; c=coin(1.2); k=int(.16*SR); x[k:k+len(c)]+=c[:len(x)-k]*.6; return x
def crunch(d=.28):
    x=np.zeros(int((d+.05)*SR))
    for _ in range(26): i=int(rng.uniform(0,d)**1.0*SR); g=bp(nz(.012),900,7500)*np.exp(-Tm(.012)*220)*rng.uniform(.3,1); x[i:i+len(g)]+=g[:len(x)-i]
    return x
def paper(d=.3): t=Tm(d); return hp(nz(d),2500)*(np.abs(np.sin(t*70+np.sin(t*31)*3))**3)*np.sin(np.pi*t/d)
def rip(): t=Tm(.36); return hp(nz(.36),1400)*(.4+.6*(np.sign(np.sin(2*np.pi*(60*t+120*t*t)))>0))*np.minimum(1,t*30)*np.exp(-np.maximum(0,t-.24)*40)
def boing(f=180): t=Tm(.5); return np.sin(2*np.pi*(f*t+ .9*np.sin(2*np.pi*22*t)*np.exp(-t*5)*2))*np.exp(-t*7)
def tick(p=1): t=Tm(.03); return np.sin(2*np.pi*1900*p*t)*np.exp(-t*200)
def bloop(f=500,u=1.8): t=Tm(.13); return np.sin(2*np.pi*(f*t+f*(u-1)*t*t/.26))*np.exp(-t*18)
def ding(k): t=Tm(.6); f=440*2**((k-69)/12); return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.exp(-t*8)
def gurgle(d): 
    x=np.zeros(int(d*SR)); k=0
    while k<len(x)-SR*.15: b=bloop(rng.uniform(140,420),rng.uniform(1.5,2.6)); x[k:k+len(b)]+=b*rng.uniform(.3,1); k+=int(rng.uniform(.03,.09)*SR)
    return x
def bed(f0,f1,x,db):
    n=int((f1-f0)/30*SR); x=x[:n]; e=np.minimum(1,np.minimum(np.arange(n),n-np.arange(n))/(.12*SR)); put(x*e,f0,db)
def rain(d): return bp(nz(d),1200,9000)*.7+bp(nz(d),300,900)*.3
def murmur(d): t=Tm(d); return bp(nz(d),250,900)*(1+.6*np.sin(2*np.pi*3.1*t)*np.sin(2*np.pi*1.7*t+1))
P=lambda x,t,db=-12,pan=0: put(x,t*30,db,pan)          # t in seconds
def Bed(t0,t1,x,db): bed(t0*30,t1*30,x,db)                # looping background between two times
U=rng.uniform
def scratch(d): t=Tm(d); return hp(nz(d),2600)*(.25+.75*np.abs(np.sin(2*np.pi*(5.5*t+.6*np.sin(9*t)))))**1.5   # pen on paper
def horn(): t=Tm(.55); e=np.minimum(1,t*40)*np.exp(-np.maximum(0,t-.36)*22); return bp(sum(np.sign(np.sin(2*np.pi*f*t)) for f in(233,294)),200,2600)*e*(1+.4*np.sin(2*np.pi*24*t))
def slam(): t=Tm(1.3); return thud(46,1.3)*1.3+lp(nz(1.3),420)*np.exp(-t*4.2)*.9+bp(nz(1.3),700,4000)*np.exp(-t*34)   # door / big hit
def heart():
    x=np.zeros(int(.5*SR)); a=thud(52,.24); x[:len(a)]+=a; k=int(.17*SR); b=thud(46,.22)*.7; x[k:k+len(b)]+=b; return x
def powerdown(d=1.3): t=Tm(d); return np.sin(2*np.pi*(190*t-62*t*t))*np.exp(-t*1.2)*np.minimum(1,t*30)
def crowd(d): return murmur(d)
def scream(f0=620): t=Tm(.9); return bp(sum(np.sin(2*np.pi*h*(f0*t+30*np.sin(2*np.pi*6*t)/6))/h for h in(1,2,3,4)),500,3200)*np.minimum(1,t*25)*np.exp(-np.maximum(0,t-.5)*7)
def falling(d=1.6): t=Tm(d); return np.sin(2*np.pi*(980*t-270*t*t))*np.exp(-t*.7)*np.minimum(1,t*25)      # crash whistle
def phone(): t=Tm(1.6); return (np.sin(2*np.pi*440*t)+np.sin(2*np.pi*480*t))*(np.sin(2*np.pi*20*t)>-.2)*np.minimum(1,np.minimum(t,1.6-t)*30)
def typewriter(): t=Tm(.06); return bp(nz(.06),1500,7000)*np.exp(-t*90)+.5*np.sin(2*np.pi*420*t)*np.exp(-t*70)
def shutter(): t=Tm(.18); return bp(nz(.18),2000,9000)*(np.exp(-t*60)+(t>.09)*np.exp(-(t-.09)*60)*.8)
def engine(d,f=27): t=Tm(d); return lp(np.sign(np.sin(2*np.pi*f*t))*(nz(d)*.3+1),500)
def wind(d): t=Tm(d); return bp(nz(d),200,900)*(.6+.4*np.sin(2*np.pi*.35*t))
def slide(d=.6): t=Tm(d); return bp(nz(d),900,3800)*np.sin(np.pi*t/d)**.7
def save():
    x=out[:N]; print('sfx peak',round(float(np.abs(x).max()),2)); sf.write('sfx.wav',np.tanh(x*.95),SR)
