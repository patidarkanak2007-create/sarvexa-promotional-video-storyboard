import re
src=open('mix.py').read();exec(src[:src.index("m=rd(")].replace("D=70","D=25"))
import json
g=src[src.index("X=np.zeros"):src.index("boom(.1,.35)")];exec(g)
TP=1.27;V=np.zeros((N,2),'f4')
vf='highpass=f=85,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3500:t=q:w=1:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,loudnorm=I=-16:TP=-2:LRA=7'
# (file, in, out, gap before)
Q=[(0,.08,1.24,.04),(0,1.3,2.52,.0),(0,2.52,4.55,.05),(1,.08,2.02,.10),(1,2.28,3.44,.08),(1,3.54,4.56,.0),(2,.08,.44,.22),(2,.70,2.88,.16),(3,.08,1.66,.14),(3,2.0,3.52,.10),(4,.08,1.0,.10),(4,1.08,1.96,.03),(4,2.16,2.9,.07),(5,.08,2.32,.14),(5,2.6,3.44,.08),(6,.08,1.16,.10),(6,1.28,1.86,.03),(6,2.0,2.72,.03),(7,.06,1.2,.16),(7,1.28,2.6,.02),(8,.06,1.0,.12),(8,1.2,2.95,.08),(9,.1,1.52,.18)]
raw={i:rd(f'tts/p0_{i}.wav',vf) for i in range(10)};t=0;S=[]
for f,a,b,gp in Q:
  x=raw[f][int(a*SR):int(b*SR)].copy();k=240;x[:k]*=np.linspace(0,1,k)[:,None];x[-3*k:]*=np.linspace(1,0,3*k)[:,None]
  x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af',f'rubberband=tempo={TP}:formant=preserved','-f','f32le','-'],input=x.astype('f4').tobytes(),capture_output=True).stdout,'f4').reshape(-1,2)
  t+=gp;S.append([t,x]);t+=len(x)/SR
sl=(24.97-t)/sum(1 for q in Q if q[3]>=.1);print('end',round(t,2),'extra per pause',round(sl,3));o=0
for q,s_ in zip(Q,S):
  if q[3]>=.1:o+=sl
  s_[0]+=o;put(V,s_[1],s_[0])
B=[round(x[0],3) for x in S];E=[round(x[0]+len(x[1])/SR,3) for x in S]
TT=[0,B[2]-.03,B[3]-.05,B[6]-.05,B[8]-.05,B[13]-.05,B[18]-.08,B[22]-.1,25]
c=dict(T=TT,loop=2.4,nf=B[7]-TT[3]+.45,ev=B[9]+.05,pn=B[10]-.03,r1=B[11]-.03,r2=B[12]-.03,lock=B[14],gate=B[15]-.35,m=[B[15]+.35,B[16],B[17]],strike=B[18]+.35,stamp=B[19]+.1,box=B[20]-.1,cta=B[21]+.1)
L_=['Client demo mein sab taali maar rahe the…','aur engineer ki saans atak gayi.','AI ne ek policy quote ki.','Clean citation. Full confidence.','Bas… woh policy exist hi nahi karti.','Khatra slow bot nahi tha.','Khatra tha yeh polite liar.','Na grounding, na evals. Phir bhi live.','Usne decodespark.in khola. Gate locked.','Andar: Agents, RAG, Evals.','₹35,000 par 90% OFF.','Final number? Comment karo: AI','Kyunki us din bhi…']
i0=[0,2,3,4,6,8,9,10,13,15,18,20,22,23];cap=[[B[i0[k]],(B[i0[k+1]] if k<12 else 25)-.02,L_[k]] for k in range(13)]
f=lambda x:'00:00:%06.3f'%x
open('p.srt','w').write('\n\n'.join(f'{k+1}\n{f(a).replace(".",",")} --> {f(b).replace(".",",")}\n{x}' for k,(a,b,x) in enumerate(cap))+'\n')
c['cap']=[x for k,x in enumerate(cap) if k not in(10,11)];open('w2/cfg.js','w').write('const CFG='+json.dumps(c,ensure_ascii=False)+';');print(c)
# applause: seven people, continuous over the loop
R=np.random.default_rng(4);A=np.zeros((N*2,2),'f4')
for p in range(9):
  tt=R.random()*.2;pan=R.random();ra=R.uniform(4.2,6.2);fc=R.uniform(900,1900);g0=R.uniform(.5,1)
  while tt<30:
    n=int(.06*SR);k=np.arange(n)/SR;z=sosfilt(butter(2,[fc*.6,fc*1.9],'band',fs=SR,output='sos'),R.normal(size=n))*np.exp(-k*85);z=z/abs(z).max()*g0*R.uniform(.6,1);A[int(tt*SR):int(tt*SR)+n]+=np.stack([z*(1-pan*.7),z*(.3+pan*.7)],1)[:len(A)-int(tt*SR)];tt+=1/ra*R.uniform(.88,1.14)
