import sys,soundfile as sf,numpy as np
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=2)
for f in sys.argv[1:]:
    x,sr=sf.read(f); x=resample_poly(x,1,3).astype('f4')
    seg,_=m.transcribe(x,language='hi',word_timestamps=True)
    print('==',f)
    for s in seg:
        print(' '.join(f"{w.word.strip()}[{w.start:.2f}-{w.end:.2f}]" for w in s.words))
