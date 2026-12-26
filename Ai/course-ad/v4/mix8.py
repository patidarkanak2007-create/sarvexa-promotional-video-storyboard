import json,os,subprocess,numpy as np
K=1.1
E=[5.62,3.66,4.85,4.14,4.05,3.96,4.8,4.15,5.42]
# phrase = (start in take, [(word, highlight)])
CP=[[(.09,'RUKO!*'),(.91,'Agar aap AI*'),(1.8,'seekhna* chahte ho'),(3.19,'toh ye video*'),(3.95,'aakhir tak* dekhna')],
[(.09,'Decode Spark ke'),(1.11,'AI COURSE* mein'),(2.52,'ADMISSION* chalu hain')],
[(.11,'Yahan aap seekhoge'),(1.86,'AI AGENTS*'),(3.23,'RAG*'),(3.94,'aur EVALS*')],
[(.1,'Aur sirf THEORY* nahi'),(1.9,'aap khud'),(2.51,'PRACTICAL PROJECTS*'),(3.55,'banaoge')],
[(.09,'CLASSROOM* mein aao'),(1.37,'ya ghar baithe'),(2.56,'LIVE ONLINE* seekho')],
[(.07,'Saath mein milega'),(1.1,'CERTIFICATE*'),(2.06,'aur 100%*'),(2.95,'JOB SUPPORT*')],
[(.09,'Course ki fees hai'),(1.1,'₹35,000*'),(2.26,'lekin abhi chal raha hai'),(3.7,'90% OFF*')],
[(.11,'FINAL PRICE*'),(.9,'jaanna hai?'),(1.99,'Toh comment mein likho'),(3.4,'“AI”*')],
[(.1,'Ya phir'),(.97,'seedha CALL* karo'),(2.24,'DECODE SPARK*'),(3.54,'AI* seekho'),(4.63,'AAGE BADHO!*')]]
# scene = (line, start, mode, clip, card, extra)
SC=[(0,0,'full','p1',None,{}),(0,.91,'split','think','ask',{}),(0,3.19,'full','wow',None,{}),
(1,.0,'card',None,'logo',{'k':[.09,1.11]}),(1,2.52,'split','class','adm',{}),
(2,.0,'split','type','kit',{'k':[1.86,3.23,3.94]}),(2,3.23,'split','lap2','kit',{'k':[1.86,3.23,3.94]}),(2,3.94,'split','lap3','kit',{'k':[1.86,3.23,3.94]}),
(3,.0,'split','write','theory',{'k':[1.2]}),(3,1.9,'split','man','proj',{}),
(4,.0,'full','class2',None,{}),(4,1.37,'full','online',None,{}),
(5,.0,'split','p3','cert',{'k':[.2]}),(5,2.06,'full','yes',None,{}),(5,2.95,'full','yes2',None,{}),
(6,.0,'split','clap','fee',{'k':[1.1,2.26]}),(6,3.62,'split','wow2','off',{'k':[3.7]}),
(7,.0,'split','thumb','lock',{}),(7,1.99,'card',None,'form',{'k':[3.4]}),
(8,.0,'split','phone','call',{}),(8,2.24,'split','fam','end',{}),(8,4.63,'split','fam2','end',{'same':1})]
G0=.08;t=G0;ln=[]
for i in range(9):ln.append(dict(i=i,o=t,e=t+E[i]/K));t+=E[i]/K+.02
D=t+2.6;N_=int(D*30);D=N_/30;at=lambda i,x:ln[i]['o']+x/K
sh=[]
for i,x,m,v,c,e in SC:
  s=dict(a=max(0,round((at(i,x)-.05)*30)),m=m,v=v and v.replace('class2','class'),c=c);
  if 'k' in e:s['k']=[round(at(i,z),3) for z in e['k']]
  if m=='split':s['o']={**dict(think=220,type=200,lap2=100,lap3=60,write=60,man=330,p3=100,clap=200,wow2=60,thumb=40,phone=60,fam=215,fam2=170),'class':260}[v]
  sh.append(s)
