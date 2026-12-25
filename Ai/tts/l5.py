import torch,soundfile as sf,sys,pathlib,time
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
torch.set_num_threads(4);m=C.from_local(pathlib.Path('m'),'cpu')
V=['और सबसे खास बात! Decode Spark में कोर्स पूरा करने के बाद, आपको मिलता है आपका Course Completion Certificate, जो आपके सीखे हुए Skills को दर्शाता है।','सिर्फ इतना ही नहीं! Decode Spark आपको देता है hundred percent Job Support, ताकि आप अपने Career की अगली मंज़िल तक पहुँच सकें।']
for i,t in enumerate(V):
    torch.manual_seed(400+i);w=m.generate(t,language_id='hi',audio_prompt_path='r2.wav',exaggeration=.5,cfg_weight=.5,temperature=.55);sf.write(f'n5_{i}.wav',w.squeeze().numpy(),m.sr)
