import numpy as np,soundfile as sf,subprocess,os,tl
from tl import *
from scipy.signal import butter,sosfiltfilt
from scipy.ndimage import gaussian_filter1d
sr=48000; os.makedirs(D+'/au',exist_ok=True); N=int(DUR*sr); W=sorted(set(WHO.values())); out={k:np.zeros(N) for k in W}
X={k:sf.read(f)[0] for k,f in SRC.items()}; hp=butter(2,75,'hp',fs=sr,output='sos'); n=int(.008*sr)
for i,(v,a,b,t,r,P) in enumerate(NAR):
    y=np.zeros(0)
    for p,q in P:
        s=X[v][int(p*sr):int(q*sr)].copy(); m=min(n,len(s)//3); s[:m]*=np.linspace(0,1,m); s[-m:]*=np.linspace(1,0,m); y=np.concatenate([y,s])
    if r!=1: sf.write('/tmp/_a.wav',y,sr); subprocess.run(f'ffmpeg -y -v error -i /tmp/_a.wav -af rubberband=tempo={r}:pitchq=quality:transients=crisp:formant=preserved /tmp/_b.wav',shell=True,check=True); y=sf.read('/tmp/_b.wav')[0]
    y=sosfiltfilt(hp,y); L=np.sqrt((y[np.abs(y)>.02]**2).mean()); y=y*.125/L; j=int(t*sr); out[WHO[v]][j:j+len(y)]+=y[:max(0,N-j)]
np.savez(D+'/au/vo.npz',**{k:v.astype(np.float32) for k,v in out.items()}); env={}
for k,x in out.items(): e=np.sqrt(gaussian_filter1d(x**2,.018*sr))[::400]; env[k]=np.clip(e/.16,0,1.1)
np.savez(D+'/au/env.npz',**env); sf.write(D+'/vo.wav',sum(out.values()),sr)
