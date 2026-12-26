import torch,soundfile as sf,sys,pathlib,time
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
torch.set_num_threads(2);m=C.from_local(pathlib.Path('m'),'cpu')
import sys
V=['क्लाइंट डेमो में सब ताली मार रहे थे, और इंजीनियर की साँस अटक गई।','AI ने एक पॉलिसी कोट की। क्लीन साइटेशन, फुल कॉन्फिडेंस।','बस, वो पॉलिसी एग्ज़िस्ट ही नहीं करती!','खतरा स्लो बॉट नहीं था। खतरा था ये पोलाइट लायर।','ना ग्राउंडिंग, ना इवैल्स। फिर भी लाइव!','उसने डिकोड स्पार्क डॉट इन खोला। गेट लॉक्ड।','अंदर एजेंट्स, रैग, इवैल्स।','पैंतीस हज़ार पर नब्बे परसेंट ऑफ!','फाइनल नंबर? कमेंट करो, ए आई!','क्योंकि उस दिन भी,']
X=[.6,.45,.7,.55,.6,.5,.6,.65,.65,.45]
for k in (0,1):
  for i in map(int,sys.argv[1]):
    torch.manual_seed(700+i+50*k);w=m.generate(V[i],language_id='hi',audio_prompt_path='r2.wav',exaggeration=X[i],cfg_weight=.45,temperature=.6);sf.write(f'p{k}_{i}.wav',w.squeeze().numpy(),m.sr);print('OK',k,i,flush=True)
