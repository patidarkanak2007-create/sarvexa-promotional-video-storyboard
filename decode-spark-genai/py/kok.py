import sys;sys.path.insert(0,'py')
import numpy as np,onnxruntime as rt,soundfile as sf
from lines import L
from kokoro_onnx import Kokoro
V={v:np.fromfile(f'models/{v}.bin','f4').reshape(-1,1,256) for v in['hf_alpha','hf_beta','hm_omega','hm_psi']}
np.savez('models/voices.npz',**V);import os;os.replace('models/voices.npz','models/voices.bin')
k=Kokoro('models/kokoro.onnx','models/voices.bin')
for v in V:
  for n,t in enumerate(L):
    a,sr=k.create(t,voice=v,speed=1.0,lang='hi');sf.write(f'tts/k_{v}_{n}.wav',a,sr)
    print(v,n,round(len(a)/sr,2))
  a,sr=k.create('नमस्ते! आज हम एक नई शुरुआत करने जा रहे हैं। यह सफ़र बहुत ख़ास है, और आप भी इसका हिस्सा बन सकते हैं। चलिए, मिलकर कुछ शानदार बनाते हैं!',voice=v,speed=1.0,lang='hi');sf.write(f'tts/ref_{v}.wav',a,sr)
