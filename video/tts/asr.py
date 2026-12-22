import sys,json
from faster_whisper import WhisperModel
import soundfile as sf,numpy as np
from scipy.signal import resample_poly
l=sys.argv[1];m=WhisperModel('small',compute_type='int8',cpu_threads=2);o={}
for n in range(1,13):
    if n==2: continue
    s,_=m.transcribe(resample_poly(sf.read(f'{l}/{n:02d}.wav')[0],2,3).astype('float32'),language=l,word_timestamps=True,beam_size=1)
    w=[(x.word.strip(),round(x.start,2),round(x.end,2)) for g in s for x in g.words];o[n]=w
    print(n,' '.join(f'{a}@{b}' for a,b,c in w),flush=True)
json.dump(o,open(f'{l}/words.json','w'),ensure_ascii=False)
