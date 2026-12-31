import numpy as np,soundfile as sf,subprocess,re
import os,sys;sys.path.insert(0,os.environ['FILM'])
from snd import rev,filt,sr,N
from film import S
import tl
from tl import DUR
from scipy.ndimage import gaussian_filter1d,maximum_filter1d
Z=np.load(tl.D+'/au/stems.npz');mus,fx,wet=[Z[k].astype(float) for k in('mus','fx','wet')];V=np.load(tl.D+'/au/vo.npz');v=sum(V[k].astype(float) for k in V.files)[:N]
def pres(x): return x+.32*filt(x,2500,7000)
v=pres(v);vo=np.stack([v,v],1);vo=vo+rev(vo)[:N]*.05
e=np.abs(v)[::48];e=np.clip(gaussian_filter1d(maximum_filter1d(e,220),60)/.16,0,1);duck=np.interp(np.arange(N)/sr,np.arange(len(e))*48/sr,1-.62*e)[:,None]
mus=filt(mus+rev(mus)[:N]*.22,35);w=np.sqrt(gaussian_filter1d((mus**2).mean(1)[::48],1100)+1e-12);tg=10**(-23/20);gn=np.clip((tg/w)**.75,1.,3.2);mus=mus*np.interp(np.arange(N)/sr,np.arange(len(gn))*48/sr,gn)[:,None]*1.12;M=mus*duck*1.0;Fx=(fx+rev(fx)[:N]*.10)*(.50+.50*duck)*1.0;x=M+Fx+vo*1.25+wet*.45
x=np.tanh(x*.9)/.9
r=lambda a,s,t:20*np.log10(np.sqrt((a[int(s*sr):int(t*sr)]**2).mean())+1e-9)
if __name__=='__main__':
    ks=list(S.items())+[('x',DUR)]
    for (k,a),(_,b) in zip(ks[:-1],ks[1:]): print(f'{k:7}{a:6.1f}',*(f'{r(q,a,b):6.1f}' for q in(M,Fx,vo*1.25)))
    sf.write(tl.D+'/au/raw.wav',x.astype(np.float32),sr,subtype='FLOAT')
    def lufs(f): o=subprocess.run(f'ffmpeg -hide_banner -i {f} -af ebur128=peak=true -f null -',shell=True,capture_output=True,text=True).stderr; o=o[o.rindex('Summary'):]; return float(re.search(r'I:\s+(-?[\d.]+)',o)[1]),float(re.search(r'Peak:\s+(-?[\d.]+)',o)[1])
    g=-14.0-lufs(tl.D+'/au/raw.wav')[0]
    for _ in range(3):
        subprocess.run(f'ffmpeg -y -v error -i {tl.D}/au/raw.wav -af "volume={g}dB,aresample=192000,alimiter=limit=0.78:attack=4:release=60:level=false,aresample=48000" -c:a pcm_s24le {tl.D}/au/mix.wav',shell=True,check=True); L=lufs(tl.D+'/au/mix.wav'); g+=-14.0-L[0]
    print(L)
