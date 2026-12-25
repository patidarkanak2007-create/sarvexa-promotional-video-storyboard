import torch,soundfile as sf,time,sys
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
torch.set_num_threads(4)
m=C.from_local(__import__('pathlib').Path('m'),'cpu')
L=['दुनिया बदल रही है, और इस बदलाव के केंद्र में है, आर्टिफिशियल इंटेलिजेंस!','समझिए ए आई कैसे काम करता है, और कैसे बदल रहा है हमारी दुनिया।','एक्सप्लोर मशीन लर्निंग, ए आई मॉडल्स, और इंटेलिजेंट सिस्टम्स।','लर्न टू यूज़ ए आई टूल्स, और अपनी प्रोडक्टिविटी को नेक्स्ट लेवल पर ले जाइए।','फ्यूचर रेडी बनिए, डिकोड स्पार्क के साथ!']
print('loaded',flush=True)
for take in range(3):
  for i,t in enumerate(L):
    torch.manual_seed(10*take+i);s=time.time()
    w=m.generate(t,language_id='hi',audio_prompt_path='ref.wav',exaggeration=.6,cfg_weight=.4,temperature=.7)
    sf.write(f'cb{take}_{i}.wav',w.squeeze().numpy(),m.sr);print(take,i,round(w.shape[-1]/m.sr,2),round(time.time()-s),flush=True)
