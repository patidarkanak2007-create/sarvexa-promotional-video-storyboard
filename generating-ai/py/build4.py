# reel timeline from real voice lengths; A = word times (seconds inside each file) for caption groups
import json,numpy as np,soundfile as sf
C=json.load(open('reel_pick.json'))
M=['AI आपकी|JOB लेगा?','या आपको / JOB के लिए|तैयार करेगा?','फर्क सिर्फ / एक चीज़|का है / आपको AI|चलाना / आता है|या नहीं!','ये देखिए! / बस एक|लाइन लिखिए / और image|तैयार!','उसी image से|VIDEO / और फिर|पूरा POSTER','Decode Spark|के / Generative AI|Course में / आप यही सब|सीखते हैं / असली|Projects के साथ','6 महीने का|Course / Classroom|भी / और Live|Online भी','Course पूरा|करने पर / Certificate / और साथ में / 100%|Job Support','']
T=[];V=[];caps=[];t=0.;W=[];gap=[.12,.35,.3,.45,.3,.35,.3,.45,0]
up=lambda x:np.ceil(round(x*4,3))/4
for n in range(9):
    f,a,b,w=C[n]['f'],C[n]['a'],C[n]['b'],C[n]['w'];x,s=sf.read(f);y=x[int(a*s):int(b*s)].copy();k=int(.015*s);y[:k]*=np.linspace(0,1,k);k=int(.06*s);y[-k:]*=np.linspace(1,0,k);sf.write(f'tts/reel_{n}.wav',y,s)
    T.append(round(float(t),2));st=t+(.1 if n else .05)+(.35 if n==8 else 0);V.append(dict(f=f'tts/reel_{n}.wav',s=round(float(st),3),d=len(y)/s));W.append([float(st+z-a) for z in w])
    if M[n]:
        gs=[g.strip().split('|') for g in M[n].split('/')];z=0;assert sum(map(len,gs))==len(w),(n,sum(map(len,gs)),len(w))
        for g in gs:
            ww=[dict(t=p,s=round(W[n][z+i],2)) for i,p in enumerate(g)];z+=len(g);caps.append(dict(s=ww[0]['s'],e=99,w=ww))
    t=up(st+len(y)/s+gap[n]);
    if caps and M[n]:caps[-1]['e']=round(float(t),2)
for a,b in zip(caps,caps[1:]):a['e']=round(min(a['e'],b['s']),2)
caps[0]['s']=0;caps[0]['w'][0]['s']=0
q=dict(grab=round(W[0][1]+.12,2),ready=round(W[1][2]+.25,2),sw=W[2][3]-.1,on=W[2][5]+.1,click=W[3][2]+.45,poster=W[4][3]-.05,course=W[5][2],proj=W[5][6]-.1,cls=W[6][2]-.1,onl=W[6][4]-.05,cert=W[7][2]-.05,sup=W[7][4]-.1,sup2=W[7][5]-.05,call=W[8][-1])
q={k:round(float(v),2) for k,v in q.items()};end=round(float(T[8]+7.5),2)
json.dump(dict(T=T,q=q,end=end,caps=caps),open('w4/data.json','w'),ensure_ascii=False);json.dump(V,open('vo4.json','w'));print(T,end,q)
