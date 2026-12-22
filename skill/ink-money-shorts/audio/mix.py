"""voice.wav + music.wav + sfx.wav -> mix.wav (ducked, -14 LUFS, peak <= -1 dB)"""
import numpy as np, soundfile as sf, pyloudnorm as P
from scipy.signal import butter,sosfilt
SR=44100; v,_=sf.read('voice.wav'); m,_=sf.read('music.wav'); s,_=sf.read('sfx.wav'); N=len(m); v=np.pad(v,(0,max(0,N-len(v))))[:N]
M=P.Meter(SR); g=lambda x,t:x*10**((t-M.integrated_loudness(x))/20)
v=g(np.stack([v+.35*sosfilt(butter(2,[2200,6500],'band',fs=SR,output='sos'),v)]*2,1),-15); m=g(m,-23.5); s=g(s,-23)
# duck
e=np.abs(v[:,0]); k=int(.012*SR); e=np.sqrt(np.convolve(e**2,np.ones(k*4)/(k*4),'same')); from scipy.ndimage import maximum_filter1d
e=maximum_filter1d(e,int(.18*SR)); r=np.clip(e/.06,0,1); r=np.convolve(r,np.hanning(int(.12*SR))/np.hanning(int(.12*SR)).sum(),'same')[:,None]
x=v*1.06+m*(1-.55*r)*1.35+s*(1-.58*r)
sf.write('mix_raw.wav',x/max(1,abs(x).max()/.98),SR); print('v/m/s',[round(M.integrated_loudness(q),1) for q in (v,m*(1-.42*r)*1.35,s*(1-.22*r))])

import subprocess
subprocess.run(['ffmpeg','-v','error','-y','-i','mix_raw.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.84:level=false','-ar','48000','mix.wav'],check=True)
