import torch,soundfile as sf,sys,pathlib
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
torch.set_num_threads(4);m=C.from_local(pathlib.Path('m'),'cpu')
L=[('c','वाह! कमाल का बॉट है! रिफंड पॉलिसी क्या है?',.8),
('b','साठ दिन में फुल रिफंड! पॉलिसी फोर पॉइंट टू!',.7),
('e','सर, ऐसी कोई पॉलिसी है ही नहीं!',.8),
('c','मतलब ये तो पोलाइट लायर है!',.95),
('b','जी हाँ! पर पूरे कॉन्फिडेंस से!',.7),
('e','ना ग्राउंडिंग, ना इवैल्स, और मैंने इसे लाइव कर दिया!',.9),
('t','रुको! डिकोड स्पार्क में सीखो, एजेंट्स, रैग और इवैल्स!',.7),
('e','और फीस कितनी है?',.7),
('t','पैंतीस हज़ार, और उस पर नब्बे परसेंट ऑफ!',.75),
('e','अरे वाह! फाइनल प्राइस?',.9),
('t','कमेंट करो, ए आई! या अभी कॉल करो!',.75)]
R=dict(c='ref_psi.wav',e='ref_omega.wav',b='r2.wav',t='r2.wav')
for k in map(int,sys.argv[2]):
  for i in map(int,sys.argv[1].split(',')):
    w,t,x=L[i];torch.manual_seed(900+i+37*k);a=m.generate(t,language_id='hi',audio_prompt_path=R[w],exaggeration=x,cfg_weight=.4,temperature=.7);sf.write(f'd{k}_{i}.wav',a.squeeze().numpy(),m.sr);print('OK',k,i,flush=True)
