# One female voice (Kokoro hf_alpha) for the whole ad, then a livelier melody and word stress with WORLD.
# Usage: vo.py <folder with kokoro-v1.0.onnx and voices-v1.0.bin>. Lines are [speed, melody widening, pitch up in semitones, text].
import sys,json,os,onnxruntime as rt,soundfile as sf,numpy as np,pyworld as w
from scipy.ndimage import gaussian_filter1d as G
from kokoro_onnx import Kokoro
M=sys.argv[1];k=Kokoro.from_session(rt.InferenceSession(M+'/kokoro-v1.0.onnx',providers=['CPUExecutionProvider']),M+'/voices-v1.0.bin')
O=sys.argv[2] if len(sys.argv)>2 else 'tts';os.makedirs(O,exist_ok=True)
for i,(s,x,p,t) in enumerate(json.load(open('script-hi.json')),1):
    a,sr=k.create(t,voice='hf_alpha',speed=s,lang='hi');j=np.where(abs(a)>.01)[0];a=a[max(0,j[0]-400):j[-1]+1800].astype('float64')
    f,tt=w.harvest(a,sr,f0_floor=120,f0_ceil=520);f=w.stonemask(a,f,tt,sr);sp=w.cheaptrick(a,f,tt,sr);ap=w.d4c(a,f,tt,sr)
    v=f>0;l=np.interp(np.arange(len(f)),np.where(v)[0],np.log(f[v]));l=G(l,3);m=np.median(l[v]);d=(l-m)*x
    d=np.log(2)/12*np.where(d>0,9.5,7)*np.tanh(d/(np.log(2)/12*np.where(d>0,9.5,7)))      # soft limit: +9.5 / -7 semitones
    g=np.where(v,np.exp(m+d+p*np.log(2)/12),0)
    sp*=(10**(np.clip(G(d,4)*12/np.log(2)*.55,-3,4)/10))[:,None]                              # high (stressed) words also get louder
    y=w.synthesize(g,sp,ap,sr);y=y/abs(y).max()*.9;sf.write(f'{O}/{i:02d}.wav',y,sr);print(i,round(len(y)/sr,2))
