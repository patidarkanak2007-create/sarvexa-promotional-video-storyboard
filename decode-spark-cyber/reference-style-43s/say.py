import time,torch,soundfile as sf
torch.set_num_threads(4)
torch.jit.script=lambda f=None,*a,**k:f if f else (lambda g:g)
from voxcpm import VoxCPM
m=VoxCPM.from_pretrained('openbmb/VoxCPM2',load_denoiser=False,optimize=False);sr=m.tts_model.sample_rate
F=dict(prompt_wav_path='vo/f/1.wav',prompt_text="आज हमारी दुनिया Digital है, लेकिन क्या हमारा Data सुरक्षित है?",reference_wav_path='vo/f/1.wav')
R=dict(prompt_wav_path='v7/v2/base12.wav',prompt_text='मेरा नाम रोहन है। मैं एक स्टूडेंट हूँ, और मुझे कंप्यूटर पर काम करना बहुत पसंद है।',reference_wav_path='v7/v2/base12.wav')
V={1:(F,'रुको! अगर आप साइबर सिक्योरिटी सीखना चाहते हो, तो ये वीडियो स्किप मत करना!'),
2:(F,'क्योंकि डिकोड स्पार्क लेकर आया है, साइबर सिक्योरिटी कोर्स! और नया बैच ओपन हो चुका है!'),
3:(F,'इसमें आप सीखोगे एथिकल हैकिंग, नेटवर्क सिक्योरिटी, फ़ायरवॉल, और थ्रेट हंटिंग!'),
4:(F,'और सिर्फ़ थ्योरी नहीं! हैंड्स-ऑन लैब्स और लाइव प्रोजेक्ट्स पर, आप खुद काम करोगे!'),
5:(F,'कोर्स पूरा करने पर मिलेगा सर्टिफिकेट! और साथ में, हंड्रेड परसेंट जॉब सपोर्ट!'),
6:(F,'अब सुनो सबसे बड़ी बात! कोर्स की वैल्यू है सत्तर हज़ार। पर अभी मिल रहा है, नाइंटी परसेंट ऑफ!'),
7:(F,'अगर अपने करियर को थोड़ा सा टाइम नहीं दे सकते, तो ये कोर्स आपके लिए नहीं है!'),
8:(F,'पर अगर सच में सीखना है, तो अभी अप्लाई करो! कमेंट में लिखो, साइबर! या डिकोड स्पार्क डॉट इन पर जाओ!')}
for sd in (1,2):
    for n,(k,x) in V.items():
        t=time.time();torch.manual_seed(100*sd+n);a=m.generate(text=x,cfg_value=2.0,inference_timesteps=10,**k);sf.write(f'v10/vo/{n}_{sd}.wav',a,sr);print('TAKE',n,sd,round(len(a)/sr,2),round(time.time()-t),flush=True)
print('ALLDONE')
