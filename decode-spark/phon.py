# Phoneme-level pronunciation check: what is actually SAID (no language model guessing the word) vs the expected sounds
import sys,json,re,torch,soundfile as sf,numpy as np
from scipy.signal import resample_poly
from transformers import Wav2Vec2ForCTC
V={v:k for k,v in json.load(open('ph/vocab.json')).items()};m=Wav2Vec2ForCTC.from_pretrained('ph').eval()
def said(a,sr):
    x=resample_poly(a,16000//np.gcd(sr,16000),sr//np.gcd(sr,16000)).astype('f4');x=np.pad(x,(3200,3200));x=(x-x.mean())/x.std()
    with torch.inference_mode():p=m(torch.from_numpy(x)[None]).logits[0].softmax(-1)
    i=p.argmax(-1).tolist();o=[];l=-1
    for n,k in enumerate(i):
        if k!=l and V[k] not in('<pad>','<s>','</s>','<unk>','|'):o.append((V[k],round(n*.02-.2,2),round(p[n,k].item(),2)))
        l=k
    return o
if __name__=='__main__':
    for f in sys.argv[1:]:
        a,sr=sf.read(f);print(f,' '.join(x[0] for x in said(a,sr)),flush=True)
