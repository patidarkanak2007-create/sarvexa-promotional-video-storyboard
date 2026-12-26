import torch,soundfile as sf,sys,pathlib
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
torch.set_num_threads(2);m=C.from_local(pathlib.Path('m'),'cpu')
L=['रुको! अगर आप ए आई सीखना चाहते हो, तो ये वीडियो आखिर तक देखना।','डीकोड स्पार्क के ए आई कोर्स में, एडमिशन चालू हैं।','यहाँ आप सीखोगे, ए आई एजेंट्स, रैग, और इवैल्स।','और सिर्फ थ्योरी नहीं, आप खुद प्रैक्टिकल प्रोजेक्ट्स बनाओगे।','क्लासरूम में आओ, या घर बैठे, लाइव ऑनलाइन सीखो।','साथ में मिलेगा सर्टिफिकेट, और हंड्रेड परसेंट जॉब सपोर्ट।','कोर्स की फीस है पैंतीस हज़ार, लेकिन अभी चल रहा है, नब्बे परसेंट ऑफ!','फाइनल प्राइस जानना है? तो कमेंट में लिखो, ए आई।','या फिर, सीधा कॉल करो। डीकोड स्पार्क! ए आई सीखो, आगे बढ़ो!']
for a in sys.argv[1:]:
  i,k=map(int,a.split('.'));torch.manual_seed(4100+i+37*k);w=m.generate(L[i],language_id='hi',audio_prompt_path='r2.wav',exaggeration=.6,cfg_weight=.45,temperature=.6);sf.write(f'v{k}_{i}.wav',w.squeeze().numpy(),m.sr);print('OK',a,w.shape[-1]/m.sr,flush=True)
