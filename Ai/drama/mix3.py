src=open('mix.py').read();src2=open('mix2.py').read()
from al import aud,openn
from shots import S
import json,numpy as np,subprocess
LEN=[aud(i) for i in range(11)]
L=['Waah! Kamaal ka bot hai! Refund policy kya hai?','60 din mein full refund! Policy 4.2!','Sir… aisi koi policy hai hi nahi!','Matlab yeh toh POLITE LIAR hai!','Ji haan! Par poore confidence se!','Na grounding, na evals… aur maine ise LIVE kar diya!','Ruko! Decode Spark mein seekho: Agents, RAG aur Evals!','Aur fees kitni hai?','₹35,000… aur us par 90% OFF!','Arre waah! Final price?','Comment karo: AI! Ya abhi call karo!']
F=lambda i:int(np.ceil(len(LEN[i])/1600))
seq=[('br',None,22),('c0',0),('b1',1,F(1)+8),('e2',2),('c3',3),('cp',None),('b4',4,F(4)+10),('e5',5),('t6',6),('e7',7),('t8',8),('e9',9),('t10',10)]
sh=[];ln=[];f=0
for q in seq:
  n,i=q[0],q[1];c,p,l=S.get(n,(None,None,4 if n[0]=='b' else 0));d=len(p) if p else q[2]
  sh.append(dict(n=n,a=f,b=f+d,p=p));
  if i is not None:ln.append(dict(i=i,t=f/30+l/30,d=len(LEN[i])/48000,txt=L[i],m=[round(float(x),2) for x in openn(LEN[i])] if n[0]=='b' else None))
  f+=d
print('frames',f,f/30);D=f/30
exec(src[:src.index("m=rd(")].replace("D=70",f"D={D}"));N=f*1600;exec(src[src.index("X=np.zeros"):src.index("boom(.1,.35)")])
V=np.zeros((N,2),'f4')
FX={'c':'rubberband=pitch=0.94,','e':'','t':'','b':'rubberband=pitch=1.22,flanger=delay=3:depth=1.5:regen=30:speed=.4,chorus=.7:.7:22|31:.35|.3:.25|.4:1.5|2,'}
for l in ln:
  w='cbecbetetet'[l['i']];r=.12 if w!='b' else .06
  o=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af',FX[w]+f'highpass=f=85,equalizer=f=3500:t=q:w=1:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=6:release=110:makeup=2,apad=pad_dur=0.6,aecho=.9:.5:28|47:{r}|{r*.7},loudnorm=I=-16:TP=-2:LRA=7,aresample=48000','-ac','2','-f','f32le','-'],input=LEN[l['i']].tobytes(),capture_output=True).stdout
  assert len(o)>9e4,(l["i"],"empty voice")
  put(V,np.frombuffer(o,'f4').reshape(-1,2),l['t'])
