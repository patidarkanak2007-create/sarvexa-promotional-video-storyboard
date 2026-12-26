import sys,time,torch,soundfile as sf
torch.set_num_threads(4)
torch.jit.script=lambda f=None,*a,**k:f if f else (lambda g:g)
from voxcpm import VoxCPM
m=VoxCPM.from_pretrained('openbmb/VoxCPM2',load_denoiser=False,optimize=False);sr=m.tts_model.sample_rate
W='Indian woman, native Hindi speaker, natural real human voice, '
V={1:('shocked, gasping, sudden alarm, almost shouting','अरे! ये क्या हुआ?!'),
2:('tense, breathless, fast, frightened suspense','सुबह के सवा दो बजे, रोहन का फ़ोन अचानक लाल हो गया! अनरिकग्नाइज़्ड लॉगिन! पोर्ट स्कैन डिटेक्टेड!'),
3:('worried, urgent, tense storytelling','उसने तुरंत वाई-फ़ाई बंद किया। पर एंटीवायरस, और फ्री हैकिंग ट्रिक्स, कुछ काम नहीं आया!'),
4:('panicked, scared, pleading, talking to a friend','रोहन ने सीनियर से पूछा, सिस्टम पर अटैक हुआ है! अब क्या करूँ?'),
5:('calm, serious, wise, challenging','जवाब आया। अलर्ट का वेट करोगे? या डिफेंड करना सीखोगे?'),
6:('excited, hopeful, confident','और साथ में एक रील। डिकोड स्पार्क का साइबर सिक्योरिटी बैच! सत्तर हज़ार की वैल्यू, और नाइंटी परसेंट ऑफ!'),
7:('doubtful, sceptical, conversational','रोहन ने पूछा, सिर्फ़ स्लाइड्स और सर्टिफिकेट तो नहीं?'),
8:('confident, energetic, reassuring','नहीं! असली थ्रेट हंटिंग, नेटवर्क डिफेंस, और हैंड्स-ऑन लैब्स!'),
9:('suspense turning into triumph, proud, powerful','चार हफ़्ते बाद, लाइव ड्रिल में, फिर अटैक आया। और इस बार, रोहन की टीम ने उसे सेकंड्स में ब्लॉक कर दिया!'),
10:('proud, happy, big reveal, powerful','प्रॉब्लम सॉल्व! पर सॉल्व की किसने? डिकोड स्पार्क के, साइबर सिक्योरिटी कोर्स ने!'),
11:('warm, friendly, inviting, energetic','तुम भी सीखना चाहते हो? तो कमेंट में लिखो, साइबर!')}
S=[int(x) for x in sys.argv[1].split(',')];K=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else V
for sd in S:
    for i in K:
        t=time.time();torch.manual_seed(100*sd+i);a=m.generate(text=f'({W}{V[i][0]}){V[i][1]}',reference_wav_path='vo/f/1.wav',cfg_value=2.0,inference_timesteps=10);sf.write(f'v3/vo/{i:02d}_{sd}.wav',a,sr);print('TAKE',i,sd,len(a)/sr,round(time.time()-t),flush=True)
