"""musiclib.py — score writer on the FluidR3 soundfont. In your music.py: `from musiclib import *`, write the score with the
helpers (all times in SECONDS), finish with save(). M = marks (line times), C = cuts (scene starts), END = length."""
import json,tinysoundfont as T, numpy as np, soundfile as sf
SR=44100; FPS=30; M=json.load(open('marks.json')); C=json.load(open('cuts.json')); END=M['end']; TOTAL=END*30; N=int(END*SR)
nm={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def n(s):
    k=nm[s[0]]; i=1
    while s[i] in '#b': k+=1 if s[i]=='#' else -1; i+=1
    return k+12*(int(s[i:])+1)
Q={'':[0,4,7],'m':[0,3,7],'7':[0,4,7,10],'m7':[0,3,7,10],'6':[0,4,7,9],'m6':[0,3,7,9],'dim':[0,3,6,9],'9':[0,4,10,14],'maj7':[0,4,7,11],'+':[0,4,8]}
def ch(c):
    r=c[:2] if len(c)>1 and c[1] in '#b' else c[:1]; return nm[r[0]]+(1 if '#' in r else -1 if 'b' in r else 0),Q[c[len(r):]]
PROG=dict(piano=0,honky=3,epiano=4,harpsi=6,glock=9,vibes=11,xylo=13,banjo=105,bass=32,ebass=33,pizz=45,strings=48,trem=44,choir=52,orch=55,tpt=56,tbn=57,tuba=58,mute=59,brass=61,sax=66,bassoon=70,clar=71,picc=72,fiddle=110,timp=47,whistle=78,gtr=26)
ev={}  # inst -> events
def note(inst,f,dur,key,vel=80):  # f in frames, dur in frames
    ev.setdefault(inst,[]).append((f/FPS,(f+max(1.5,dur*.92))/FPS,int(key),int(min(127,vel))))
B=15.0 # beat = 15 frames (120bpm)
def sw(b): # swing 8ths
    i=np.floor(b); fr=b-i; return (i+(fr/.5*.62 if fr<=.5 else .62+(fr-.5)/.5*.38))
def mel(inst,f0,s,vel=88,end=1e9,tr=0,dbl=None,swing=True):
    b=0
    for tok in s.split():
        p,d=tok.split(':'); d=float(d)
        if p!='.':
            a=sw(b) if swing else b; z=sw(b+d) if swing else b+d
            if f0+a*B<end:
                for q in p.split('+'):
                    note(inst,f0+a*B,min((z-a)*B,end-f0-a*B),n(q)+tr,vel+(4 if b%1==0 else -4))
                    if dbl: note(dbl,f0+a*B,min((z-a)*B,end-f0-a*B),n(q)+tr+12,vel*.7)
        b+=d
def stride(f0,end,chords,v=72,bass='bass',comp='piano',tuba=False,oct_=0,chop='banjo'):
    b=0;i=0
    while f0+b*B<end-3:
        r,q=ch(chords[(i//2)%len(chords)]); f=f0+b*B
        if i%2==0:
            root=36+r+(0 if r<8 else -12)+oct_; k=root if (i//2)%2==0 else root+(q[2] if len(q)>2 else 7)-(12 if root+7>45 else 0)
            note(bass,f,12,k,v+16); 
            if comp: note(comp,f,9,k+12,v-10)
            if tuba: note('tuba',f,9,k,v+4)
        else:
            for x in q: 
                kk=60+(r+x)%12
                if comp: note(comp,f,6,kk,v-8)
                if chop: note(chop,f,3,kk,v-14)
        i+=1;b+=1
D={}
def drum(f,k,v): D.setdefault('d',[]).append((f/FPS,(f+3)/FPS,k,int(v)))
def brush(f0,end,v=60,kick=True,ride=True,clap=False):
    b=0
    while f0+b*B<end-2:
        f=f0+b*B
        if kick and b%2==0: drum(f,36,v+18)
        if b%2==1: drum(f,38 if not clap else 39,v+(8 if not clap else 20)); drum(f,42,v)
        if ride: drum(f,51 if not clap else 42,v-8); drum(f0+sw(b+.5)*B,42 if clap else 51,v-24)
        b+=1
def fill(f,v=84,m=6): 
    for i in range(m): drum(f+i*2.5,38 if i<m-2 else 45,v-20+i*6)
def stab(f,c,insts=('brass',),v=100,d=6,o=60):
    r,q=ch(c)
    for I in insts:
        for x in q: note(I,f,d,o+r+x-(12 if r+x>14 else 0),v)
    note('bass',f,d,36+r,v)
PROG.update(harp=46,cello=42,horn=60,choir=52,low=43,cel=8)
F=lambda t:t*30
def hold(inst,t,d,ks,v=64):                      # sustained notes: hold('strings',2.0,3.5,'A2 E3 C4',60)
    for k in ks.split(): note(inst,F(t),d*30,n(k),v)
def run_(inst,t,ks,gap=.055,d=.9,v=88):           # fast arpeggio: run_('harp',9.1,'F4 A4 C5 F5')
    for i,k in enumerate(ks.split()): note(inst,F(t+i*gap),d*30,n(k),v)
def tick8(inst,t0,t1,seq,step=.25,v=80):          # repeating pattern, '.' = rest: tick8('pizz',0,5,'A2 . E3 C3')
    q=seq.split();i=0;t=t0
    while t<t1-.1:
        if q[i%len(q)]!='.': note(inst,F(t),step*21,n(q[i%len(q)]),v-(8 if i%2 else 0))
        t+=step;i+=1
def roll(k,t0,t1,v0,v1,st=.073,timp=True):        # crescendo roll: timpani key or drum key
    m=int((t1-t0)/st)
    for i in range(m):
        v=v0+(v1-v0)*i/max(1,m)
        note('timp',F(t0+i*st),st*45,k,v) if timp else drum(F(t0+i*st),k,v)
def hit(t,c,ins=('brass','orch'),v=108,d=.33,cy=True):   # accent chord + cymbal: hit(48.2,'D6')
    stab(F(t),c,ins,v,d*30,57)
    if cy: drum(F(t),49,v); drum(F(t),36,122)
def oompah(t0,t1,bass='F2 C2',ch_='A3 C4',step=.37,v=96):   # comic tuba + bassoon
    t=t0;b=0;q=bass.split()
    while t<t1:
        if b%2==0: note('tuba',F(t),step*20,n(q[(b//2)%len(q)]),v)
        else: [note('bassoon',F(t),step*14,n(k),v-18) for k in ch_.split()]
        t+=step;b+=1
def groove(t0,t1,chords,v=70,**k): stride(F(t0),F(t1),chords,v,**k); brush(F(t0),F(t1),v-18)   # walking swing bed
def tune(inst,t,s,v=88,end=None,**k): mel(inst,F(t),s,v,F(end or END),**k)       # tune('clar',12,'E5:.5 A5:1 .:.5')
LV=dict(harp=-23,cello=-22,horn=-21,choir=-25,low=-20,cel=-24,honky=-29,piano=-26,banjo=-29,gtr=-27,epiano=-28,mute=-26,bass=-20,ebass=-19,tuba=-23,clar=-20,tpt=-22,fiddle=-20,sax=-22,brass=-20,orch=-19,strings=-22,trem=-24,glock=-25,xylo=-25,picc=-31,timp=-18,pizz=-21,bassoon=-22,harpsi=-22,vibes=-24,tbn=-20)
PAN=dict(piano=-.15,banjo=.35,clar=.25,tpt=-.3,fiddle=.25,glock=.3,xylo=-.3,pizz=-.2,brass=-.2,picc=.3,harpsi=.1,mute=.3,epiano=-.3)
def save():
    syn=T.Synth(samplerate=SR); sid=syn.sfload('FluidR3.sf3')
    def render(evs,prog,dr=False):
        syn.sounds_off_all() if hasattr(syn,'sounds_off_all') else None
        syn.program_select(9 if dr else 0,sid,128 if dr else 0,0 if dr else prog,dr) if dr else syn.program_select(0,sid,0,prog)
        c=9 if dr else 0; L=[]
        for a,b,k,v in evs: L+= [(a,1,k,v),(b,0,k,0)]
        L.sort(key=lambda x:(x[0],x[1])); out=np.zeros((N+SR,2),np.float32); pos=0
        for t,on,k,v in L+[(N/SR,2,0,0)]:
            p=min(N,int(t*SR)); 
            if p>pos: out[pos:p]=np.frombuffer(bytes(syn.generate(p-pos)),np.float32).reshape(-1,2); pos=p
            if on==1: syn.noteon(c,k,v)
            elif on==0: syn.noteoff(c,k)
        syn.generate(SR*3); return out[:N]
    mix=np.zeros((N,2),np.float32)
    for I,e in ev.items():
        x=render(e,PROG[I]); ab=np.abs(x).max(1); fr=np.sqrt(np.mean(x[:len(x)//1024*1024].reshape(-1,1024,2)**2,axis=(1,2))); fr=fr[fr>fr.max()*.12]; x=x*(10**(LV.get(I,-24)/20)/np.sqrt(np.mean(fr**2))); p=PAN.get(I,0); x=x*np.array([1-max(0,p),1+min(0,p)],np.float32); mix+=x; print(I,len(e),round(float(abs(x).max()),3))
    if D.get('d'): x=render(D['d'],0,True); mix+=x*.8
    # small room
    from scipy.signal import fftconvolve
    rng=np.random.default_rng(1); L=int(.55*SR); ir=rng.standard_normal((L,2))*np.exp(-np.arange(L)/SR*9)[:,None]; ir/=np.sqrt((ir**2).sum(0)); wet=np.stack([fftconvolve(mix[:,i],ir[:,i])[:N] for i in (0,1)],1)
    mix=mix+.16*wet; mix/=abs(mix).max()/.8; sf.write("music.wav",mix,SR)
