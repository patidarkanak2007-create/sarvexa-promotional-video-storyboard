import sys;sys.path.insert(0,'py')
import torch,soundfile as sf,numpy as np
from lines2 import L
from kokoro_onnx import Kokoro
k=Kokoro('models/kokoro.onnx','models/voices.bin')
for n,t in enumerate(L):a,sr=k.create(t,voice='hf_alpha',speed=.97,lang='hi');sf.write(f'tts/fk_{n:02d}.wav',a,sr);print('k',n,round(len(a)/sr,2),flush=True)
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
torch.set_num_threads(4);m=C.from_local('models/cb','cpu');m.prepare_conditionals('tts/ref_hf_alpha.wav',exaggeration=.6)
for take in(0,1):
  for n,t in enumerate(L):
    torch.manual_seed(50*take+n+3);a=m.generate(t,'hi',exaggeration=.6,cfg_weight=.5,temperature=.65)[0].numpy();sf.write(f'tts/fc_{n:02d}_{take}.wav',a,m.sr);print('c',take,n,round(len(a)/m.sr,2),flush=True)
print('ALLDONE')
