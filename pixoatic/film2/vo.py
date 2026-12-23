# film 2 voice: python3 film2/vo.py SHARD SHARDS   (run where the Kokoro model files are; KOK=folder)
import sys,os,re,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from lines import L
import onnxruntime as rt,soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
K=os.environ.get('KOK','.');o=rt.SessionOptions();o.intra_op_num_threads=1
k=Kokoro.from_session(rt.InferenceSession(K+'/kokoro-v1.0.onnx',o,providers=['CPUExecutionProvider']),K+'/voices-v1.0.bin')
VO=.8*k.get_voice_style('am_onyx')+.2*k.get_voice_style('am_fenrir')
a,b=map(int,sys.argv[1:3])
SAY={'MCP':'M C P','3D':'three D','OpenCode':'Open Code','RCA':'R C A','re-investigates':'reinvestigates','re-checks':'rechecks','summarised':'summarized','analysed':'analyzed','hotfix':'hot fix'}
stand=k.tokenizer.phonemize("Pixoatic",'en-us').strip()
for i,t in enumerate([t for s in L for t in s]):
    if i%b!=a or os.path.exists(f"film2/vo/{i:02d}.wav"): continue
    x=t
    for p,q in SAY.items(): x=x.replace(p,q)
    x=re.sub(r'\bPO\b','Pixoatic',x)
    if x.endswith('.') and len(x)<75: x=x[:-1]+'!'
    p=k.tokenizer.phonemize(x,'en-us').replace(stand,"pˈoʊ")
    w,sr=k.create(p,voice=VO,speed=1.12,is_phonemes=True);j=np.where(abs(w)>.01)[0];w=w[max(0,j[0]-300):j[-1]+1500]
    sf.write(f'film2/vo/{i:02d}.wav',w,sr)
