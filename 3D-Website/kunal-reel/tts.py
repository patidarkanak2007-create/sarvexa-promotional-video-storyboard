import sys;sys.path=[p for p in sys.path if 'scratchpad/k3' not in p]
import torch,soundfile as sf
torch.set_num_threads(4)
torch.jit.script=lambda f=None,*a,**k:f if f else (lambda g:g)
from voxcpm import VoxCPM
m=VoxCPM.from_pretrained('openbmb/VoxCPM2',load_denoiser=False,optimize=False);sr=m.tts_model.sample_rate
R="और सबसे खास बात! Decode Spark में कोर्स पूरा करने के बाद, आपको मिलता है आपका Course Completion Certificate!"
T="कुणाल ने coaching ढूँढने के लिए एक website खोली, और वही पुराना शोर! भारी banners, धुंधले वादे, लंबे PDF syllabus. दो मिनट में मन ऊब गया। तभी दिखी, Decode Spark dot in! घूमती हुई 3D shield, चालीस हज़ार कटा हुआ, नब्बे परसेंट off, और final price? Locked! सामने दो रास्ते। Gen AI: Agents, RAG pipelines, Evals. Cyber Security: Threat Hunting, Network Defense, Hands-on Labs. Copy-paste नहीं, असली काम! अपना track चुनो, comment में लिखो DECODE, और gate unlock करो। क्योंकि ये सब शुरू हुआ, जब"
for i in range(4):
    torch.manual_seed(40+i);a=m.generate(text=T,prompt_wav_path='vf/d20.wav',prompt_text=R,reference_wav_path='vf/d20.wav',cfg_value=2.0,inference_timesteps=10);sf.write(f'k3/vo/t{i}.wav',a,sr);print('OK',i,round(len(a)/sr,2),flush=True)
print('DONE')
