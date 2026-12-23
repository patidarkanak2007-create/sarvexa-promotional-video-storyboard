from faster_whisper import WhisperModel
import json,librosa
m=WhisperModel("base.en",device="cpu",compute_type="int8",local_files_only=True)
T=json.load(open('vo/len.json'));o=[]
for n,t0,*_ in T:
    a,_=librosa.load(f'vo/{n:02d}.wav',sr=16000)
    s,_=m.transcribe(a,word_timestamps=True); w=[(x.word.strip(),float(round(t0+x.start,2))) for y in s for x in y.words]; o.append(w); print(n,w)
json.dump(o,open('vo/words.json','w'))
