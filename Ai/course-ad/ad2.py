import torch,soundfile as sf,sys,pathlib
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
torch.set_num_threads(2);m=C.from_local(pathlib.Path('m'),'cpu')
L={0:'ए आई सीखना है? तो डीकोड स्पार्क आओ!',1:'सीखो ए आई एजेंट्स, रैग, और इवैल्स!',7:'या अभी कॉल करो! डीकोड स्पार्क! ए आई सीखो, आगे बढ़ो!'}
for a in sys.argv[1:]:
  i,k=map(int,a.split('.'));torch.manual_seed(2600+i+37*k);w=m.generate(L[i],language_id='hi',audio_prompt_path='r2.wav',exaggeration=.7,cfg_weight=.45,temperature=.6);sf.write(f'b{k}_{i}.wav',w.squeeze().numpy(),m.sr);print('OK',a,flush=True)
