import json,re,soundfile as sf,os,glob
S=[('रात के ग्यारह बजे|आर्यन की स्क्रीन पर|एक ही एरर|ब्लिंक कर रहा था|ए पी आई टाइमआउट|प्रॉम्प्ट फ़ेल्ड','Raat ke 11 baje|Aryan ki screen par|ek hi error|blink kar raha tha|API timeout.|Prompt failed.'),
('दो महीने से|वो सिर्फ़ ए आई प्रॉम्प्ट्स|कॉपी पेस्ट कर रहा था|कभी टेम्पलेट्स|कभी चीटशीट्स','Do mahine se|woh sirf AI prompts|copy-paste kar raha tha|Kabhi templates|kabhi cheatsheets'),
('पर जब रियल सिस्टम|बनाना आया|तो सब रुक गया','Par jab real system|banana aaya|toh sab ruk gaya'),
('अगले दिन|उसके दोस्त ने|एक लिंक भेजा|डीकोड स्पार्क का|जेन ए आई बैच','Agle din|uske dost ne|ek link bheja|Decode Spark ka|Gen AI batch'),
('स्क्रीन पर|बोल्ड टेक्स्ट चमका|थर्टी फ़ाइव के|उसके साथ|नाइंटी परसेंट ऑफ़ का स्टैम्प|और आगे|एक मास्क्ड बॉक्स','Screen par|bold text chamka|35K|Uske saath|90% OFF ka stamp|Aur aage|ek masked box'),
('कोई फ़ाइनल नंबर नहीं|सिर्फ़ एक सवाल|क्या तुम सिर्फ़ चलाओगे|या बनाना सीखोगे','Koi final number nahi|Sirf ek sawaal|Kya tum sirf chalaoge|ya banana seekhoge?'),
('आर्यन ने पहले सोचा|ये भी कोई और|हाइप होगा|लेकिन जब वो अंदर गया|तो शोर नहीं|सिस्टम मिला','Aryan ne pehle socha|yeh bhi koi aur|hype hoga|Lekin jab woh andar gaya|toh shor nahi|system mila'),
('एजेंट्स|जो खुद टास्क|रूट करें','AGENTS|jo khud task|route karein'),
('रैग पाइपलाइन्स|जो डॉक्स से|सच निकालें','RAG pipelines|jo docs se|sach nikaalein'),
('और इवैल्स|जो बताएँ मॉडल|कहाँ झूठ बोल रहा है','Aur EVALS|jo batayein model|kahan jhooth bol raha hai'),
('हर वीक|एक नया फ़ेलियर मोड|एक नया फ़िक्स','Har week|ek naya failure mode|ek naya fix'),
('तीन हफ़्ते बाद|जब उसका पहला|वर्कफ़्लो लाइव हुआ|तो वही दोस्त|पूछने लगा|भाई ये कैसे किया','Teen hafte baad|jab uska pehla|workflow LIVE hua|toh wahi dost|puchhne laga|“Bhai, yeh kaise kiya?”'),
('आर्यन ने बस|मुस्कुरा कर कहा|थर्टी फ़ाइव के की वैल्यू थी|नाइंटी परसेंट ऑफ़|का विंडो था','Aryan ne bas|muskura kar kaha|35K ki value thi|90% off|ka window tha'),
('पर असली कीमत वो थी|जो उसने|डीबग करके कमाई','par asli keemat woh thi|jo usne|debug karke kamayi'),
('अगर तुम भी|कॉपी पेस्ट से|आगे निकलना चाहते हो|तो कमेंट में|जेन ए आई लिखो','Agar tum bhi|copy-paste se|aage nikalna chahte ho|toh comment mein|GENAI likho'),
('डीकोड स्पार्क डॉट इन देखो|या सात चार एक पाँच पाँच दो पाँच पाँच छह सात|पर कॉल करो','decodespark.in dekho|ya 7415525567|par call karo')]
PICK=json.load(open('pick7.json')) if os.path.exists('pick7.json') else {}
A=json.load(open('asr_f.json'));SP=1.0
wt=lambda s:sum(5 if c.isdigit() else 8 if c=='%' else 0 if c in ' .,?।!-' else 1 for c in s)
t=.12;V=[];P=[];cap=[]
import librosa,numpy as np
for n,(d,r) in enumerate(S):
    f=f'tts/e_{n:02d}_{PICK.get(str(n),0)}.wav';x,sr=sf.read(f);tr=librosa.effects.trim(x,top_db=38,frame_length=1024,hop_length=256)[1];a,b=max(0,tr[0]/sr-.03),min(len(x)/sr,tr[1]/sr+.06,A[f][-1][2]+.1)
    o=f'voc/sv{n:02d}.wav';os.system(f'ffmpeg -v error -y -ss {a:.3f} -t {b-a:.3f} -i {f} -af "atempo={SP},afade=t=in:d=0.015,areverse,afade=t=in:d=0.03,areverse" -ar 48000 {o}');L=sf.info(o).duration
    W=A[f];cw=np.cumsum([0]+[wt(w[0]) for w in W])/max(1,sum(wt(w[0]) for w in W));dd=d.split('|');rr=r.split('|');assert len(dd)==len(rr),n
    cd=np.cumsum([0]+[wt(z) for z in dd])/sum(wt(z) for z in dd);ph=[]
    for c in cd[:-1]:
        k=int(np.argmin(abs(cw[:-1]-c)));z=max(0,(W[k][1]-a)/SP)
        # fall back to pure interpolation when the snapped word is far away or would repeat
        i=float(np.interp(c,cw,[w[1] for w in W]+[W[-1][2]]));i=max(0,(i-a)/SP)
        if abs(z-i)>.45 or (ph and z<=ph[-1]+.12):z=max(i,(ph[-1]+.2) if ph else 0)
        ph.append(z)
    ph[0]=0;P.append([round(t+z,3) for z in ph]);e=P[-1][1:]+[t+L+.1]
    for z,k,tx in zip(P[-1],e,rr):cap.append([z,round(k,3),tx])
    V.append(dict(f=o,s=round(t,3),d=round(L,3)));t+=L+(.3 if n in(2,5,9,10,13) else .17)
end=round((t+1.9)*30)/30
for i in range(len(cap)-1):cap[i][1]=min(cap[i+1][0],cap[i][1]+.25)
json.dump(dict(P=P,cap=cap,end=end),open('w7/data.json','w'),ensure_ascii=False);json.dump(V,open('vo7.json','w'))
print('end',end);[print(n,v['s'],v['d'],p) for n,(v,p) in enumerate(zip(V,P))]
