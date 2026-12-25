# Voice: Veena (maya-research/veena-tts, Apache 2.0), speaker maitri, as a GGUF file. vo.py script-hi.json 1,2 maitri <out folder>; pick the best take of each line.
import sys,json,time,os,numpy as np,soundfile as sf,torch
from llama_cpp import Llama
torch.jit.script=lambda f,*a,**k:f
from snac import SNAC
from tokenizers import Tokenizer
B=128266;tk=Tokenizer.from_file('hf/tokenizer.json');m=Llama(os.environ.get('GG','veena.gguf'),n_ctx=2048,n_threads=int(sys.argv[5]) if len(sys.argv)>5 else 4,verbose=False);sn=SNAC.from_pretrained('hubertsiuzdak/snac_24khz').eval();print('loaded',flush=True)
T=json.load(open(sys.argv[1]));O=sys.argv[4];os.makedirs(O,exist_ok=True)
for sd in sys.argv[2].split(','):
  for sp in sys.argv[3].split(','):
    for i,x in enumerate(T,1):
        if not x: continue
        t=time.time();p=[128259,*tk.encode(f'<spk_{sp}> {x}',add_special_tokens=False).ids,128260,128261,128257];o=[]
        m.reset();m.set_seed(int(sd)*100+i)
        for k in m.generate(p,temp=.45,top_p=.9,top_k=0,min_p=0,repeat_penalty=1.05):
            if k in(128258,128262) or len(o)>1400:break
            if B<=k<B+7*4096:o.append(k-B)
        o=o[:len(o)//7*7];r=np.array(o).reshape(-1,7)-np.arange(7)*4096;ok=((r>=0)&(r<4096)).all(1);r=r[ok]
        c=[torch.tensor(q.copy()).long().reshape(1,-1) for q in(r[:,0],r[:,[1,4]],r[:,[2,3,5,6]])]
        with torch.no_grad():a=sn.decode(c).squeeze().numpy()
        sf.write(f'{O}/{i:02d}_{sp}{sd}.wav',a,24000);print(i,sp,sd,round(len(a)/24000,2),'bad',int((~ok).sum()),round(time.time()-t),flush=True)
