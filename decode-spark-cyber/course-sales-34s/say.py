import time,torch,soundfile as sf
torch.set_num_threads(4)
torch.jit.script=lambda f=None,*a,**k:f if f else (lambda g:g)
from voxcpm import VoxCPM
m=VoxCPM.from_pretrained('openbmb/VoxCPM2',load_denoiser=False,optimize=False);sr=m.tts_model.sample_rate
F=dict(prompt_wav_path='vo/f/1.wav',prompt_text="आज हमारी दुनिया Digital है, लेकिन क्या हमारा Data सुरक्षित है?",reference_wav_path='vo/f/1.wav')
R=dict(prompt_wav_path='v7/v2/base12.wav',prompt_text='मेरा नाम रोहन है। मैं एक स्टूडेंट हूँ, और मुझे कंप्यूटर पर काम करना बहुत पसंद है।',reference_wav_path='v7/v2/base12.wav')
V={'a':(F,'अटैक कभी भी आ सकता है! रोकना सीखोगे? डिकोड स्पार्क लाया है, साइबर सिक्योरिटी कोर्स!'),
'b':(F,'इस कोर्स में मिलेगा: एथिकल हैकिंग! नेटवर्क सिक्योरिटी! थ्रेट हंटिंग! हैंड्स-ऑन लैब्स! लाइव प्रोजेक्ट्स! और हंड्रेड परसेंट जॉब सपोर्ट!'),
'c':(F,'कोर्स की वैल्यू है सत्तर हज़ार। पर अभी, नाइंटी परसेंट ऑफ! नया बैच ओपन है, और ऑफर लिमिटेड टाइम के लिए है!'),
'd':(F,'अभी जॉइन करो! कमेंट में लिखो, साइबर! या कॉल करो: सात चार एक पाँच, पाँच दो पाँच, पाँच छह सात!'),
'm':(R,'मुझे भी साइबर सिक्योरिटी सीखनी है! मैं जॉइन कर रहा हूँ!')}
for sd in (1,2,3):
    for n,(k,x) in V.items():
        t=time.time();torch.manual_seed(100*sd+ord(n));a=m.generate(text=x,cfg_value=2.0,inference_timesteps=10,**k);sf.write(f'v9/vo/{n}_{sd}.wav',a,sr);print('TAKE',n,sd,round(len(a)/sr,2),round(time.time()-t),flush=True)
print('ALLDONE')
