import torch,soundfile as sf,sys,pathlib,time
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
torch.set_num_threads(4);m=C.from_local(pathlib.Path('m'),'cpu')
V=['फ्यूचर रेडी बनिए, डिकोड स्पार्क के साथ!','फ्यूचर रेडी बनिए, डीकोड स्पार्क के साथ!','Future-Ready बनिए, Decode Spark के साथ!','फ्यूचर रेडी बनिए डीकोड स्पार्क के साथ।']
for i,t in enumerate(V):
    torch.manual_seed(300+i);w=m.generate(t,language_id='hi',audio_prompt_path='r2.wav',exaggeration=.5,cfg_weight=.5,temperature=.55);sf.write(f'n4_{i}.wav',w.squeeze().numpy(),m.sr)
