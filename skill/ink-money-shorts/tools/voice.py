"""voice.py — script.json + voice takes -> voice.wav, marks.json (line times), env.json (mouth), cap.json (captions).
script.json = {"voices":{"narr":"el/narr.mp3","b":"el/banker.mp3"},
 "lines":[{"id":"hook","src":"narr","who":"n","text":"spoken words","cap":"optional caption text if it should differ","gap":0.2}, ...]}
- One take per voice; that take holds all of that voice's lines in script order.
- who = caption colour: n narrator, a/b/c characters. gap = silence after the line (0.2 normal, 0.4 beat, 0.8-1.7 dramatic).
- Force a caption break with " | " inside cap (or text)."""
import json,re,subprocess,sys,difflib,numpy as np,soundfile as sf,pyloudnorm as Y
from scipy.signal import butter,sosfilt
from faster_whisper import WhisperModel
SR=44100; J=json.load(open('script.json')); WM=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2)
norm=lambda s:re.sub(r"[^a-z0-9]","",s.lower())
def load(f,sr): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar',str(sr),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def words(f): return [(w.word.strip(),float(w.start),float(w.end)) for s in WM.transcribe(load(f,16000).astype(np.float32),word_timestamps=True,condition_on_previous_text=False)[0] for w in s.words]
def align(tok,W,t_end):
    """time (start,end) for each script token; unmatched ones are interpolated by length"""
    a=[norm(x) for x in tok]; b=[norm(w[0]) for w in W]; T=[None]*len(a)
    for i,j,k in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():
        for q in range(k): T[i+q]=(W[j+q][1],W[j+q][2])
    i=0; ok=sum(t is not None for t in T)
    while i<len(T):
        if T[i] is None:
            j=i
            while j<len(T) and T[j] is None: j+=1
            t0=T[i-1][1] if i else (W[0][1] if W else 0); t1=T[j][0] if j<len(T) else max(t0+.3*(j-i),W[-1][2] if W else t_end); L=[len(a[q])+1 for q in range(i,j)]; c=np.concatenate([[0],np.cumsum(L)])/sum(L)
            for q in range(i,j): T[q]=(t0+(t1-t0)*c[q-i],t0+(t1-t0)*c[q-i+1])
            i=j
        else: i+=1
    return T,ok/max(1,len(T))
clean=lambda s:[x for x in s.replace('|',' ').replace('—',' ').split() if norm(x)]
lev=lambda x,t=-18:x*10**((t-Y.Meter(SR).integrated_loudness(np.concatenate([x]*3)))/20)
def polish(x,low):
    x=lev(x); x=sosfilt(butter(2,75,'high',fs=SR,output='sos'),x); f=lambda x,a,b,g:x+g*sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
    if low: x=f(x,110,240,.18)
    x=f(x,2500,6500,.32); e=np.sqrt(np.convolve(x**2,np.ones(900)/900,'same'))+1e-6; g=np.where(e>.10,(e/.10)**(1/2.6-1),1); return lev(x*np.convolve(g,np.hanning(1800)/np.hanning(1800).sum(),'same'))
def runs(x,db=-31,ms=.12):
    h=int(SR*.01); e=np.array([np.sqrt(np.mean(x[i:i+h]**2)+1e-12) for i in range(0,len(x)-h,h)]); on=20*np.log10(e/e.max())>db; r=[];s=None;l=0
    for i,o in enumerate(on):
        if o:
            if s is None: s=i
            elif i-l>ms*100: r.append((s*.01,(l+1)*.01)); s=i
            l=i
    if s is not None: r.append((s*.01,(l+1)*.01))
    return r
def ed(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a):
        c=[i+1]
        for j,y in enumerate(b): c.append(min(p[j+1]+1,c[j]+1,p[j]+(x!=y)))
        p=c
    return p[-1]