T={s_['n']:s_['a']/30 for s_ in sh};wt=lambda i,k:next(l['t']+l['d']*.94*sum(len(x)+1 for x in l['txt'].split()[:k])/len(l['txt']) for l in ln if l['i']==i)
c=dict(sh=sh,ln=ln,nf=T['e2']+.95,r=[wt(5,0),wt(5,2),wt(5,7)],m=[wt(6,5),wt(6,6),wt(6,8)],strike=wt(8,0)+.7,stamp=wt(8,4)-.1,box=T['e9']+.9,cta=wt(10,0),D=D)
json.dump(c,open('w4/c.json','w'));open('w4/cfg.js','w').write('const CFG='+json.dumps(c,ensure_ascii=False)+';')
fm=lambda x:'%02d:%02d:%02d,%03d'%(0,x//60,x%60,round(x%1*1000)%1000)
open('q.srt','w').write('\n'.join(f"{k+1}\n{fm(l['t'])} --> {fm(min(l['t']+l['d']+.1,D))}\n{l['txt']}\n" for k,l in enumerate(ln)))
# applause (synth), ambience, effects
a=src2.index('R=np.random');b=src2.index('A=A[:N+SR*4]');exec(src2[a:b]);tm=np.arange(N)/SR
X+=(A[2*SR:2*SR+N]/abs(A).max()*np.interp(tm,[0,T['c0'],T['c0']+1.2,T['c0']+2],[.8,.7,.12,0])[:,None]).astype('f4')
am=R.normal(size=(N,2));am=sosfilt(butter(2,[120,900],'band',fs=SR,output='sos'),am,axis=0);X+=(am/abs(am).max()*np.interp(tm,[0,T['t6']-.1,T['t6']],[.05,.05,0])[:,None]).astype('f4')
exec(src2[src2.index('def hb('):src2.index('boom(TT[1]')].replace('X,np','X,np'))
s(1490,T['b1'],.35);s(3109,wt(1,5),.4);s(1492,T['e2']-.02,.4);boom(T['e2'],.5);s(1489,c['nf'],.35);boom(c['nf'],.7)
hb(T['e2']+.6,T['c3']-.2,.5,.7);boom(T['c3'],.9);boom(T['cp'],.7);s(1490,T['b4'],.35);boom(T['e5'],.6);hb(T['e5']+.3,T['t6']-.3,.55,.72)
for z in c['r']:s(3005,z,.5)
riser(T['t6']-.7,T['t6']+.05,.25);boom(T['t6'],.55);shimmer(T['t6']+.1,.25)
for z in c['m']:s(3109,z,.35)
s(1490,T['e7'],.25);s(1490,T['t8'],.3);s(1490,c['strike'],.4);boom(c['stamp']+.18,.7);s(3005,c['stamp']+.18,.6);s(1490,T['e9'],.25);s(3005,c['box'],.4);s(3109,c['cta'],.45);shimmer(c['cta']+.6,.2)
m=rd('aud/mus/33.mp3');mo=m.mean(1);hh=240;en=np.sqrt(np.array([(mo[i:i+hh]**2).mean() for i in range(0,len(mo)-hh,hh)]));on=np.maximum(0,np.diff(np.log(en+1e-3)))
pr=60/120.3;ph=np.arange(0,pr,.005);sc=[sum(on[int((p+k*pr)*200)-1:int((p+k*pr)*200)+2].max() for k in range(30,140)) for p in ph];bt=ph[int(np.argmax(sc))]
t0=T['t6'];q0=bt+round((38-bt)/(pr*4))*pr*4;st=q0-t0;M=m[int(st*SR):int(st*SR)+N].astype('f4').copy();lp=sosfilt(butter(3,420,fs=SR,output='sos'),M,axis=0).astype('f4')*1.5
g1=np.interp(tm,[0,T['e2']-.03,T['e2'],T['b4'],T['b4']+.01,D],[1,1,0,0,0,0]);g1=np.where(tm>=t0,1,g1);g2=np.where((tm>=T['c3'])&(tm<t0-.35),1,0.);sm=np.ones(480)/480;g1=np.convolve(g1,sm,'same');g2=np.convolve(g2,sm,'same')
M=(M*g1[:,None]*np.interp(tm,[0,t0,t0+.01,D-.5,D],[.75,.75,1,1,0])[:,None]+lp*g2[:,None]).astype('f4')
c['beat']=t0;open('w4/cfg.js','w').write('const CFG='+json.dumps(c,ensure_ascii=False)+';')
for x in sh[1:]:s(1490,x['a']/30-.06,.32)
for l in ln:
  pw={0:[3,6],2:[2,5],3:[3],5:[3,8],6:[3,5],7:[2],8:[1,4],9:[2],10:[2,5]}.get(l['i'],[])
  for z in pw:s(3109,wt(l['i'],z),.22)
s(1486,c['stamp']+.15,.3)
k=tm;dr=(np.sin(2*np.pi*55*k)+.6*np.sin(2*np.pi*58.3*k)+.35*np.sin(2*np.pi*110.4*k))*np.interp(k,[0,T['e2'],T['e2']+.3,T['t6']-.3,T['t6']],[0,0,.07,.12,0]);X+=np.stack([dr,dr],1).astype('f4')
env=sosfilt(butter(1,5,fs=SR,output='sos'),abs(V).max(1));u=np.clip(env/.1,0,1);M*=(1/(1+u*2.6))[:,None];X*=(1/(1+u*.7))[:,None]
O=V*1.5+M*.5+X*.65;subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','volume=-1.5dB,alimiter=limit=.8:level=0','-ar','48000','aud/mix3.wav'],input=O.astype('f4').tobytes());print({k:round(v,2) for k,v in T.items()})
db=lambda z,a,b:round(float(20*np.log10(np.sqrt((z[int(a*SR):int(b*SR)]**2).mean())+1e-9)),1)
for l in ln:a,b=l['t'],l['t']+l['d'];print(l['i'],'V',db(V*1.5,a,b),'M',db(M*.5,a,b),'X',db(X,a,b))
