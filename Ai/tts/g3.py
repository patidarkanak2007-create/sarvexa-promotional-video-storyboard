import torch,soundfile as sf,time,sys
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
torch.set_num_threads(4)
m=C.from_local(__import__('pathlib').Path('m'),'cpu')
V=[('Explore Machine Learning, AI Models और Intelligent Systems.','hi',.5,.5),('एक्सप्लोर कीजिए मशीन लर्निंग, ए आई मॉडल्स और इंटेलिजेंट सिस्टम्स।','hi',.5,.5),('एक्सप्लोर मशीन लर्निंग, एआई मॉडल्स और इंटेलिजेंट सिस्टम्स।','hi',.5,.5),('Explore Machine Learning, A I Models, aur Intelligent Systems.','en',.5,.3)]
for i,(t,l,e,c) in enumerate(V):
    torch.manual_seed(100+i);w=m.generate(t,language_id=l,audio_prompt_path='ref.wav',exaggeration=e,cfg_weight=c,temperature=.6);sf.write(f'l3_{i}.wav',w.squeeze().numpy(),m.sr)
