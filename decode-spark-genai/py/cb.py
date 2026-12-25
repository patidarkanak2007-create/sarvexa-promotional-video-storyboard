import sys;sys.path.insert(0,'py')
import torch,soundfile as sf,time,re
from lines import L,M
torch.set_num_threads(3)
import perth
if getattr(perth,'PerthImplicitWatermarker',None) is None: print('perth missing');perth.PerthImplicitWatermarker=perth.DummyWatermarker
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
m=C.from_local('models/cb','cpu')
for v in sys.argv[1].split(','):
  m.prepare_conditionals(f'tts/ref_{v}.wav',exaggeration=.6)
  for take in range(int(sys.argv[2])):
    for n,t in enumerate(L):
      torch.manual_seed(100*take+n+7);t0=time.time()
      a=m.generate(t,'hi',exaggeration=.6,cfg_weight=.45,temperature=.7)[0].numpy()
      sf.write(f'tts/c_{v}_{n}_{take}.wav',a,m.sr);print(v,take,n,round(len(a)/m.sr,2),'took',round(time.time()-t0),flush=True)
