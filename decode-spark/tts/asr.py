import sys,soundfile as sf,numpy as np
from faster_whisper import WhisperModel
def rs(f):
    a,sr=sf.read(f);t=np.arange(0,len(a)/sr,1/16000);return np.interp(t,np.arange(len(a))/sr,a).astype('float32')
m=WhisperModel('small',compute_type='int8',cpu_threads=4)
for d in sys.argv[1:]:
    for n in range(1,10):
        for l in ('hi',) if n in(1,6,7,8,9) else ('en',):
            s,_=m.transcribe(rs(f'{d}/{n:02d}.wav'),language=l,beam_size=3);print(d,n,' '.join(x.text for x in s),flush=True)
