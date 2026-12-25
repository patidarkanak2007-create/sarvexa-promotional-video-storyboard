import librosa,sys,glob,json,soundfile as sf,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('models/wm',device='cpu',compute_type='int8',cpu_threads=4)
R={}
for f in sorted(sum([glob.glob(a) for a in sys.argv[1:]],[])):
    s,_=m.transcribe(librosa.load(f,sr=16000)[0],language='hi',word_timestamps=True,beam_size=2,temperature=0,vad_filter=False);w=[(x.word.strip(),round(x.start,2),round(x.end,2)) for g in s for x in g.words]
    a,sr=sf.read(f);R[f]=w;print(f,round(len(a)/sr,2),' '.join(f'{x[0]}@{x[1]}' for x in w),flush=True)
json.dump(R,open('asr.json','w'),ensure_ascii=False)
