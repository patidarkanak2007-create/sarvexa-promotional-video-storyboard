import json,os,soundfile as sf,librosa,numpy as np
PK=json.load(open('pick12.json')) if os.path.exists('pick11.json') else {}
A={**json.load(open('asr_f.json'))};SP=1.08
TX=[('यहाँ आप रैग एप्लिकेशन्स बनाओगे|मॉडल्स को फ़ाइन ट्यून करोगे|और अपना पोर्टफ़ोलियो प्रोजेक्ट|तैयार करोगे','RAG Apps *बनाओगे*|Models *Fine-Tune* करोगे|अपना *Portfolio Project*|तैयार करोगे'),
('शुरुआत पाइथन से|फिर एल एल एम|लैंगचेन|एजेंट्स|और रैग सिस्टम्स','PYTHON|LLMs|LANGCHAIN|AGENTS|RAG SYSTEMS'),
('और हाँ|महू और|इंदौर में|क्लासरूम बैच भी हैं','और हाँ|*MHOW*|*INDORE*|*Classroom* Batch भी'),
('साथ में रेज़्यूमे रिव्यू|मॉक इंटरव्यू|और हंड्रेड परसेंट|जॉब सपोर्ट','RESUME REVIEW|MOCK INTERVIEW|100%|JOB SUPPORT'),
('और कोर्स पूरा करने पर|सर्टिफिकेट भी मिलेगा','Course *पूरा* करने पर|*Certificate* भी')]
wt=lambda s:sum(5 if c.isdigit() else 8 if c=='%' else 0 if c in ' .,?।!-' else 1 for c in s)
V=[];
def pres(k,s,off=0.0):V.append(dict(f=f'voc/s{k}.wav',s=round(s,3),p=1,cut=off))
def narr(n,t):
    f=f'tts/z_{n:02d}_{PK.get(str(n),0)}.wav';W=A.get(f);x,sr=sf.read(f);tr=librosa.effects.trim(x,top_db=38,frame_length=1024,hop_length=256)[1];a=max(0,tr[0]/sr-.03);b=min(len(x)/sr,tr[1]/sr+.05,(W[-1][2]+.12) if W else 99)
    o=f'voc/sz{n}.wav';os.system(f'ffmpeg -v error -y -ss {a:.3f} -t {b-a:.3f} -i {f} -af "atempo={SP},afade=t=in:d=0.015,areverse,afade=t=in:d=0.03,areverse" -ar 48000 {o}');L=sf.info(o).duration
    dd=TX[n][0].split('|');cd=np.cumsum([0]+[wt(z) for z in dd])/sum(wt(z) for z in dd);ph=[]
    W=W or [('x',i*(b-a)/20+a,(i+1)*(b-a)/20+a) for i in range(20)];cw=np.cumsum([0]+[max(1,wt(w[0])) for w in W]);cw=cw/cw[-1]
    for c in cd[:-1]:
        k=int(np.argmin(abs(cw[:-1]-c)));z=max(0,(W[k][1]-a)/SP);i=max(0,(float(np.interp(c,cw,[w[1] for w in W]+[W[-1][2]]))-a)/SP)
        if abs(z-i)>.45 or (ph and z<=ph[-1]+.12):z=max(i,ph[-1]+.2 if ph else 0)
        ph.append(z)
    ph[0]=0;V.append(dict(f=o,s=round(t,3)));return [round(t+z,3) for z in ph],t+L
q=lambda t:round(round(t*24)/24,4)
D={};D['A']=0;pres(0,.2);pres(1,2.98);D['B']=5.25;pres(2,5.28);D['C']=10.5;pres(3,10.52)
t=15.0;D['N1']=t;D['n1'],t=narr(0,t+.02);t=q(t+.12);D['N2']=t;D['n2'],t=narr(1,t);t=q(t+.12);D['D']=t;pres(4,t);dj=t-17.5
t=q(t+4.1);D['N3']=t;D['n3'],t=narr(2,t);t=q(t+.12);D['N4']=t;D['n4'],t=narr(3,t);t=q(t+.12);D['N5']=t;D['n5'],t=narr(4,t);t=q(t+.2);D['E']=t;pres(5,t+.02);de=t-24.93;D['card']=q(27.95+de);D['end']=q(24.95+de+7.05+.45)
o=json.load(open('w8/data.json'))['caps'];cp=[]
for c in o:
    d=0 if c['s']<15 else dj if c['s']<23 else de
    cp.append([round(c['s']+d,3),round(c['e']+d,3),[[w['t'],round(w['s']+d,3)] for w in c['w']]])
D['caps']=cp;D['tx']=[x[1].split('|') for x in TX]
json.dump(D,open('w12/data.json','w'),ensure_ascii=False);json.dump(V,open('vo12.json','w'));print({k:v for k,v in D.items() if k not in('caps','tx')})
