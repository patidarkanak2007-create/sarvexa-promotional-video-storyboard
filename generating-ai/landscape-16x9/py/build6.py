# 16:9 cut: presenter shots run at native speed with their own voice
import json,os,soundfile as sf,numpy as np
T=[0,3.0,5.25,10.5,15.5,18.5,27.5,31.75,39.25];end=48.0
q=dict(grab=1.5,ready=4.75,sw=7.8,on=8.85,click=12.0,poster=17.0,course=19.72,proj=23.0,cls=28.1,onl=29.45,cert=34.1,sup=36.0,sup2=38.05,call=42.73)
# clip, voice in/out inside the clip, timeline offset (timeline = clip + off)
VO=[(1,1.20,3.40,-1.0),(1,3.98,6.16,-1.0),(2,1.78,6.90,3.5),(5,.52,4.90,18.0),(7,.50,4.42,27.0),(10,1.20,8.25,38.25)]
FV=[('f_0_1',.12,4.8,10.5),('f_1_1',0,4.03,23.1),('f_2_1',.08,3.95,31.85),('f_3_0',.08,2.98,36.0)];V=[]
for n,(c,a,b,o) in enumerate(VO):
    x,s=sf.read(f'voc/v{c}.wav',always_2d=True);y=x[int(a*s):int(b*s)].mean(1);k=int(.03*s);y[:k]*=np.linspace(0,1,k);y[-3*k:]*=np.linspace(1,0,3*k)
    f=f'voc/s{n}.wav';sf.write(f,y,s);V.append(dict(f=f,s=a+o,d=b-a))
for n,(f,a,b,o) in enumerate(FV):
    x,sr=sf.read(f'tts/{f}.wav');y=x[int(a*sr):int(b*sr)].copy();k=int(.02*sr);y[:k]*=np.linspace(0,1,k);y[-3*k:]*=np.linspace(1,0,3*k);g=f'voc/f{n}.wav';sf.write(g,y,sr);V.append(dict(f=g,s=a+o,d=b-a))
json.dump(V,open('vo6.json','w'))
C=[(-1.0,[[('क्या AI',1.27),('आपकी',2.02)],[('JOB',2.45),('ले लेगा?',2.8)]]),(-1.0,[[('या आपको',4.03)],[('JOB के लिए',4.62),('तैयार करेगा?',5.24)]]),
 (3.5,[[('फर्क सिर्फ',1.9),('इतना है',2.5)],[('कि आपको',3.1),('AI चलाना',4.2)],[('आता है',5.25),('या नहीं',6.2)]]),
 (18.,[[('Decode Spark के',.6)],[('Generative AI',1.68),('Course में',2.62)],[('आप ये सब',3.22),('सीख सकते हैं',3.95)]]),
 (27.,[[('पूरे 6 महीने का',.6),('Course',1.8)],[('Live Online',2.43),('Classes के साथ',3.45)]])]
caps=[];cut=[5.25,10.5,23.0,31.75]
for (o,G),z in zip(C,[5.25]+cut):
    for i,g in enumerate(G):caps.append(dict(s=round(g[0][1]+o,2),e=0,w=[dict(t=t,s=round(s+o,2)) for t,s in g],z=z))
for a,b in zip(caps,caps[1:]+[dict(s=99)]):a['e']=min(a.pop('z'),b['s'])
caps[0]['s']=0;caps[0]['w'][0]['s']=0
json.dump(dict(T=T,q=q,end=end,caps=caps),open('w6/data.json','w'),ensure_ascii=False)
# picture: name -> clip, cached region, (timeline a,b), (clip a,b); 24 fps, whole source frames
import functools
@functools.lru_cache(None)
def have(c,r):return [int(f[len(f'{c}_{r}_'):-4]) for f in os.listdir('ct/up') if f.startswith(f'{c}_{r}_') and not f.endswith('.t.jpg')]
P=dict(a=(1,'full',[(0,5.25,1.0,6.25)]),b=(2,'full',[(5.25,10.5,1.75,7.0)]),c=(3,'215_0',[(10.5,12.4,0,1.9),(12.4,14.1,1.9,4.5),(14.1,15.5,4.5,5.95)]),e=(6,'70_0',[(15.5,17.1,2.5,3.58)]),f=(6,'60_0',[(17.0,18.5,3.7,4.9)]),
 g=(5,'full',[(18.5,23.0,.5,5.0)]),h=(6,'30_20',[(23,24.7,5.0,6.35),(24.7,26.4,6.5,7.9),(26.4,27.5,8.05,8.9)]),i=(6,'80_20',[(23,24.5,1.34,2.4),(24.5,26,2.54,3.56),(26,27.5,9.0,9.95)]),
 j=(7,'full',[(27.5,31.75,.5,4.75)]),m=(8,'85_0',[(31.75,36,3.75,8.5)]),n=(9,'105_0',[(36,39.25,5.72,7.97)]),o=(10,'214_0',[(39.25,40.75,1.17,2.5),(40.75,48,2.5,9.75)]))
RG={}
for n,(c,r,Z) in P.items():
    os.makedirs(f'w6/clip/{n}',exist_ok=True);f0=round(Z[0][0]*24);f1=round(Z[-1][1]*24);RG[n]=[f0,f1-1]
    for f in range(f0,f1):
        a,b,u,v=next(z for z in Z if f<round(z[1]*24));s=round((u+(f/24-a)/(b-a)*(v-u))*24)
        d=f'w6/clip/{n}/{f}.jpg'
        if os.path.lexists(d):os.remove(d)
        S=lambda k:f'ct/up/{c}_{r}_{k}.jpg'
        if r!='full':
            s=min((k for k in have(c,r)),key=lambda k:abs(k-s))
        os.symlink(os.path.abspath(S(s)),d)
json.dump(RG,open('w6/rg.json','w'));print(RG)
