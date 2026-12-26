import sys,time,torch,soundfile as sf
torch.set_num_threads(4)
torch.jit.script=lambda f=None,*a,**k:f if f else (lambda g:g)
from voxcpm import VoxCPM
m=VoxCPM.from_pretrained('openbmb/VoxCPM2',load_denoiser=False,optimize=False);sr=m.tts_model.sample_rate
P="आज हमारी दुनिया Digital है, लेकिन क्या हमारा Data सुरक्षित है?"
V={1:'अरे! ये क्या हुआ?! सुबह के सवा दो बजे, रोहन का फ़ोन अचानक लाल हो गया! अनरिकग्नाइज़्ड लॉगिन! पोर्ट स्कैन डिटेक्टेड!',
2:'उसने तुरंत वाई-फ़ाई बंद किया। पर एंटीवायरस, फ्री हैकिंग ट्रिक्स, कुछ काम नहीं आया!',
3:'रोहन ने सीनियर को मैसेज किया: सिस्टम पर अटैक हुआ है! अब क्या करूँ? सीनियर का जवाब आया: अलर्ट का वेट करोगे? या डिफेंड करना सीखोगे?',
4:'साथ में एक रील थी। डिकोड स्पार्क का, साइबर सिक्योरिटी बैच! वैल्यू सत्तर हज़ार, और नाइंटी परसेंट ऑफ!',
5:'रोहन ने पूछा, सिर्फ़ स्लाइड्स और सर्टिफिकेट तो नहीं? नहीं! असली थ्रेट हंटिंग, नेटवर्क डिफेंस, और हैंड्स-ऑन लैब्स!',
6:'चार हफ़्ते बाद, लाइव ड्रिल में फिर अटैक आया। पर इस बार, रोहन की टीम ने उसे सेकंड्स में ब्लॉक कर दिया!',
7:'प्रॉब्लम सॉल्व! पर सॉल्व की किसने? डिकोड स्पार्क के, साइबर सिक्योरिटी कोर्स ने! तुम भी सीखना चाहते हो? तो कमेंट में लिखो, साइबर!'}
K=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else V
for sd in [int(x) for x in sys.argv[1].split(',')]:
    for i in K:
        t=time.time();torch.manual_seed(100*sd+i);a=m.generate(text=V[i],prompt_wav_path='vo/f/1.wav',prompt_text=P,reference_wav_path='vo/f/1.wav',cfg_value=2.0,inference_timesteps=10);sf.write(f'v4/vo/{i}_{sd}.wav',a,sr);print('TAKE',i,sd,len(a)/sr,round(time.time()-t),flush=True)
