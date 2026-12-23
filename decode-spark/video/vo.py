import sys,json,os,onnxruntime as rt,soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
v,sp,out=sys.argv[1],float(sys.argv[2]),sys.argv[3]
L=json.load(open(sys.argv[4]))
k=Kokoro.from_session(rt.InferenceSession('kokoro-v1.0.onnx',providers=['CPUExecutionProvider']),'voices-v1.0.bin')
os.makedirs(out,exist_ok=True);r=[]
for i,t in enumerate(L):
    a,sr=k.create(t,voice=v,speed=sp,lang='hi');j=np.where(abs(a)>.01)[0];a=a[max(0,j[0]-500):j[-1]+2000];sf.write(f'{out}/{i+1:02d}.wav',a,sr);r.append(round(len(a)/sr,2))
print(v,r,sum(r))
