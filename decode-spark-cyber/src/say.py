import sys,time,torch,soundfile as sf
torch.set_num_threads(4)
torch.jit.script=lambda f=None,*a,**k:f if f else (lambda g:g)
from voxcpm import VoxCPM
m=VoxCPM.from_pretrained('openbmb/VoxCPM2',load_denoiser=False,optimize=False)
sr=m.tts_model.sample_rate
D='(A confident Indian woman, professional news-style commercial narrator in her thirties, clear authoritative warm voice, fluent Hindi and Indian English, steady premium advertisement pace)'
L=["आज हमारी दुनिया Digital है, लेकिन क्या हमारा Data सुरक्षित है?","Learn Cyber Security, and Understand the World of Digital Protection.","Explore Ethical Hacking, Network Security, और Vulnerability Assessment.","Understand Phishing, Cyber Threats, और Data Protection.","Build Your Cyber Security Skills, with Decode Spark!"]
O=sys.argv[1]
def g(i,**k):
    t=time.time();a=m.generate(cfg_value=2.0,inference_timesteps=10,**k);sf.write(f'{O}/{i}.wav',a,sr);print(i,len(a)/sr,round(time.time()-t),flush=True)
torch.manual_seed(11);g(1,text=D+L[0])
for i in range(1,5):
    torch.manual_seed(20+i);g(i+1,text=L[i],prompt_wav_path=O+'/1.wav',prompt_text=L[0],reference_wav_path=O+'/1.wav')
print('DONE')
