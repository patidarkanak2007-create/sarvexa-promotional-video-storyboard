import numpy as np,subprocess,soundfile as sf
R=48000;D=38.75;N=int(D*R)
def L(f,*x):return np.frombuffer(subprocess.run(['ffmpeg','-v','error',*x,'-i',f,'-ar',str(R),'-ac','2','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
C=[0,6.0,8.5,11.2,12.2,13.5,16.6,19.4,21.1,22.4,24.0,30.5,32.9,38.75]
m=L('aud/m130.mp3')
# drop = biggest sustained level jump 8..24 s
e=np.sqrt((m[:R*30].mean(1).reshape(-1,R//50)**2).mean(1));w=50
j=[e[i:i+w].mean()-e[i-w:i].mean() for i in range(400,1200)];d=(400+int(np.argmax(j)))/50;print('drop',d)
s=int((d-C[1])*R);mu=m[s:s+N]
t=np.arange(N)/R
g=np.interp(t,[0,.6,5.4,5.85,5.99,6.0,24.0,24.4,30.0,30.5,32.9,36.2,38.7],[0,.8,.85,.35,.2,1,1,1.35,1.35,1,1,.8,0]);mu=mu*g[:,None]*.24
vo=np.zeros((N,2),np.float32);VT=[('s1',3.5),('L2a',8.7),('L3a',13.7),('L4b',19.7),('L5b',30.05)]
for f,a in VT:
    v=L(f'vo/{f}.wav','-ss','0');v=v/np.sqrt((v[np.abs(v).max(1)>.02]**2).mean())*.15;i=int(a*R);n=min(len(v),N-i);vo[i:i+n]+=v[:n];print(f,a,round(a+len(v)/R,2))
sf.write('vo/raw.wav',vo,R)
vo=L('vo/raw.wav')
subprocess.run(['ffmpeg','-v','error','-y','-i','vo/raw.wav','-af','highpass=f=75,equalizer=f=220:t=q:w=1:g=-1.5,equalizer=f=3600:t=q:w=1.2:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=6:release=110:makeup=1.5,aecho=0.9:0.5:23|41:0.05|0.03','vo/pol.wav'],check=True)
vo=L('vo/pol.wav')[:N];vo=np.pad(vo,((0,N-len(vo)),(0,0)))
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
put(.15,boom(1.2,60,40),.25);put(2.75,boom(),.55);whoosh(2.75,1492,.4)
put(4.4,riser(1.6),.5);put(6.0,boom(2.2),.75)
for n,c in enumerate(C[2:12]):whoosh(c,W[n%3],.33 if n%2 else .4)
whoosh(26.9,1490,.4);put(24.0,boom(1.8),.5);ck=s_(2568);rg=np.random.default_rng(4)
q=11.25
while q<13.3:put(q,ck,.10+.10*rg.random());q+=rg.uniform(.07,.17)
for k in range(15):put(C[11]+.7+k/17,ck,.2)
put(C[11]+1.72,s_(3005),.6);put(21.75,s_(3005),.4);put(23.3,s_(3109),.35)
put(31.9,riser(1.0),.35);put(32.9,boom(2.6),.8);put(32.95,s_(3109),.45);put(34.25,s_(3005),.5)
# duck music under voice
env=np.abs(vo).max(1);k=int(.05*R);env=np.convolve(env,np.ones(k)/k,'same')[::480];on=(env>.015).astype(float);on=np.convolve(on,np.ones(25)/25,'same');du=1-.76*np.interp(np.arange(N)/480,np.arange(len(on)),np.clip(on*1.6,0,1))
o=mu*du[:,None]+vo*1.15+fx*.36
print('VO/music dB',20*np.log10(np.sqrt((vo[np.abs(vo).max(1)>.02]**2).mean())/np.sqrt(((mu*du[:,None])[on.repeat(480)[:N]>.9]**2).mean())))
sf.write('out/raw.wav',np.clip(o,-1.4,1.4)/1.5,R)
subprocess.run(['ffmpeg','-v','error','-y','-i','out/raw.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000','out/mix.wav'],check=True)
