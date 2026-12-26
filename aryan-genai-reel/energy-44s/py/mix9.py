from scipy.signal import fftconvolve as _fc
def fconv(a,b,mode='full'):return _fc(a,b,mode)
import numpy as np,json,soundfile as sf,pyloudnorm as pl,librosa
from scipy.signal import butter,sosfilt
SR=48000;D=json.load(open('w9/data.json'));E=D['end'];N=int(E*SR);V=json.load(open('vo9.json'))
def load(p):
    x,s=sf.read(p,always_2d=True);x=x.mean(1);return librosa.resample(x,orig_sr=s,target_sr=SR) if s!=SR else x
vo=np.zeros(N)
for v in V:
    x=load(v['f']);x=sosfilt(butter(2,85,'high',fs=SR,output='sos'),x)
    x=x+.22*sosfilt(butter(1,3500,'high',fs=SR,output='sos'),x);x*=10**((-19-pl.Meter(SR).integrated_loudness(x))/20)
    r=np.sqrt(np.maximum(0,fconv(x*x,np.ones(960)/960,'same')))+1e-6;x*=np.minimum(1,(r/.16)**-.35);i=int(v['s']*SR);vo[i:i+len(x)]+=x[:N-i]
fx=np.zeros((N,2))
def S(n,t,vol,pan=0,rate=1,cut=None):
    x=load(f'sfx/{n}.wav');x=x/abs(x).max()
    if cut:x=x[:int(cut*SR)]*np.linspace(1,0,int(cut*SR))[:len(x)]**.5
    if rate!=1:x=librosa.resample(x,orig_sr=int(SR*rate),target_sr=SR)
    i=int(max(0,t)*SR);x=x[:max(0,N-i)];fx[i:i+len(x),0]+=x*vol*(1-max(0,pan));fx[i:i+len(x),1]+=x*vol*(1+min(0,pan))

P=D['P'];al=[x for p in P for x in p]
for z,t in enumerate(al):S('feather',t-.09,.26,(-1)**z*.35,1+.05*(z%4))
S('hit',0,.5);S('rip',P[0][2],.35);S('hit',P[0][3],.55);S('rip',P[0][3]+.05,.35)
for z in range(8):S('key',P[1][2]+z*.08,.3)
S('hit',P[1][5],.6,0,.75);S('rip',P[1][5],.3);S('ping',P[2][1],.3);S('enter',P[2][2],.4,0,1,.5);S('sparkle',P[2][2]+.05,.32)
S('hit',P[3][0],.5);S('hit',P[3][1],.55,0,1.1);S('shutter',P[3][1],.35);S('shutter',P[3][2],.35,0,.8);S('key',P[3][3],.5,0,.6);S('hit',P[4][1],.4);S('enter',P[4][2],.35,0,1,.4)
for k in(0,2,5):S('hit',P[5][k],.45);S('pop',P[5][k]+.06,.3)
S('sparkle',P[5][4],.22);S('rip',P[5][7],.4);S('hit',P[5][7],.45,0,.8)
S('hit',P[6][2],.55);S('sparkle',P[6][2]+.05,.38);S('ping',P[6][4],.3,0,1.2);S('pop',P[6][4],.3);S('sparkle',P[7][2],.3)
S('rip',P[8][0]+.3,.4);S('enter',P[8][1],.35,0,1,.4);S('type',P[8][3],.25,0,1,.5);S('hit',P[8][4],.55);S('sparkle',P[8][4]+.1,.35);S('hit',P[8][5],.5);S('ping',P[8][5]+.4,.2,0,1.2);S('rip',E-.2,.25,0,1,.2)
mu,_=sf.read('music9.wav');mu=mu[:N];mt=pl.Meter(SR);mu*=10**((-21.8-mt.integrated_loudness(mu))/20)
en=fconv(np.abs(vo),np.ones(4800)/4800,'same');k=np.clip(en/.03,0,1);w=int(.25*SR);k=fconv(k,np.hanning(w)/np.hanning(w).sum(),'same');mu*=(1.2-.68*k)[:,None];fx*=(1-.3*k)[:,None]
m=vo[:,None]*1.45+mu+fx;m*=10**((-13.5-mt.integrated_loudness(m))/20)
# lookahead limiter at -1.5 dBFS
p=np.abs(m).max(1);C=10**(-1.7/20);gn=np.minimum(1,C/np.maximum(p,1e-9));from scipy.ndimage import minimum_filter1d,uniform_filter1d
gn=uniform_filter1d(minimum_filter1d(gn,481),241);m*=gn[:,None];m[-int(.03*SR):]*=np.linspace(1,0,int(.03*SR))[:,None]
sf.write('mix9.wav',m,SR,subtype='PCM_24');print('LUFS',round(mt.integrated_loudness(m),2),'peak dB',round(20*np.log10(abs(m).max()),2),'gain reduction dB',round(20*np.log10(gn.min()),1),'vo-vs-music dB',round(mt.integrated_loudness(vo[vo!=0])-mt.integrated_loudness(mu),1))
