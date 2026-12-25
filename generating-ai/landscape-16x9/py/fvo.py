import torch,soundfile as sf
L=['बस एक लाइन लिखिए, और ए आई से अपनी मनचाही इमेज तैयार कीजिए।','सिर्फ़ सीखना नहीं, असली प्रोजेक्ट्स के साथ प्रैक्टिकल अनुभव भी।','कोर्स पूरा करने पर मिलेगा, कम्प्लीशन सर्टिफ़िकेट।','और साथ में, हंड्रेड परसेंट जॉब सपोर्ट!']
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
torch.set_num_threads(4);m=C.from_local('models/cb','cpu');m.prepare_conditionals('tts/ref_hf_alpha.wav',exaggeration=.6)
for k in(0,1):
  for n,t in enumerate(L):
    torch.manual_seed(3000+100*k+n);a=m.generate(t,'hi',exaggeration=.6,cfg_weight=.5,temperature=.6)[0].numpy();sf.write(f'tts/f_{n}_{k}.wav',a,m.sr);print(k,n,round(len(a)/m.sr,2),flush=True)