NUM={'1':'one','2':'two','3':'three','4':'four','5':'five','6':'six','7':'seven','8':'eight','9':'nine','0':'zero'}
def spell(s):
    try: from num2words import num2words as nw
    except Exception: nw=None
    s=s.lower().replace('$',' dollars ').replace('%',' percent ').replace(',','')
    if nw: s=re.sub(r'\b(1[0-9]|20)(\d\d)\b(?!\.)',lambda m:nw(int(m[1]))+(' oh '+nw(int(m[2])) if 0<int(m[2])<10 else ' '+(nw(int(m[2])) if int(m[2]) else 'hundred')),s); s=re.sub(r'\d+(\.\d+)?',lambda m:nw(float(m[0]) if '.' in m[0] else int(m[0])),s)
    return re.sub(r'[^a-z0-9]','',s)
def hear(x16,prompt=None):
    x=np.concatenate([np.zeros(4800),x16,np.zeros(6400)]).astype(np.float32); return [(w.word.strip(),float(w.start)-.3,float(w.end)-.3) for q in WM.transcribe(x,word_timestamps=True,condition_on_previous_text=False,language='en')[0] for w in q.words]
first=J['lines'][0]['src']; S={};RN={};CUT={}; from math import inf
def match(k,x16,L,want,db,ms):
    """split the take at pauses, listen to every chunk, then choose which chunks belong to which line (least text difference)"""
    R=runs(S[k],db,ms); txt=[spell(' '.join(w[0] for w in hear(x16[int(max(0,s-.04)*16000):int((e+.08)*16000)]))) for s,e in R]; n_,m_=len(R),len(L)
    if n_<m_: return None
    D=[[inf]*(n_+1) for _ in range(m_+1)]; B=[[None]*(n_+1) for _ in range(m_+1)]; skip=np.concatenate([[0],np.cumsum([1.5+.35*len(t) for t in txt])])
    D[0]=[float(x) for x in skip]
    for i in range(1,m_+1):
        for j in range(1,n_+1):
            for q in range(max(0,j-14),j):
                if D[i-1][q]==inf: continue
                gap=(R[q][0]-R[q-1][1]) if q else 1; c=D[i-1][q]+ed(''.join(txt[q:j]),want[i-1])-2.5*min(.8,gap)
                if c<D[i][j]: D[i][j]=c;B[i][j]=('u',q)
            if D[i][j-1]+1.5+.35*len(txt[j-1])<D[i][j]: D[i][j]=D[i][j-1]+1.5+.35*len(txt[j-1]);B[i][j]=('s',j-1)
    i,j=m_,n_; seg=[]; drop=[]
    while i>0:
        o,q=B[i][j]
        if o=='s': drop.append(q); j=q
        else: seg.append((q,j)); i-=1; j=q
    seg=[list(x) for x in seg[::-1]]; d=[ed(''.join(txt[q:j]),w)/max(1,len(w)) for (q,j),w in zip(seg,want)]
    return sum(x>.34 for x in d),sum(d),seg,R,txt,d,drop
for k,f in J['voices'].items():
    S[k]=polish(load(f,SR),k==first); L=[l for l in J['lines'] if l['src']==k]; x16=load(f,16000); want=[spell(l['text']) for l in L]; best=None
    for db,ms in((-27,.09),(-22,.065),(-31,.12)):
        r=match(k,x16,L,want,db,ms)
        if r and (best is None or r[:2]<best[:2]): best=r
        if best and best[0]==0: break
    if best is None: sys.exit(f'{k}: fewer pauses than lines — regenerate the take')
    bad,_,seg,R,txt,d,drop=best; RN[k]=runs(S[k],-31,.12)
    for (q,j),l,w in zip(seg,L,d):
        if w>.34: print(f"  ! {k}/{l['id']}: wanted '{l['text']}' heard '{''.join(txt[q:j])}'")
    junk=[]                                    # short scraps are word endings: keep them with the nearer line; laughs/breaths/repeats go
    for q in sorted(drop):
        if len(txt[q])>6 or re.fullmatch(r'(ha|he|h|hm+|uh|um|ah|oh)*',txt[q]): junk.append(q); continue
        near=min(range(len(seg)),key=lambda i:min(abs(R[q][0]-R[seg[i][1]-1][1]),abs(R[seg[i][0]][0]-R[q][1]))); seg[near]=[min(seg[near][0],q),max(seg[near][1],q+1)]
    if junk: print('  left out:',[(txt[q],round(R[q][0],1)) for q in junk])
    h=441; en=np.array([np.mean(S[k][i:i+h]**2) for i in range(0,len(S[k])-h,h)])
    def quiet(a,b): a,b=int(a*100),max(int(a*100)+1,int(b*100)); return (a+int(np.argmin(np.convolve(en[a:b],np.ones(3)/3,'same'))))*.01
    cut=[]
    for i,(q,j) in enumerate(seg):
        pe=R[q-1][1] if q else 0; nx=R[j][0] if j<len(R) else len(S[k])/SR; cut.append((quiet(pe,R[q][0]) if q else 0,quiet(R[j-1][1],nx) if j<len(R) else nx))
    print(f'{k}: {len(L)} lines, {bad} doubtful'); CUT[k]=iter(cut)
