import numpy as np,json,soundfile as sf,pyloudnorm as pl,librosa
from scipy.signal import butter,sosfilt
SR=48000;D=json.load(open('w2/data.json'));T=D['T'];E=T['h'];N=int(E*SR);V=json.load(open('vo2.json'))
a,b,c,d,e,f,g=(T[k] for k in'abcdefg')
def load(p):
    x,s=sf.read(p,always_2d=True);x=x.mean(1);return librosa.resample(x,orig_sr=s,target_sr=SR) if s!=SR else x
vo=np.zeros(N)
for v in V:
    x=load(v['f']);x=sosfilt(butter(2,85,'high',fs=SR,output='sos'),x)
    x=x+.22*sosfilt(butter(1,3500,'high',fs=SR,output='sos'),x);x*=10**((-19-pl.Meter(SR).integrated_loudness(x))/20)
    r=np.sqrt(np.convolve(x*x,np.ones(960)/960,'same'))+1e-6;x*=np.minimum(1,(r/.16)**-.35);i=int(v['s']*SR);vo[i:i+len(x)]+=x[:N-i]
fx=np.zeros((N,2))
def S(n,t,vol,pan=0,rate=1,cut=None):
    x=load(f'sfx/{n}.wav');x=x/abs(x).max()
    if cut:x=x[:int(cut*SR)]*np.linspace(1,0,int(cut*SR))[:len(x)]**.5
    if rate!=1:x=librosa.resample(x,orig_sr=int(SR*rate),target_sr=SR)
    i=int(max(0,t)*SR);x=x[:max(0,N-i)];fx[i:i+len(x),0]+=x*vol*(1-max(0,pan));fx[i:i+len(x),1]+=x*vol*(1+min(0,pan))
S('type',.0,.20,cut=1.5);S('feather',a-.3,.28);S('type',a+.55,.15,-.2,cut=1.65);S('enter',a+2.28,.24,cut=.5);S('sparkle',a+2.55,.30);S('riser',b-1.7,.2,cut=1.75);S('hit',b-.05,.38)
S('feather',b+.5,.2,.4);S('airrise',b+.3,.14,-.3);S('dissolve',c-.3,.3);W=d-c
for q in(.55,W*.5,W*.75):S('sparkle',c+q-.1,.2,[0,.3,-.3][int(q*3)%3]);S('feather',c+q,.16)
S('dissolve',d-.3,.3);S('proj',d+.7,.12);W=e-d;S('feather',d+.65,.25)
for q in(W*.47,W*.75):S('shutter',d+q-.03,.26);S('feather',d+q-.1,.18)
S('feather',e-.25,.28)
for k,q in enumerate((0,D['b2'],D['b3'])):
    S('paper',e+q-.02,.24,[-.3,.3,0][k])
    for j in range(4):S('pop2',e+q+[.42,.5,.3][k]+j*[.16,.08,.12][k],.12,(-1)**j*.3,1+.05*j)
S('rip',e+D['b2']-.1,.2);S('rip',e+D['b3']-.1,.2);S('dissolve',f-.3,.26);q=T['f2'];S('feather',q-.2,.24);S('pop',q+.55,.26,.3);S('ping',q+1.2,.22,.4)
i,j,k,l,mm,n=(T[z] for z in('i','j','k','l','m','n'));cw,jw=D['cw'],D['jw']
S('riser',i-1.7,.16,cut=1.75);S('hit',i-.03,.24);S('paper',i+.15,.2);S('sparkle',i+.6,.2,.3);S('airrise',i+.6,.12);S('feather',cw-.05,.18,-.3);S('sparkle',cw+.45,.26,.3)
S('dissolve',j-.3,.26);S('riser',jw-1.6,.14,cut=1.65);S('hit',jw+.55,.34);S('sparkle',jw+.8,.22)
S('dissolve',k-.3,.24)
for z in range(3):S('pop',k+.45+z*.45,.17,-.3,1+.06*z)
S('dissolve',l-.3,.24);S('feather',l+.2,.16);S('hit',mm-.03,.26);S('paper',mm+.05,.2);S('sparkle',mm+.6,.24);S('feather',n-.2,.24);S('hit',n+.05,.26)
for z in range(3):S('pop2',n+.5+z*.4,.12,[-.4,0,.4][z])
S('hit',g-.03,.42);S('sparkle',g+.95,.34);S('cathedral',g+.95,.13);S('feather',g+1.0,.24);S('pop',g+1.7,.22);S('ping',g+2.1,.1,.4)
mu,_=sf.read('music2.wav');mu=mu[:N];mt=pl.Meter(SR);mu*=10**((-24-mt.integrated_loudness(mu))/20)
en=np.convolve(np.abs(vo),np.ones(4800)/4800,'same');k=np.clip(en/.03,0,1);w=int(.25*SR);k=np.convolve(k,np.hanning(w)/np.hanning(w).sum(),'same');mu*=(1.25-.72*k)[:,None];fx*=(1-.3*k)[:,None]
m=vo[:,None]*1.45+mu+fx;m*=10**((-14-mt.integrated_loudness(m))/20)
# lookahead limiter at -1.5 dBFS
p=np.abs(m).max(1);C=10**(-1.7/20);gn=np.minimum(1,C/np.maximum(p,1e-9));from scipy.ndimage import minimum_filter1d,uniform_filter1d
gn=uniform_filter1d(minimum_filter1d(gn,481),241);m*=gn[:,None];m[-int(.4*SR):]*=np.linspace(1,0,int(.4*SR))[:,None]
sf.write('mix2.wav',m,SR,subtype='PCM_24');print('LUFS',round(mt.integrated_loudness(m),2),'peak dB',round(20*np.log10(abs(m).max()),2),'gain reduction dB',round(20*np.log10(gn.min()),1),'vo-vs-music dB',round(mt.integrated_loudness(vo[vo!=0])-mt.integrated_loudness(mu),1))
