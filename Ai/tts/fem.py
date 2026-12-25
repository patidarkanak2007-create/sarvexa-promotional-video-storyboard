import torch,soundfile as sf,sys,pathlib,time
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
torch.set_num_threads(2);m=C.from_local(pathlib.Path('m'),'cpu')
L=['दुनिया बदल रही है, और इस बदलाव के केंद्र में है, आर्टिफिशियल इंटेलिजेंस!','समझिए ए आई कैसे काम करता है, और कैसे बदल रहा है हमारी दुनिया।','एक्सप्लोर मशीन लर्निंग, एआई मॉडल्स और इंटेलिजेंट सिस्टम्स।','लर्न टू यूज़ ए आई टूल्स, और अपनी प्रोडक्टिविटी को नेक्स्ट लेवल पर ले जाइए।','फ्यूचर रेडी बनिए, डिकोड स्पार्क के साथ!','और सबसे खास बात! डिकोड स्पार्क में कोर्स पूरा करने के बाद, आपको मिलता है आपका कोर्स कम्प्लीशन सर्टिफिकेट, जो आपके सीखे हुए स्किल्स को दर्शाता है।','सिर्फ इतना ही नहीं! डिकोड स्पार्क आपको देता है हंड्रेड परसेंट जॉब सपोर्ट, ताकि आप अपने करियर की अगली मंज़िल तक पहुँच सकें।','क्योंकि हमारा उद्देश्य सिर्फ आपको कोर्स सिखाना नहीं, बल्कि आपके बेहतर भविष्य की दिशा में, आपका साथ देना है!']
for k in range(2):
  for i in map(int,sys.argv[1]):
    torch.manual_seed(50*k+i);s=time.time();w=m.generate(L[i],language_id='hi',audio_prompt_path='r2.wav',exaggeration=.55,cfg_weight=.45,temperature=.65);sf.write(f'f{k}_{i}.wav',w.squeeze().numpy(),m.sr);print(k,i,round(w.shape[-1]/m.sr,2),round(time.time()-s),flush=True)
