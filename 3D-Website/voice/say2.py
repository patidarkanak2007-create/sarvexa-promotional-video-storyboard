import sys,time,torch,soundfile as sf,numpy as np
torch.set_num_threads(4)
torch.jit.script=lambda f=None,*a,**k:f if f else (lambda g:g)
from voxcpm import VoxCPM
m=VoxCPM.from_pretrained('openbmb/VoxCPM2',load_denoiser=False,optimize=False)
sr=m.tts_model.sample_rate
D='(A confident Indian male commercial narrator in his thirties, deep warm voice, clear Hindi, premium cinematic technology commercial, slow deliberate pace, unhurried, clear pauses between phrases)'
L=["क्या आप ऐसी वेबसाइट्स बनाना चाहते हैं, जो देखने में बिल्कुल Next Level हों?","सीखिए Modern 3D Website Design, और Interactive Web Development.","Create stunning 3D animations, responsive layouts, और immersive user experiences.","Build Professional Websites, E-Commerce Platforms, और Live Projects.","अपनी Creativity को Digital Skills में बदलिए, Decode Spark के साथ!"]
O='/tmp/claude-0/s/524887824351/scratchpad/vo/'

for i in range(1,5):
  for k in range(2):
    torch.manual_seed(40+k*10+i);a=m.generate(text=L[i],prompt_wav_path=O+'s1.wav',prompt_text=L[0],reference_wav_path=O+'s1.wav',cfg_value=2.0,inference_timesteps=10);sf.write(O+f'L{i+1}{"ab"[k]}.wav',a,sr);print(i+1,k,len(a)/sr,flush=True)
print('DONE')
