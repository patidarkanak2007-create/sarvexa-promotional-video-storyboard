import torch,soundfile as sf,sys,pathlib
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
torch.set_num_threads(2);m=C.from_local(pathlib.Path('m'),'cpu')
L=['AI सीखना है? तो डिकोड स्पार्क आओ!','सीखो AI एजेंट्स, रैग, और इवैल्स!','सिर्फ थ्योरी नहीं, प्रैक्टिकल प्रोजेक्ट्स बनाओ!','क्लासरूम में सीखो, या लाइव ऑनलाइन!','साथ में सर्टिफिकेट, और हंड्रेड परसेंट जॉब सपोर्ट!','फीस पैंतीस हज़ार, और उस पर नब्बे परसेंट ऑफ!','फाइनल प्राइस जानना है? कमेंट करो, ए आई!','या अभी कॉल करो! डिकोड स्पार्क, AI सीखो, आगे बढ़ो!']
for k in map(int,sys.argv[2]):
  for i in map(int,sys.argv[1]):
    torch.manual_seed(1500+i+41*k);a=m.generate(L[i],language_id='hi',audio_prompt_path='r2.wav',exaggeration=.75,cfg_weight=.4,temperature=.65);sf.write(f'a{k}_{i}.wav',a.squeeze().numpy(),m.sr);print('OK',k,i,flush=True)