def piece(n,a,b,cap):
    R=[(max(s,a),min(e,b)) for s,e in RN[n] if min(e,b)-max(s,a)>.04]; o=[]
    for i,(s,e) in enumerate(R):
        g=S[n][int(max(0,s-.05)*SR):int((e+.10)*SR)].copy(); f=int(.012*SR); g[:f]*=np.linspace(0,1,f); g[-f*3:]*=np.linspace(1,0,f*3); o.append(g)
        if i<len(R)-1: o.append(np.zeros(int(max(0,min(R[i+1][0]-e-.15,cap-.15))*SR)))
    return np.concatenate(o)
out=[np.zeros(int(.06*SR))];n=len(out[0]);M={}
for l in J['lines']:
    a,b=next(CUT[l['src']]); x=piece(l['src'],a,b,l.get('pause',.26)); g=np.zeros(int(l.get('gap',.22)*SR)); M[l['id']]=[round(n/SR,3),round((n+len(x))/SR,3)]; out+=[x,g]; n+=len(x)+len(g)
v=np.concatenate(out); sf.write('voice.wav',v,SR); M['end']=round(len(v)/SR,3); json.dump(M,open('marks.json','w'))
h=SR//24; e=np.array([np.sqrt(np.mean(v[i:i+h]**2)) for i in range(0,len(v),h)]); json.dump([round(float(min(1,x/np.percentile(e,96))),3) for x in e],open('env.json','w'))
# captions: re-listen to the assembled voice, line by line
V16=load('voice.wav',16000); G=[]; fix=J.get('caption_times',{})
for l in J['lines']:
    s0,e0=M[l['id']]; raw=(l.get('cap') or l['text']).upper().replace('—',' '); tok=clean(raw); rr=runs(v[int(s0*SR):int(e0*SR)],ms=.14); ws=[(w,s0+a,s0+b) for w,a,b in hear(V16[int(s0*16000):int(e0*16000)])]; T,ok=align(tok,ws or [('',s0,e0)],e0); T=[max(s0,t[0]) for t in T]
    # a word never starts inside a silence: push it to the next spoken chunk
    for i,t in enumerate(T):
        for (a1,b1),(a2,b2) in zip(rr,rr[1:]):
            if s0+b1-.06<=t<s0+a2: T[i]=s0+a2
    T[0]=s0+(rr[0][0] if rr else 0)
    if l['id'] in fix: T=fix[l['id']]
    for i in range(1,len(T)): T[i]=max(T[i],T[i-1]+.08)
    it=iter(T); cur=[]
    def flush():
        global cur
        if cur: G.append({'who':l.get('who','n'),'w':cur,'a':round(max(0,cur[0][1]-.04),3),'e':e0}); cur=[]
    for x in raw.split():
        if x=='|': flush(); continue
        if not norm(x): continue
        t=next(it); y=x.strip('.,;:"“”') if not x.endswith(('?','!','...')) else x.strip('"“”')
        if len(cur)>=3 or sum(len(c[0])+1 for c in cur)+len(y)>17: flush()
        cur.append([y,round(t,3)])
        if x[-1] in '.,;:?!': flush()
    flush()
for i,c in enumerate(G): c['b']=round(min(G[i+1]['a'] if i+1<len(G) else 1e9,c.pop('e')+.22),3)
json.dump(G,open('cap.json','w')); print('length',M['end'],'s'); print(' '.join(f"{k}:{x[0]}-{x[1]}" for k,x in M.items() if k!='end')); print(' | '.join(f"{c['a']:.2f} "+' '.join(w[0] for w in c['w']) for c in G))
