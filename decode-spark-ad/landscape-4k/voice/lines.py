import torch,soundfile as sf
torch.set_num_threads(4)
torch.jit.script=lambda f=None,*a,**k:f if f else (lambda g:g)
from voxcpm import VoxCPM
m=VoxCPM.from_pretrained('openbmb/VoxCPM2',load_denoiser=False,optimize=False);sr=m.tts_model.sample_rate
R="और सबसे खास बात! Decode Spark में कोर्स पूरा करने के बाद, आपको मिलता है आपका Course Completion Certificate!"
L={'v1':"क्या आप ऐसी Websites बनाना चाहते हैं, जो देखने में बिल्कुल Next Level हों?",
'v2':"सीखिए Modern 3D Website Design, और Interactive Web Development.",
'v3':"Create stunning 3D animations, responsive layouts, और immersive user experiences.",
'v4':"Build Professional Websites, E-Commerce Platforms, और Live Projects.",
'c1':"और सबसे खास बात! Decode Spark में कोर्स पूरा करने के बाद आपको मिलता है आपका Course Completion Certificate, जो आपके सीखे हुए Skills को दर्शाता है।",
'j1':"सिर्फ इतना ही नहीं, Decode Spark आपको देता है हंड्रेड परसेंट Job Support, ताकि आप अपने Career की अगली मंजिल तक पहुँच सकें।",
'j2':"क्योंकि हमारा उद्देश्य सिर्फ आपको कोर्स सिखाना नहीं, बल्कि आपके बेहतर भविष्य की दिशा में आपका साथ देना है!",
'v5':"अपनी Creativity को Digital Skills में बदलिए, Decode Spark के साथ!"}
for k in range(2):
  for i,(n,t) in enumerate(L.items()):
    torch.manual_seed(300+k*50+i);a=m.generate(text=t,prompt_wav_path='vf/d20.wav',prompt_text=R,reference_wav_path='vf/d20.wav',cfg_value=2.0,inference_timesteps=10);sf.write(f'vf/{n}{"ab"[k]}.wav',a,sr);print('OK',n,k,round(len(a)/sr,2),flush=True)
print('DONE')
