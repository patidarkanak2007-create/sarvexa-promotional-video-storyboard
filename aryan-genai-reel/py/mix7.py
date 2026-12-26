from scipy.signal import fftconvolve as _fc
def fconv(a,b,mode='full'):return _fc(a,b,mode)
import numpy as np,json,soundfile as sf,pyloudnorm as pl,librosa
from scipy.signal import butter,sosfilt
SR=48000;D=json.load(open('w7/data.json'));E=D['end'];N=int(E*SR);V=json.load(open('vo7.json'))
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

P=D['P']
S('hit',0,.5);S('riser',0,.12)
for t in np.arange(.62,P[0][4],.62):S('ping',t,.13,0,.7,.25)
S('hit',P[0][4],.5);S('rip',P[0][4],.3);S('hit',P[0][5],.55,0,.8)
for z in range(9):S('paper',P[1][0]+z*(P[1][2]-P[1][0]+.4)/9,.12,(-1)**z*.4,1+.04*z)
for t in np.arange(P[1][0]+.15,P[1][3]-.1,.35):S('key',t,.22)
for k in(3,4):
    S('feather',P[1][k]-.08,.3)
    for z in range(5):S('pop2',P[1][k]+z*.06,.12,0,1+.07*z)
for z in range(5):S('pop2',P[2][0]+z*.11,.15,0,1+.06*z)
S('hit',P[2][2],.6,0,.75);S('rip',P[2][2],.25)
S('feather',P[3][0]-.2,.3);S('ping',P[3][0]+.2,.2);S('ping',P[3][2],.28,0,1.15);S('enter',P[3][3],.35,0,1,.5);S('sparkle',P[3][3]+.1,.25);S('hit',P[3][4],.3)
S('airrise',P[4][0],.25);S('hit',P[4][2],.55);S('hit',P[4][4],.6,0,.9);S('shutter',P[4][4],.35);S('shutter',P[4][5]+.12,.35,0,.8);S('key',P[4][5]+.2,.4,0,.6);S('hit',P[5][0],.4,0,.8)
S('airrise',P[5][1],.2);S('hit',P[5][2],.35);S('enter',P[5][3],.4,0,1,.5);S('sparkle',P[5][3]+.1,.25)
S('feather',P[6][0]-.2,.3);S('pop',P[6][2]-.2,.3);S('airrise',P[6][3],.35);S('rip',P[6][4]+.3,.3);S('hit',P[6][5],.55)
for z in range(3):S('pop2',P[6][5]+z*.09,.2,0,1+.1*z)
for n in(7,8,9,10):S('feather',P[n][0]-.15,.3);S('hit',P[n][0],.32)
for z in range(3):S('pop2',P[7][1]+z*.38,.22,-.4+.4*z,1+.1*z)
S('proj',P[8][1],.12);S('type',P[8][1]+.45,.18,0,1,.9);S('ping',P[8][2]+.3,.2,0,1.2)
for z in range(3):S('pop',P[9][0]+.45+z*.16,.18,0,1+.08*z)
S('hit',P[9][2],.6,0,.75);S('rip',P[9][2]+.35,.3)
for z in range(3):S('key',P[10][1]+z*.14,.35,0,.6);S('ping',P[10][2]+z*.16,.16,0,1+.12*z)
S('feather',P[11][0]-.2,.3);S('hit',P[11][2],.5);S('sparkle',P[11][2]+.05,.35);S('feather',P[11][3]-.05,.3);S('ping',P[11][5],.25)
S('feather',P[12][0]-.12,.25);S('hit',P[12][2],.35);S('hit',P[12][3],.35);S('type',P[13][0],.22,0,1,max(.5,P[14][0]-P[13][0]-.5));S('sparkle',P[14][0]-.4,.28)
S('feather',P[14][0]-.2,.3);S('hit',P[14][2],.45);S('feather',P[14][3]-.05,.3);S('type',P[14][4],.25,0,1,.55);S('pop',P[14][4]+.78,.35);S('ping',P[14][4]+.95,.2,0,1.2)
S('enter',P[15][0],.35,0,1,.5);S('sparkle',P[15][0]+.1,.28);S('hit',P[15][1],.5);S('airrise',E-.95,.35);S('rip',E-.36,.3,0,1,.3)
mu,_=sf.read('music7.wav');mu=mu[:N];mt=pl.Meter(SR);mu*=10**((-23.5-mt.integrated_loudness(mu))/20)
en=fconv(np.abs(vo),np.ones(4800)/4800,'same');k=np.clip(en/.03,0,1);w=int(.25*SR);k=fconv(k,np.hanning(w)/np.hanning(w).sum(),'same');mu*=(1.25-.72*k)[:,None];fx*=(1-.3*k)[:,None]
m=vo[:,None]*1.45+mu+fx;m*=10**((-14-mt.integrated_loudness(m))/20)
# lookahead limiter at -1.5 dBFS
p=np.abs(m).max(1);C=10**(-1.7/20);gn=np.minimum(1,C/np.maximum(p,1e-9));from scipy.ndimage import minimum_filter1d,uniform_filter1d
gn=uniform_filter1d(minimum_filter1d(gn,481),241);m*=gn[:,None];m[-int(.03*SR):]*=np.linspace(1,0,int(.03*SR))[:,None]
sf.write('mix7.wav',m,SR,subtype='PCM_24');print('LUFS',round(mt.integrated_loudness(m),2),'peak dB',round(20*np.log10(abs(m).max()),2),'gain reduction dB',round(20*np.log10(gn.min()),1),'vo-vs-music dB',round(mt.integrated_loudness(vo[vo!=0])-mt.integrated_loudness(mu),1))
