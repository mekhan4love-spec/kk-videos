"""hear.py <mix or video> — speech recognition on the finished mix; lists script words that music/SFX may be masking"""
import sys,json,re,subprocess,difflib,numpy as np
from faster_whisper import WhisperModel
n=lambda s:re.sub(r"[^a-z0-9]","",s.lower()); m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2)
def W(f):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32); return [(w.word.strip(),w.start) for s in m.transcribe(a,word_timestamps=True,condition_on_previous_text=False)[0] for w in s.words]
A,B=W('voice.wav'),W(sys.argv[1]); a,b=[n(x[0]) for x in A],[n(x[0]) for x in B]; lost=[]
for t,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
    if t in('replace','delete') and ''.join(a[i:j])!=''.join(b[k:l]): lost.append(f"{A[i][1]:.1f}s '{' '.join(x[0] for x in A[i:j])}' heard '{' '.join(x[0] for x in B[k:l])}'")
print('PASS' if len(lost)<=2 else 'FAIL','masked words:',lost or 'none')
