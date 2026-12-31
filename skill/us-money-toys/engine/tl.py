# timeline of one film. FILM=folder; folder/spec.py gives SRC, WHO, SEQ. long pauses inside a line are shortened
import os,json,importlib.util,numpy as np
D=os.environ['FILM']; sp=importlib.util.spec_from_file_location('spec',D+'/spec.py'); spec=importlib.util.module_from_spec(sp); sp.loader.exec_module(spec)
SRC,WHO,SEQ,RATE,TAIL=spec.SRC,spec.WHO,spec.SEQ,spec.RATE,getattr(spec,'TAIL',2.4)
SRC={k:os.path.join(D,f) for k,f in SRC.items()}  # voice files live in <film>/vo/
KEEP=.15
def sil(f):
    p=f.replace('.wav','.sil.json')
    if not os.path.exists(p):
        import subprocess,re
        o=subprocess.run(f'ffmpeg -hide_banner -i {f} -af silencedetect=noise=-38dB:d=0.20 -f null -',shell=True,capture_output=True,text=True).stderr; q=[float(x) for x in re.findall(r'silence_(?:start|end): ([-0-9.]+)',o)]; json.dump([[a,b] for a,b in zip(q[::2],q[1::2])],open(p,'w'))
    return json.load(open(p))
SIL={k:sil(v) for k,v in SRC.items()}
def pieces(v,a,b):
    """kept stretches of the source between a and b"""
    P=[];x=a
    for s,e in SIL[v]:
        if e<=a or s>=b: continue
        s2,e2=max(s,a),min(e,b)
        if e2-s2>KEEP and s2>a+.01 and e2<b-.01: P.append((x,s2+KEEP*.45));x=e2-KEEP*.55
    P.append((x,b)); return P
NAR=[];_t=0.
for v,a,b,g in SEQ: _t+=g; r=RATE if WHO[v]=='n' else 1.0; P=pieces(v,a,b); NAR.append((v,a,b,_t,r,P)); _t+=sum(q-p for p,q in P)/r
END=_t;DUR=round(END+TAIL,1)
def T(v,s,nth=0):
    for w,a,b,t,r,P in NAR:
        if w==v and a-.06<=s<=b+.06:
            c=0.
            for p,q in P:
                if s<=p: return t+c/r
                if s<=q: return t+(c+s-p)/r
                c+=q-p
            return t+c/r
    # in a gap between two lines of the same voice: slide across the gap
    L=[(a,b,t,t+sum(q-p for p,q in P)/r) for w,a,b,t,r,P in NAR if w==v]
    for (a,b,t,e),(a2,b2,t2,e2) in zip(L[:-1],L[1:]):
        if b<s<a2: return e+(t2-e)*(s-b)/(a2-b)
    return L[0][2]-(L[0][0]-s) if s<L[0][0] else L[-1][3]+(s-L[-1][1])
if __name__=='__main__':
    for x in NAR: print(x[0],x[1],x[2],'->',round(x[3],2),round(x[3]+sum(q-p for p,q in x[5])/x[4],2))
    print('DUR',DUR,'frames',int(round(DUR*30)))
