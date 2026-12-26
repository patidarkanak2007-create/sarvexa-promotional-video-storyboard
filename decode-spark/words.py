# transcribes each take: checks wording and gets word times
import json,glob,soundfile as sf,numpy as np
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
m=WhisperModel('small.en',compute_type='int8',cpu_threads=4);o={}
for f in sorted(glob.glob('vf/[01]*.wav')):
    a,sr=sf.read(f);x=resample_poly(a,2,3).astype('f4')
    s,_=m.transcribe(x,language='en',word_timestamps=True,beam_size=2);w=[(q.word.strip(),round(q.start,2),round(q.end,2)) for g in s for q in g.words]
    X=np.abs(np.fft.rfft(a));o[f]=w;fr=[np.sqrt((a[i:i+1200]**2).mean()) for i in range(0,len(a)-1200,1200)]
    print(f,round(len(a)/sr,2),'peak%.2f'%abs(a).max(),' '.join(f'{p}@{q}' for p,q,_ in w))
json.dump(o,open('words.json','w'))
