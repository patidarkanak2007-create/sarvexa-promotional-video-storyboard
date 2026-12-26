# Deep male voice: several takes per line, picked later by the phoneme check. retake.py part(0/1) seeds
import sys,os,torch,torchaudio as ta
torch.set_num_threads(2)
from chatterbox.tts import ChatterboxTTS
m=ChatterboxTTS.from_pretrained('cpu');os.makedirs('dv',exist_ok=True)
J=[('05a',"Forward, Deployed, Engineer!",.75,.45),('07a',"Pie-thon! A.I. agents! A.P.I.s! Automation! Cloud deployment! And real-world project skills!",.75,.45),
('05b',"Forward Dee-ployed Engineer!",.8,.45),('07b',"Python! And A.I. agents!",.75,.45),
('06a',"Learn it, with Decode Spark Coaching!",.6,.5),('01a',"A.I. is changing the future of engineering!",.7,.45),
('11a',"Enquire now! And start your F.D.E. journey, today!",.85,.45),('02a',"But one role sits right where A.I. meets the real world.",.5,.5),
('04a',"These engineers work side by side with customers, and turn A.I. into working solutions.",.55,.5),('03a',"Do you know its name?",.6,.45),
('09a',"Learn to build solutions!",.8,.45),('08a',"Don't just learn technology.",.6,.45),('10a',"So... are you ready to be part of it?",.65,.45)]
p,a,b=map(int,sys.argv[1:4])
for s in range(a,b+1):
    for i,(n,t,e,c) in enumerate(J):
        f=f'dv/{n}_{s}.wav'
        if i%2!=p or os.path.exists(f):continue
        torch.manual_seed(1000*s+7);w=m.generate(t,audio_prompt_path='r_am_onyx.wav',exaggeration=e,cfg_weight=c);ta.save(f,w,m.sr);print(n,s,round(w.shape[1]/m.sr,2),flush=True)
