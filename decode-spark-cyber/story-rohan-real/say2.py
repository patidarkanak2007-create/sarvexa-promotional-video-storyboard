import time,torch,soundfile as sf,librosa,numpy as np
torch.set_num_threads(4)
torch.jit.script=lambda f=None,*a,**k:f if f else (lambda g:g)
from voxcpm import VoxCPM
m=VoxCPM.from_pretrained('openbmb/VoxCPM2',load_denoiser=False,optimize=False);sr=m.tts_model.sample_rate
def go(n,seed,text,**k):
    t=time.time();torch.manual_seed(seed);a=np.asarray(m.generate(text=text,cfg_value=2.0,inference_timesteps=10,**k)).squeeze();sf.write(f'v7/v2/{n}.wav',a,sr)
    p,v,_=librosa.pyin(librosa.resample(a.astype('f4'),orig_sr=sr,target_sr=16000),fmin=65,fmax=600,sr=16000,hop_length=512);q=p[v];h=float(np.median(q)) if len(q) else 999
    print('TAKE',n,round(len(a)/sr,2),'Hz',round(h),round(time.time()-t),flush=True);return h
B='मेरा नाम रोहन है। मैं एक स्टूडेंट हूँ, और मुझे कंप्यूटर पर काम करना बहुत पसंद है।'
W='(A young adult Indian man, clear low-pitched male voice, native Hindi speaker, natural and calm)'
h={i:go(f'base{i}',i,W+B) for i in (11,12,13)}
ok=[i for i in h if h[i]<185];print('MALE',ok,flush=True)
b=min(ok or h,key=lambda i:abs(h[i]-135));print('USE',b,flush=True)
k=dict(prompt_wav_path=f'v7/v2/base{b}.wav',prompt_text=B,reference_wav_path=f'v7/v2/base{b}.wav')
for sd in (1,2,3):
    go(f'A{sd}',sd,'अरे! ये क्या हुआ?! सिस्टम पर अटैक हुआ है! अब क्या करूँ?',**k)
    go(f'B{sd}',sd+50,'पर ये सिर्फ़ स्लाइड्स और सर्टिफिकेट तो नहीं? अटैक ब्लॉक्ड! प्रॉब्लम सॉल्व! पर सॉल्व की किसने?',**k)
