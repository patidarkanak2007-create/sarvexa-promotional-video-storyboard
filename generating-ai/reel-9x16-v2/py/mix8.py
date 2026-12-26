from scipy.signal import fftconvolve as _fc
def fconv(a,b,mode='full'):return _fc(a,b,mode)
import numpy as np,json,soundfile as sf,pyloudnorm as pl,librosa
from scipy.signal import butter,sosfilt
SR=48000;D=json.load(open('w8/data.json'));T=D['T'];q=D['q'];E=D['end'];N=int(E*SR);V=json.load(open('vo8.json'))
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

A=T
S('airrise',.2,.2,.3);S('hit',T[1]+.02,.42);S('feather',T[1]-.1,.25);S('shutter',q['ready'],.3);S('pop',q['ready'],.3)
S('hit',T[2],.3);S('feather',q['sw']-.05,.25);S('enter',q['on'],.42,0,1,.4);S('sparkle',q['on']+.12,.34);S('airrise',q['on']+.05,.2)
S('feather',T[3]-.15,.35);S('sparkle',T[3]+.1,.24);S('feather',q['course'],.24)
S('hit',q['proj'],.45);S('feather',q['proj']+.1,.3);S('shutter',q['proj']+22/24,.35);S('shutter',q['proj']+41/24,.35);S('hit',q['proj']+1.15,.35);S('sparkle',q['proj']+1.2,.25);S('type',q['proj']+.1,.12,0,1,.9)
S('hit',T[6],.3)
for z in range(6):S('pop2',q['cls']+z*.08,.18,-.2,1+.07*z)
S('feather',q['onl'],.25,.3);S('pop',q['onl']+.2,.2,.2)
S('hit',q['sup'],.42);S('airrise',q['sup'],.2);S('sparkle',q['sup']+.7,.28);S('hit',q['sup2'],.35);S('pop',q['sup']+1.5,.35)
S('feather',T[8]-.1,.3);S('feather',q['card']-.15,.35);S('hit',q['card'],.4);S('sparkle',q['card']+.6,.3)
for z in range(10):S('pop2',q['card']+1.1+z*.06,.13,-.4+z*.08,1+.03*z)
S('ping',q['card']+1.9,.14)
mu,_=sf.read('music8.wav');mu=mu[:N];mt=pl.Meter(SR);mu*=10**((-23.5-mt.integrated_loudness(mu))/20)
en=fconv(np.abs(vo),np.ones(4800)/4800,'same');k=np.clip(en/.03,0,1);w=int(.25*SR);k=fconv(k,np.hanning(w)/np.hanning(w).sum(),'same');mu*=(1.25-.72*k)[:,None];fx*=(1-.3*k)[:,None]
m=vo[:,None]*1.45+mu+fx;m*=10**((-14-mt.integrated_loudness(m))/20)
# lookahead limiter at -1.5 dBFS
p=np.abs(m).max(1);C=10**(-1.7/20);gn=np.minimum(1,C/np.maximum(p,1e-9));from scipy.ndimage import minimum_filter1d,uniform_filter1d
gn=uniform_filter1d(minimum_filter1d(gn,481),241);m*=gn[:,None];m[-int(.4*SR):]*=np.linspace(1,0,int(.4*SR))[:,None]
sf.write('mix8.wav',m,SR,subtype='PCM_24');print('LUFS',round(mt.integrated_loudness(m),2),'peak dB',round(20*np.log10(abs(m).max()),2),'gain reduction dB',round(20*np.log10(gn.min()),1),'vo-vs-music dB',round(mt.integrated_loudness(vo[vo!=0])-mt.integrated_loudness(mu),1))