A=A[:N+SR*4];from scipy.signal import fftconvolve
ir=R.normal(size=(int(.35*SR),2))*np.exp(-np.arange(int(.35*SR))/SR*14)[:,None];w=fftconvolve(A,ir,axes=0)[:len(A)];A=A/abs(A).max()*.8+w/abs(w).max()*.25
tm=np.arange(N)/SR;st=TT[7];a0=int(4*SR)
X+=(A[a0:a0+N]*np.interp(tm,[0,TT[1]-.02,TT[1]+.03],[1.0,1.0,0])[:,None]).astype('f4')
e=A[a0-int((25-st)*SR):a0];X[N-len(e):]+=(e*np.interp(np.arange(len(e))/SR,[0,.3],[0,1.0])[:,None]).astype('f4')
k=np.arange(N)/SR
def hb(a,b,g0,sp=.86):
  z=a
  while z<b:
    for d,q in((0,1),(.2,.65)):
      n=int(.25*SR);y=np.sin(2*np.pi*(52*np.arange(n)/SR+22*(1-np.exp(-np.arange(n)/SR*30))/30))*np.exp(-np.arange(n)/SR*17);put(X,np.stack([y,y],1).astype('f4'),z+d,g0*q)
    z+=sp
boom(TT[1],.6);hb(TT[1]+.35,TT[3]-.3,.55)
dr=(np.sin(2*np.pi*55*k)+.6*np.sin(2*np.pi*58.3*k)+.35*np.sin(2*np.pi*110.4*k))*np.interp(k,[0,TT[1],TT[1]+.6,TT[3]-.1,TT[3],c['nf']+TT[3],c['nf']+TT[3]+.3,TT[5]-.3,TT[5]+.5],[0,0,.07,.09,0,0,.10,.13,0]);X+=np.stack([dr,dr],1).astype('f4')
s(1490,TT[2]+.05,.35)
for i in range(16):s(2568,TT[2]+.45+i*.065,.32)
s(3109,TT[2]+1.6,.4);s(3109,TT[2]+2.0,.4)
nf=TT[3]+c['nf'];boom(nf,.9);s(1492,nf,.35);s(1489,nf+.02,.3)
s(3109,TT[4]+.1,.35);boom(c['ev'],.8);s(1492,c['ev'],.3);hb(c['pn'],TT[5]-.2,.75,.62)
for z in(c['pn'],c['r1'],c['r2']):s(3005,z+.05,.5)
s(1490,TT[5],.4);s(3005,c['lock'],.6);riser(c['gate']-.9,c['gate']+.1,.28);boom(c['gate']+.1,.6);shimmer(c['gate']+.2,.25)
for z in c['m']:s(3109,z,.35)
s(1492,TT[6],.35);s(1490,c['strike'],.4);boom(c['stamp']+.18,.7);s(3005,c['stamp']+.18,.6);s(3005,c['box']+.1,.4)
s(3109,c['cta'],.45);s(3108,c['cta']+.05,.15)
m=rd('aud/mus/69.mp3');M=np.zeros((N,2),'f4');gt=c['gate']+.1;q0=32.12-(gt-TT[5]);M[int(TT[5]*SR):]=m[int(q0*SR):int(q0*SR)+N-int(TT[5]*SR)];M*=np.interp(tm,[0,TT[5],gt,TT[7]-.5,TT[7]+.15],[0,.2,1,1,0])[:,None]
env=sosfilt(butter(1,5,fs=SR,output='sos'),abs(V).max(1));u=np.clip(env/.1,0,1);M*=(1/(1+u*2))[:,None];X*=(1/(1+u*.55))[:,None]
db=lambda z,a,b:round(20*np.log10(np.sqrt((z[int(a*SR):int(b*SR)]**2).mean())+1e-9),1)
for i in range(8):print(i,'V',db(V*1.45,TT[i],TT[i+1]),'M',db(M*.6,TT[i],TT[i+1]),'X',db(X,TT[i],TT[i+1]))
O=V*1.45+M*.6+X;subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','volume=-1dB,alimiter=limit=.8:level=0','-ar','48000','aud/mix2.wav'],input=O.astype('f4').tobytes())
