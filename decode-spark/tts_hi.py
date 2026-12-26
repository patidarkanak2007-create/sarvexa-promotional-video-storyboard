# Hinglish voiceover, one emotion setting per line. tts_hi.py seed ref.wav lines(comma)
import sys,os,torch,torchaudio as ta
torch.set_num_threads(2)
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as M
seed=int(sys.argv[1]);only=sys.argv[3].split(',');o=f'voh/{seed}';os.makedirs(o,exist_ok=True)
L={'01':('रुकिए! एआई, इंजीनियरिंग का फ्यूचर बदल रहा है!',.85,.4),
'02':('और एक रोल है, जिसका नाम शायद आपने सुना भी नहीं होगा।',.55,.45),
'03':('फॉरवर्ड डिप्लॉयड इंजीनियर!',.9,.3),
'04':('ये इंजीनियर सिर्फ कोड नहीं लिखते, कस्टमर के साथ बैठकर, एआई से उनकी रियल प्रॉब्लम सॉल्व करते हैं।',.6,.5),
'05':('और ये स्किल्स आप सीख सकते हैं, डिकोड स्पार्क कोचिंग के साथ!',.75,.45),
'06':('पाइथन! एआई एजेंट्स! एपीआई! ऑटोमेशन! क्लाउड डिप्लॉयमेंट! और रियल वर्ल्ड प्रोजेक्ट्स!',.85,.4),
'07':('सिर्फ टेक्नोलॉजी मत सीखिए, सॉल्यूशन बनाना सीखिए!',.8,.4),
'08':('तो, क्या आप तैयार हैं?',.7,.35),
'09':('अभी एन्क्वायर कीजिए! और अपनी एफ डी ई जर्नी, आज ही शुरू कीजिए!',.9,.4)}
m=M.from_pretrained('cpu')
for k in only:
    t,e,c=L[k];torch.manual_seed(seed*100+int(k));w=m.generate(t,language_id='hi',audio_prompt_path=sys.argv[2],exaggeration=e,cfg_weight=c)
    ta.save(f'{o}/{k}.wav',w,m.sr);print(k,round(w.shape[1]/m.sr,2),flush=True)
