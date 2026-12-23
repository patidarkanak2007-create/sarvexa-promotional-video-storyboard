# lines -> scene and word times -> time.js
import sys,os,json,wave,re,subprocess,numpy as np
sys.path.insert(0,'film2');from lines import L
bt=.5;t=0;S=[0];N=[];i=0
dur=lambda i:(lambda w:w.getnframes()/w.getframerate())(wave.open(f'film2/vo/{i:02d}.wav'))
LEAD={0:.8};GAP={'.':.34,',':.12,'?':.36}
for s,ls in enumerate(L):
    t=S[-1]+LEAD.get(s,.6)
    for j,x in enumerate(ls):
        d=dur(i);N.append([round(t,3),round(t+d,3),s,x]);t+=d+(GAP[x[-1]] if j<len(ls)-1 else 0);i+=1
    t+=.5 if s<len(L)-1 else 3.6
    S.append(round(np.ceil(t/bt/2)*2*bt,4))
os.makedirs('aud',exist_ok=True)
W=None
if os.path.exists('film2/vo/asr.json'):W=json.load(open('film2/vo/asr.json'))
if W is None:
    from faster_whisper import WhisperModel
    m=WhisperModel("base.en",device="cpu",compute_type="int8",cpu_threads=4,local_files_only=True);W=[]
    for i in range(len(N)):
        a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'film2/vo/{i:02d}.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,'f4')
        W.append([[x.word.strip(),float(x.start)] for s in m.transcribe(a,word_timestamps=True,beam_size=1)[0] for x in s.words])
    json.dump(W,open('film2/vo/asr.json','w'))
out=[]
for (a,b,s,x),w in zip(N,W):
    k=x.split(' ')   # start time of every caption word, interpolated over characters between ASR words
    cw=np.cumsum([0]+[len(q)+1 for q in k])[:-1]/(len(x)+1);ca=np.cumsum([0]+[len(q[0])+1 for q in w]);ca=ca[:-1]/ca[-1]
    out.append([a,b,s,x,[round(a+float(v),2) for v in np.interp(cw,ca,[q[1] for q in w])]])
open('film2/time.js','w').write('window.T2='+json.dumps({'S':S,'L':out},separators=(',',':')))
print('total',S[-1],S)
if len(sys.argv)>1:
    for (a,b,s,x),w in zip(N,W):print(round(a,1),x,'|',' '.join(q[0] for q in w))
