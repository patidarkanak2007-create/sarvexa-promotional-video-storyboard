import sys,json,numpy as np,soundfile as sf
sys.path.insert(0,'..');from sell_lines import R
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin');D=json.load(open('sell/dur.json'))
for i,sp in R:
    a,sr=k.create(sp,voice='hf_alpha',speed=1.17,lang='hi');q=np.where(abs(a)>.012)[0];a=a[max(0,q[0]-400):q[-1]+1200];sf.write(f'sell/{i}.wav',a,sr);D[i]=round(len(a)/sr,3)
json.dump(D,open('sell/dur.json','w'));print({i:D[i] for i,_ in R})
