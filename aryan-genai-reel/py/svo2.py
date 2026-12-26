import torch,soundfile as sf,sys,numpy as np,librosa,os,subprocess;sys.path.insert(0,'py');from emo import EM
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
torch.set_num_threads(4);m=C.from_local('models/cb','cpu');m.prepare_conditionals('tts/ref_hf_alpha.wav',exaggeration=.6)
for k in (0,1,2):
  for n in EM:
    if os.path.exists(f'tts/e_{n:02d}_{k}.wav'):continue
    out=[]
    for j,(x,ex,cw,tp,sp,gap) in enumerate(EM[n]):
        torch.manual_seed(9000+100*k+10*n+j);a=m.generate(x,'hi',exaggeration=ex,cfg_weight=cw,temperature=tp)[0].numpy();a=librosa.effects.trim(a,top_db=38,frame_length=1024,hop_length=256)[0]
        sf.write('tts/_p.wav',a,m.sr);subprocess.run(f'ffmpeg -v error -y -i tts/_p.wav -af atempo={sp} tts/_q.wav',shell=True);b=sf.read('tts/_q.wav')[0];out+=[b,np.zeros(int(gap*m.sr))]
    a=np.concatenate(out);sf.write(f'tts/e_{n:02d}_{k}.wav',a,m.sr);print(n,k,round(len(a)/m.sr,2),flush=True)
