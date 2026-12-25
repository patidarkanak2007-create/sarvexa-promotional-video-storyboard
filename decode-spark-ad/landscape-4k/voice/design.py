import sys,torch,soundfile as sf
torch.set_num_threads(4)
torch.jit.script=lambda f=None,*a,**k:f if f else (lambda g:g)
from voxcpm import VoxCPM
m=VoxCPM.from_pretrained('openbmb/VoxCPM2',load_denoiser=False,optimize=False);sr=m.tts_model.sample_rate
T="और सबसे खास बात! Decode Spark में कोर्स पूरा करने के बाद, आपको मिलता है आपका Course Completion Certificate!"
D=['(A real young Indian woman in her late twenties from Madhya Pradesh, native Hindi speaker, friendly and confident, warm energetic voice, natural conversational Hinglish, television commercial for a coaching institute)','(An Indian female voice-over artist, native Hindi, bright clear natural voice, friendly, energetic, smiling, natural pauses and breathing, advertisement)','(A professional Indian woman, thirty years old, native Hindi speaker, confident, trustworthy, warm medium-pitched voice, natural rhythm, corporate advertisement)']
for d,D_ in enumerate(D):
  for k in range(2):
    torch.manual_seed(100+d*10+k);a=m.generate(text=D_+T,cfg_value=2.0,inference_timesteps=10);sf.write(f'vf/d{d}{k}.wav',a,sr);print(d,k,len(a)/sr,flush=True)
print('DONE')
