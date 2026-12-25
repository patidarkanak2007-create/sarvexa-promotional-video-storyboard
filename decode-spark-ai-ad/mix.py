import subprocess,numpy as np
from scipy.signal import butter,sosfilt
SR=48000;D=70;N=D*SR
def rd(f,af='anull'):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,2).copy()
def put(b,x,t,g=1):
  i=int(t*SR);
  if i<0:x=x[-i:];i=0
  x=x[:len(b)-i];b[i:i+len(x)]+=x*g
m=rd('aud/mus/69.mp3');M=np.zeros((N,2),'f4')
def seg(a,b,src):
  f=int(.012*SR);x=m[int(src*SR)-f:int((src+b-a)*SR)+f].copy();w=np.linspace(0,1,2*f)[:,None];x[:2*f]*=w;x[-2*f:]*=w[::-1];put(M,x,a-.012)
seg(0,15,13.12);seg(15,32,32.12);seg(32,42,16.12);seg(42,70,32.12);print('mus',len(m)/SR)
t=np.arange(N)/SR;M[:,:]*=np.interp(t,[0,.5,3,3.01,14.98,15,31.98,32,41.98,42,67.5,70],[0,2.4,2.4,1.25,1.25,.95,.95,1.2,1.2,.95,.95,0])[:,None]
V=np.zeros((N,2),'f4');vf='highpass=f=85,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3500:t=q:w=1:g=2.5,equalizer=f=9500:t=q:w=.8:g=2,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,loudnorm=I=-16:TP=-2:LRA=7'
for f,a in [('f0_0',3.05),('f0_1',9.05),('f0_2',15.15),('f0_3',20.15),('n4_2',28.2),('n5_0',32.25),('f0_6',42.25),('f0_7',50.85)]:
  x=rd(f'tts/{f}.wav',vf);x[-2400:]*=np.linspace(1,0,2400)[:,None];put(V,x,a)
# room
ir=np.random.default_rng(1).normal(size=(int(.5*SR),2))*np.exp(-np.arange(int(.5*SR))/SR*11)[:,None];ir[:int(.012*SR)]=0
from scipy.signal import fftconvolve
wet=fftconvolve(V,ir,axes=0)[:N];V=V+wet/abs(wet).max()*.045
X=np.zeros((N,2),'f4');C={}
def s(i,ev,g,peak=True):
  if i not in C:
    x=rd(f'aud/sfx/{i}.mp3');e=np.convolve(abs(x).max(1),np.ones(480)/480,'same');C[i]=(x/abs(x).max(),e.argmax()/SR,np.argmax(e>.08*e.max())/SR)
  x,p,o=C[i];put(X,x,ev-(p if peak else o),g)
def boom(ev,g):
  k=np.arange(int(1.6*SR))/SR;y=np.sin(2*np.pi*(42*k+ 38*(1-np.exp(-k*14))/14*1.0))*np.exp(-k*2.6)*np.minimum(1,k*400);put(X,np.stack([y,y],1).astype('f4'),ev,g)
def riser(a,b,g):
  n=int((b-a)*SR);r=np.random.default_rng(3).normal(size=(n,2));o=np.zeros((n,2));K=24
  for q in range(K):
    i,j=q*n//K,(q+1)*n//K;f=300*(22**(q/K));z=sosfilt(butter(2,[f,min(f*2,20000)],'band',fs=SR,output='sos'),r,axis=0);o[i:j]=z[i:j]
  put(X,(o*np.linspace(0,1,n)[:,None]**2.4).astype('f4'),a,g)
def shimmer(ev,g):
  k=np.arange(int(2.2*SR))/SR;L=np.zeros((len(k),2))
  for q,f in enumerate([1174.7,1480,1760,2349.3,2960]):
    d=q*.055;kk=np.maximum(k-d,0);y=np.sin(2*np.pi*f*kk)*np.exp(-kk*3.2)*np.minimum(1,kk*300);L[:,0]+=y*(1-q*.15);L[:,1]+=y*(.4+q*.15)
  put(X,L.astype('f4')/3,ev,g)
boom(.1,.35);s(1489,.3,.3);s(3005,1.55,.35);riser(1.4,3,.28);boom(3,.55);s(1492,3,.4)
for i in range(8):s(2568,3.2+i*.08,.3)
s(1490,4.75,.4);s(1492,6.5,.4);s(1489,7.1,.25)
s(1490,9,.35)
for i in range(14):s(2568,9.3+i*.06+(i%3)*.008,.42)
s(3005,10.3,.5);s(3109,10.55,.35);s(1492,12,.35)
for i in range(3):s(3109,12.1+i*.42,.35)
shimmer(13.5,.14)
riser(13.6,15,.25);boom(15,.6);s(1489,15,.35)
for w in(16.9,17.8):s(1490,w-.05,.4)
s(1492,19.85,.45);boom(20,.4)
for k,z in enumerate([20,21,22,23,23.75]):
  if k:s(1492 if k%2 else 1490,z+.08,.38)
  s(3005,z+.2,.5);s(3124,z+.25,.3)
s(1489,26,.4);s(1492,27.5,.4);s(1490,28.75,.4)
for z in(27.65,27.75,28.98):s(3109,z,.35)
boom(32,.35);s(1490,32.1,.35);s(1492,37.3,.4);shimmer(37.6,.28)
riser(40.9,42,.22);boom(42,.55);s(1492,42,.35);riser(44.3,45.5,.22);boom(45.55,.6);s(3108,45.6,.15)
s(1490,47.05,.4)
for i in range(3):s(3109,47.35+i*.38,.35)
s(1492,51,.35);riser(57.8,59,.28);boom(59,.5);shimmer(59.4,.25);s(1492,61.15,.4);boom(61.2,.6)
for i in range(3):s(3109,61.7+i*.4,.3)
riser(63,64.2,.28);boom(64.2,.8);s(1492,64.15,.4);shimmer(64.85,.3);s(3005,65.4,.5);boom(65.4,.3);s(3109,65.75,.3);s(3109,66,.3)
env=abs(V).max(1);env=sosfilt(butter(1,5,fs=SR,output='sos'),env);duck=1/(1+np.clip(env/.1,0,1)*2.0);M*=duck[:,None];X*=(1/(1+np.clip(env/.1,0,1)*.4))[:,None]
db=lambda z,a,b:round(20*np.log10(np.sqrt((z[int(a*SR):int(b*SR)]**2).mean())+1e-9),1)
for n,a,b in[('l1',3.2,8.4),('l2',9.1,14),('l3',15.3,19.8),('l4',20.2,25),('l5',28.3,31.3),('l6',32.4,41.5),('l7',42.3,50.4),('l8',50.9,58),('hook',0,3),('end',64.5,68)]:print(n,'V',db(V*1.45,a,b),'M',db(M*.62,a,b),'X',db(X,a,b))
O=M*.62+V*1.45+X;subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','alimiter=limit=.9:level=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000','aud/mix.wav'],input=O.astype('f4').tobytes())
