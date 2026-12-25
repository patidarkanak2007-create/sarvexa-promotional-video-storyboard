import librosa,sys,glob,json,os
from faster_whisper import WhisperModel
m=WhisperModel('models/wm',device='cpu',compute_type='int8',cpu_threads=4)
R=json.load(open('asr_f.json')) if os.path.exists('asr_f.json') else {}
for f in sorted(sum([glob.glob(a) for a in sys.argv[1:]],[])):
    if f in R:continue
    s,_=m.transcribe(librosa.load(f,sr=16000)[0],language='hi',word_timestamps=True,beam_size=2,temperature=0);w=[(x.word.strip(),round(x.start,2),round(x.end,2)) for g in s for x in g.words]
    R[f]=w;print(f,' '.join(f'{x[0]}@{x[1]:.2f}' for x in w),flush=True);json.dump(R,open('asr_f.json','w'),ensure_ascii=False)
