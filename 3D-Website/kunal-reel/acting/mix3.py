import re,numpy as np,subprocess,soundfile as sf,json
src=open('mix4.py').read();R=48000;C=json.load(open('rk/cut.json'));N=C['N']*R//25;D=N/R;t=np.arange(N)/R
exec(src[src.index('def L('):src.index('\nimport json')]);fx=np.zeros((N,2),np.float32);exec(src[src.index('def put('):src.index('put(.05,boom')])
S={s['k']:s for s in C['S']};W=lambda k,j:S[k]['w'][j][1];T=lambda k:S[k]['t0']
m=L('aud/m130.mp3');q=60/122;lo=int(15.2*R);mono=m.mean(1);e=np.convolve(np.abs(mono),np.ones(2400)/2400,'same');k=max(range(lo,int(16.6*R),480),key=lambda i:e[i:i+R//2].mean()-e[i-R//2:i].mean());print('drop',k/R)
s=k-int(T('s3')*R);mu=m[s:s+N].copy();x=int(.5*R);w=np.linspace(0,1,x)[:,None];mu[-x:]=mu[-x:]*np.cos(w*np.pi/2)+m[s-x:s]*np.sin(w*np.pi/2)
mu=mu/np.sqrt((mu[int(T('s3')*R):]**2).mean())*.026
v=L('rk/vo/all.wav')[:N]
whoosh(W('s1',8),1490,.4);put(W('s1',9),s_(3005),.35);put(W('s1',10),boom(.6,120,50),.4);put(W('s2',1),s_(3005),.35);whoosh(W('s2',2),1489,.4)
put(max(0,T('s3')-1.0),riser(1.0),.35);put(T('s3'),boom(2.0),.7);whoosh(T('s3')+.1,1492,.5)
whoosh(T('s4'),1490,.35);put(W('s4',3),s_(3005),.45);put(W('s4',5),boom(.7,130,50),.55);put(W('s4',9),s_(3005),.4);put(W('s4',11),boom(1.2,80,38),.5);put(W('s4',11)+.05,s_(3124),.5)
for k in('s5','s6','s8','s7'):whoosh(T(k),1489,.32)
for a in(('s5',5),('s5',6),('s5',8),('s6',3),('s6',5),('s6',7)):put(W(*a),s_(3005),.35)
put(W('s8',8),boom(.7,120,50),.45);put(W('s7',9),s_(3109),.35);put(W('s7',9),boom(.6,120,50),.35);whoosh(T('s9'),1492,.35)
for a in(('s2',4),('s3',2),('s3',4),('s3',7),('s8',3)):whoosh(W(*a),1489,.28)
a=np.abs(v).max(1);e=np.convolve(a,np.ones(4800)/4800,'same');mu*=(1-.45*np.clip(e/.06,0,1))[:,None];i=e>.02
print('voice over music dB',round(20*np.log10(np.sqrt((v[i]**2).mean())/np.sqrt((mu[i]**2).mean())),1))
sf.write('rk/raw.wav',v+mu+fx,R);
def lu(f):return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
from scipy.ndimage import minimum_filter1d,uniform_filter1d
z=v+mu+fx;g=0.
for _ in range(4):
    y=z*10**(g/20);pk=np.abs(y).max(1);r=np.minimum(1,.8/np.maximum(pk,1e-6));r=uniform_filter1d(minimum_filter1d(r,481),241);y=y*r[:,None];sf.write('rk/mix.wav',y,R);l=lu('rk/mix.wav');g+=-14-l
print('LUFS',l,'peak',20*np.log10(np.abs(y).max()),'len',len(y)/R,'seam',np.abs(y[0]-y[-1]).max())