sh[0]['a']=0
for a,b in zip(sh,sh[1:]+[dict(a=N_)]):a['b']=b['a']
cp=[]
for i,L in enumerate(CP):
  for j,(x,s) in enumerate(L):
    b=at(i,L[j+1][0])-.04 if j+1<len(L) else (at(i+1,CP[i+1][0][0])-.04 if i<8 else D);cp.append(dict(a=round(at(i,x)-.04,3),b=round(b,3),w=s))
def hl(s):  # words up to a '*' that are upper case or marked are highlighted
  o=[]
  for w in s.split():o.append([w.replace('*',''),int('*' in w or (w.isupper() and len(w)>2) or w in('90%','AI'))])
  return o
S0=[dict(c) for c in cp]
for c in cp:c['w']=hl(c['w'])
cnt={n:len(os.listdir('w8/v/'+n)) for n in os.listdir('w8/v')}
json.dump(dict(sh=sh,cp=cp,n=cnt,pill=at(1,2.52),D=D),open('w8/c.json','w'));open('w8/cfg.js','w').write('const CFG='+open('w8/c.json').read()+';')
fm=lambda x:'%02d:%02d:%02d,%03d'%(0,x//60,x%60,round(x%1*1000)%1000)
open('q8.srt','w').write('\n'.join(f"{k+1}\n{fm(c['a'])} --> {fm(min(c['b'],c['a']+3))}\n{c['w'].replace('*','')}\n" for k,c in enumerate(S0)))
print(D,N_,[round((s['b']-s['a'])/30,2) for s in sh])
src=open('mix.py').read()
exec(src[:src.index("m=rd(")].replace("D=70",f"D={D}"));N=N_*1600;exec(src[src.index("X=np.zeros"):src.index("boom(.1,.35)")]);V=np.zeros((N,2),'f4')
for l in ln:
  i=l['i'];o=subprocess.run(['ffmpeg','-v','error','-i',f'tts/x_{i}.wav','-af',f'atrim=0:{E[i]},afade=t=out:st={E[i]-.06}:d=0.06,rubberband=tempo={K},highpass=f=90,equalizer=f=3500:t=q:w=1:g=3,equalizer=f=9000:t=q:w=.8:g=2,acompressor=threshold=-20dB:ratio=3:attack=6:release=110:makeup=2,loudnorm=I=-15:TP=-2:LRA=7','-ar','48000','-ac','2','-f','f32le','-'],capture_output=True);assert len(o.stdout)>9e4,o.stderr
  put(V,np.frombuffer(o.stdout,'f4').reshape(-1,2),l['o'])
tm=np.arange(N)/SR;m=rd('aud/mus/33.mp3');M=m[int(38*SR):int(38*SR)+N].astype('f4').copy()
if len(M)<N:M=np.pad(M,((0,N-len(M)),(0,0)))
M*=np.interp(tm,[0,.02,D-1,D],[1,1,1,0])[:,None]
for x in sh[1:]:s(1490,x['a']/30-.05,.3)
for x in sh:
  if x['c'] in('adm','cert','end','logo','form'):boom(x['a']/30+.05,.4)
  if x['c']=='kit':pass
  if x['c']=='cert':shimmer(x['k'][0],.22)
  if x['c'] in('fee',):s(3005,x['k'][1],.45)
  if x['c']=='off':boom(x['k'][0]+.05,.8);s(3005,x['k'][0]+.05,.6)
  if x['c']=='theory':s(3005,x['k'][0],.45)
for z in sh[5]['k']+[at(7,3.4),at(7,3.4)+.32,at(7,3.4)+.6]:s(3109,z,.4)
env=sosfilt(butter(1,5,fs=SR,output='sos'),abs(V).max(1));u=np.clip(env/.1,0,1);M*=(1/(1+u*4.6))[:,None];X*=(1/(1+u*1.8))[:,None];O=V*1.7+M*.5+X*.6
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','volume=-1.5dB,alimiter=limit=.8:level=0','-ar','48000','aud/mix8.wav'],input=O.astype('f4').tobytes(),check=True)
