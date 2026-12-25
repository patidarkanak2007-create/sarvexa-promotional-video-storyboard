import torch,soundfile as sf
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
m=C.from_local('models/cb','cpu');m.prepare_conditionals('tts/ref_hm_omega.wav',exaggeration=.6)
for k,t in enumerate(['सोचिए, आपकी एक छोटी सी आइडिया से, एक पूरी नयी दुनिया बन सकती है!','सोचिए! आपकी एक छोटी सी आइडिया से, एक पूरी, नई, दुनिया बन सकती है!','सोचिए, आपकी एक छोटी सी आइडिया से, एक पूरी नयी दुनिया बन सकती है!']):
    torch.manual_seed(900+k);a=m.generate(t,'hi',exaggeration=.55,cfg_weight=.5,temperature=.6)[0].numpy();sf.write(f'tts/d_{k}.wav',a,m.sr)
