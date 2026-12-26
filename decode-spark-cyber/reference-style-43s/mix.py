import json,re
T=json.load(open('v10/tl.json'));VO=json.load(open('v10/vo.json'));D0=T['end']
s=open('mix.py').read();i=s.index("vo=np.zeros");j=s.index("s(2520");s0=s[:i].replace("D=30.0",f"D={D0}")
fxdef=s[s.index("fx=np.zeros"):j];exec(s0)
vo=np.zeros((N,2),'f4')
# light processing only, so the voice keeps its natural breath and dynamics
def v(f,k,a,b,t,g=1):
    x=load(f,f'highpass=f=75,equalizer=f=280:t=q:w=1:g=-1.5,equalizer=f=4200:t=q:w=1:g=2,acompressor=threshold=-18dB:ratio=2.5:attack=8:release=120:makeup=1.5,atempo={k}');a/=k;b/=k
    r=rms(x[np.abs(x).max(1)>.03]);x=x[int(a*SR):int(b*SR)]*.135*g/r;q=720;x[:q]*=np.linspace(0,1,q)[:,None];x[-q:]*=np.linspace(1,0,q)[:,None];add(vo,x,t)
for q in VO:v(*q)
exec(fxdef)
def hitp(t,d=-4):s(1143,0,d,3,peakat=t+.06)
def wh(t,d=-13):s(1490,0,d,peakat=t)
hitp(.02,-2);s(1490,0,-12,peakat=T['hk']);s(1530,T['hk']+.35,-12,.7);hitp(T['sk'],-6);s(1489,0,-13,peakat=T['s2']-.03);hitp(T['s2'],-3);wh(T['cs'],-12);s(2350,T['nb'],-10,2);s(2354,T['nb']+.1,-9)
wh(T['s3'],-13)
for x in T['k']:s(2354,x,-8)
wh(T['s4'],-13)
for k in range(12):s(1113,T['s4']+.5+k*.09,-20)
s(2354,T['lab'],-10);wh(T['lp'],-12)
for k in range(3):s(2354,T['lp']+.4+k*.16,-11)
wh(T['s5'],-13);s(2350,T['ct'],-11,2);hitp(T['job'],-6)
hitp(T['s6'],-9);wh(T['k0'],-13);s(498,T['k7'],-9,1.2);s(1530,T['st'],-9,.5);hitp(T['of']+.05,-1);s(2380,T['of']+.08,-8,.6);s(2350,T['of']+.2,-12,2);s(1530,T['of']+.35,-12,.6)
hitp(T['s7'],-8);hitp(T['nh'],-6);wh(T['s8'],-13);hitp(T['ap'],-2);s(1492,0,-13,peakat=T['cm'])
for k in range(5):s(1113,T['cy']-.15+k*.08,-14)
s(2356,T['cy']+.4,-8);hitp(T['web'],-4);s(2354,T['web']+.45,-9)
def track(f,o,a,b,lvl,fi,fo):
    x=load(f)[int(o*SR):][:int((b-a)*SR)].copy();e=np.sqrt(np.convolve((x**2).mean(1)[::480],np.ones(300)/300,'same'))+1e-5;x*=np.interp(np.arange(len(x)),np.arange(len(e))*480,e**-.7)[:,None];x*=lvl/rms(x)
    n=int(fi*SR);x[:n]*=np.linspace(0,1,n)[:,None];n=int(fo*SR);x[-n:]*=np.linspace(1,0,n)[:,None];y=np.zeros((N,2),'f4');k=int(a*SR);y[k:k+len(x)]=x[:N-k];return y
from scipy.signal import butter,sosfiltfilt
BT=.48;n0=int(np.ceil(T['s2']/BT));o=.153+n0*BT-T['s2']           # a beat lands exactly on the reveal
full=track('mu/134.mp3',o,0,D0,.125,.02,1.2);low=sosfiltfilt(butter(3,420,'low',fs=SR,output='sos'),full,axis=0)*1.25
c=np.interp(np.arange(N)/SR,[0,T['s2']-.02,T['s2'],T['s6'],T['s6']+.05,T['of']-.02,T['of'],T['s7']-.02,T['s7'],T['ap']-.02,T['ap'],D0],[.5,.6,1,1,.3,.5,1,1,.12,.3,1,1])[:,None]
m=full*c+low*(1-c)
e=np.convolve(np.abs(vo).max(1)[::480]>.015,np.ones(24)/24,'same');e=np.clip(np.convolve(e*3,np.ones(18)/18,'same'),0,1)
g=1-.62*np.interp(np.arange(N),np.arange(len(e))*480,e)
def dip(a,b,k):
    i,j=int(a*SR),int(b*SR);r=int(.03*SR);w=np.ones(N);w[i:j]=k;return np.convolve(w,np.ones(r)/r,'same')
for a in(T['s2'],T['of'],T['ap']):g*=dip(a-.15,a-.01,.08)
mg=m*g[:,None];mix=vo*1.25+fx*.62+mg
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','volume=2.4dB,alimiter=limit=0.86:attack=4:release=80:level=false','-t',str(D0),'v10/mix.wav'],input=mix.astype('f4').tobytes(),check=True)
act=np.abs(np.convolve(np.abs(vo).max(1),np.ones(4800)/4800,'same'))>.02
print('voice over music dB',[round(float(20*np.log10(rms((vo*1.25)[a*SR:(a+5)*SR][act[a*SR:(a+5)*SR]])/rms(mg[a*SR:(a+5)*SR][act[a*SR:(a+5)*SR]]))),1) for a in range(0,int(D0)-4,5)])

e=[float(np.sqrt((vo[int(i/25*SR):int((i+1)/25*SR)]**2).mean()+1e-12)) for i in range(int(D0*25)+2)];q=np.percentile([x for x in e if x>.01],90);json.dump([round(max(0,x/q-.12),3) for x in e],open('v10/env.json','w'))
