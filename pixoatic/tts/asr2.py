# word timings for the captions
from faster_whisper import WhisperModel
import json,subprocess,numpy as np
m=WhisperModel("base.en",device="cpu",compute_type="int8",local_files_only=True)
o=[]
for n,t0,*_ in json.load(open('vo/len.json')):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'vo/{n:02d}.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,'f4')
    w=[(x.word.strip(),round(t0+float(x.start),2)) for s in m.transcribe(a,word_timestamps=True)[0] for x in s.words]; o.append(w); print(n,' '.join(x[0] for x in w))
json.dump(o,open('vo/words.json','w'))
