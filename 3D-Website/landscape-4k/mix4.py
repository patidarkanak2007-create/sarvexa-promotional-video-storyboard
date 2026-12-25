import numpy as np,subprocess,soundfile as sf
R=48000;D=65.15;N=int(D*R)
def L(f,*x):return np.frombuffer(subprocess.run(['ffmpeg','-v','error',*x,'-i',f,'-ar',str(R),'-ac','2','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
import json,re
TL=json.loads(re.search(r'TL=(\[\[.*?\]\]);',open('web/time.js').read())[1].replace("'",'"'));E={n:e for n,e in TL};ST={TL[i][0]:(TL[i-1][1] if i else 0) for i in range(len(TL))}
m=L('aud/m130.mp3')
# drop = biggest sustained level jump 8..24 s
e=np.sqrt((m[:R*30].mean(1).reshape(-1,R//50)**2).mean(1));w=50
j=[e[i:i+w].mean()-e[i-w:i].mean() for i in range(400,1200)];d=(400+int(np.argmax(j)))/50;print('drop',d)
s=int((d-ST['burst'])*R);mu=m[s:s+N]
t=np.arange(N)/R
g=np.interp(t,[0,.6,3.6,3.8,3.95,ST['live'],ST['live']+.4,E['live']-.5,E['live'],ST['cert']-.3,ST['cert'],ST['job'],ST['job']+.2,ST['cert3'],ST['sum'],ST['end']+3,63.4,65.1],[0,1,1,.4,1.1,1.1,1.3,1.3,1.1,1.1,.85,.85,1.1,1.1,1.3,1.1,.8,0]);mu=mu*g[:,None]*.24
vo=np.zeros((N,2),np.float32);VT=[('v1a',.55),('v2x',ST['dev']+.1),('v3a',ST['devices']+.05),('v4a',ST['pay']+.1),('c1a',ST['cert']+.25),('j1a',ST['resume']+.1),('j2a',ST['future']+.15),('v5a',ST['end']+.35)]
for f,a in VT:
    v=L(f'vf/{f}.wav','-ss','0');v=v/np.sqrt((v[np.abs(v).max(1)>.02]**2).mean())*.15;i=int(a*R);n=min(len(v),N-i);vo[i:i+n]+=v[:n];print(f,a,round(a+len(v)/R,2))
sf.write('vf/mixraw.wav',vo,R)
vo=L('vf/mixraw.wav')
subprocess.run(['ffmpeg','-v','error','-y','-i','vf/mixraw.wav','-af','highpass=f=95,equalizer=f=300:t=q:w=1:g=-1.2,equalizer=f=3800:t=q:w=1.2:g=1.8,acompressor=threshold=-20dB:ratio=3:attack=6:release=110:makeup=1.5,aecho=0.9:0.5:23|41:0.05|0.03','vf/pol.wav'],check=True)
vo=L('vf/pol.wav')[:N];vo=np.pad(vo,((0,N-len(vo)),(0,0)))
fx=np.zeros((N,2),np.float32)
def put(a,x,v):
    i=int(a*R)
    if i<0:x=x[-i:];i=0
    n=min(len(x),N-i);fx[i:i+n]+=x[:n]*v
def s_(i):
    x=L(f'aud/s{i}.mp3');k=np.argmax(np.abs(x).max(1)>.02);return x[k:]
def boom(l=1.6,f0=95,f1=36):
    q=np.arange(int(l*R))/R;f=f1+(f0-f1)*np.exp(-q*16);x=np.sin(2*np.pi*np.cumsum(f)/R)*np.exp(-q*2.9);x[:200]*=np.linspace(0,1,200);return np.stack([x,x],1)
def riser(l):
    q=np.linspace(0,1,int(l*R));n=np.random.default_rng(1).normal(size=len(q));F=np.fft.rfft(n);fr=np.fft.rfftfreq(len(n),1/R);n=np.fft.irfft(F*(fr>900)*(fr<9000),len(n));x=n*q**3*.25+np.sin(2*np.pi*np.cumsum(180+700*q**2)/R)*q**3*.12;return np.stack([x,np.roll(x,300)],1)
W=[1492,1490,1489]
wh={k:s_(k) for k in W}
def whoosh(c,k,v):
    x=wh[k];p=np.argmax(np.convolve(np.abs(x).max(1),np.ones(960)/960,'same'));put(c-p/R,x,v)
put(.05,boom(1.4,60,38),.35);whoosh(2.75,1492,.5)
put(ST['burst']-1.0,riser(1.0),.35);put(ST['burst']+.15,boom(2.0),.6);whoosh(ST['burst']+.75,1490,.4);put(ST['burst']+2.6,s_(3109),.35)
for k in (3.0,3.2):put(k,s_(3005),.35)
for n,c in enumerate(['dev','devices','wall','pay','live','train','course','resume','future']):whoosh(ST[c],W[n%3],.28)
whoosh(ST['live']+2.42,1490,.3);put(ST['pay']+1.6,s_(3005),.4);put(ST['cert']-.8,riser(.8),.3);put(ST['cert'],boom(2.2,80,38),.5);put(ST['cert2']+.2,s_(3109),.45)
put(ST['job']-.7,riser(.7),.3);put(ST['job'],boom(2.4),.75);put(ST['job']+.75,s_(3109),.35)
for i in range(3):put(ST['future']+.5+i*.35,s_(3005),.28)
put(ST['cert3']+.15,s_(3109),.35);put(ST['sum'],boom(2.4),.7);put(ST['end'],boom(2.2,80,38),.5);whoosh(ST['end']+.3,1492,.3)
for i in range(3):put(ST['end']+.8+i*.2,s_(3005),.25)
# duck music under voice
env=np.abs(vo).max(1);k=int(.05*R);env=np.convolve(env,np.ones(k)/k,'same')[::480];on=(env>.015).astype(float);on=np.convolve(on,np.ones(25)/25,'same');du=1-.76*np.interp(np.arange(N)/480,np.arange(len(on)),np.clip(on*1.6,0,1))
o=mu*du[:,None]+vo*1.15+fx*.36
print('VO/music dB',20*np.log10(np.sqrt((vo[np.abs(vo).max(1)>.02]**2).mean())/np.sqrt(((mu*du[:,None])[on.repeat(480)[:N]>.9]**2).mean())))
sf.write('out/raw4.wav',np.clip(o,-1.4,1.4)/1.5,R)
subprocess.run(['ffmpeg','-v','error','-y','-i','out/raw4.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000','out/mix4.wav'],check=True)
