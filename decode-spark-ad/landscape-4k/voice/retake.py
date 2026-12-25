import torch,soundfile as sf
torch.set_num_threads(4)
torch.jit.script=lambda f=None,*a,**k:f if f else (lambda g:g)
from voxcpm import VoxCPM
m=VoxCPM.from_pretrained('openbmb/VoxCPM2',load_denoiser=False,optimize=False);sr=m.tts_model.sample_rate
R="और सबसे खास बात! Decode Spark में कोर्स पूरा करने के बाद, आपको मिलता है आपका Course Completion Certificate!"
L=["सीखिए, Modern 3D Website Design, और Interactive Web Development.","अब सीखिए Modern 3D Website Design, और Interactive Web Development.","सीखिये... Modern 3D Website Design और Interactive Web Development!"]
for i,t in enumerate(L):
    torch.manual_seed(900+i);a=m.generate(text=t,prompt_wav_path='vf/d20.wav',prompt_text=R,reference_wav_path='vf/d20.wav',cfg_value=2.0,inference_timesteps=10);sf.write(f'vf/v2{"cde"[i]}.wav',a,sr)
print('DONE')
