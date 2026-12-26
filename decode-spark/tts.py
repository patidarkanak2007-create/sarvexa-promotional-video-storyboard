# Expressive voiceover: one emotion setting per scene. usage: tts.py <take-seed> 
import sys,os,torch,torchaudio as ta
torch.set_num_threads(2)
from chatterbox.tts import ChatterboxTTS
seed=int(sys.argv[1]);os.makedirs(f'vo/{seed}',exist_ok=True)
m=ChatterboxTTS.from_pretrained('cpu')
# id: text, exaggeration (emotion), cfg (pace: lower is slower)
L={'01':("AI is changing the future of engineering!",.75,.4),            # urgent
'02':("But one role sits right where AI meets the real world.",.5,.5),    # intriguing
'03':("Do you know its name?",.65,.35),                                  # curious
'04':("These engineers work side by side with customers, and turn AI into working solutions.",.6,.5), # building
'05':("Forward Deployed Engineer!",.95,.3),                              # triumphant
'06':("Learn it, with Decode Spark Coaching.",.65,.45),                   # warm, proud
'07':("Python! A.I. agents! A.P.I.s! Automation! Cloud deployment! And real-world project skills!",.85,.4), # punchy
'08':("Don't just learn technology.",.6,.4),                             # serious
'09':("Learn to build solutions!",.9,.35),                               # inspiring
'10':("So... are you ready to be part of it?",.7,.35),                     # inviting
'11':("Enquire now! And start your F.D.E. journey, today!",.9,.4)}           # urgent CTA
ref=sys.argv[2] if len(sys.argv)>2 else None
for k,(t,e,c) in L.items():
    torch.manual_seed(seed*100+int(k));w=m.generate(t,exaggeration=e,cfg_weight=c,**({'audio_prompt_path':ref} if ref else {}))
    ta.save(f'vo/{seed}/{k}.wav',w,m.sr);print(k,round(w.shape[1]/m.sr,2),flush=True)
