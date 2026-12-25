import sys;sys.path.insert(0,'py')
import torch,soundfile as sf
L=['ए आई आपकी जॉब लेगा?','या आपको, जॉब के लिए तैयार करेगा?','फ़र्क सिर्फ़ एक चीज़ का है। आपको ए आई चलाना आता है, या नहीं!','ये देखिए! बस एक लाइन लिखिए, और इमेज तैयार।','उसी इमेज से वीडियो। और फिर, पूरा पोस्टर।','डीकोड स्पार्क के जेनरेटिव ए आई कोर्स में, आप यही सब सीखते हैं, असली प्रोजेक्ट्स के साथ।','छह महीने का कोर्स। क्लासरूम भी, और लाइव ऑनलाइन भी।','कोर्स पूरा करने पर सर्टिफ़िकेट, और साथ में, हंड्रेड परसेंट जॉब सपोर्ट।','तो इंतज़ार किस बात का? अभी कॉल कीजिए!']
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
torch.set_num_threads(4);m=C.from_local('models/cb','cpu');m.prepare_conditionals('tts/ref_hf_alpha.wav',exaggeration=.65)
for k in(0,1):
  for n,t in enumerate(L):
    torch.manual_seed(1000+100*k+n);a=m.generate(t,'hi',exaggeration=.65,cfg_weight=.5,temperature=.65)[0].numpy();sf.write(f'tts/r_{n}_{k}.wav',a,m.sr);print(k,n,round(len(a)/m.sr,2),flush=True)
