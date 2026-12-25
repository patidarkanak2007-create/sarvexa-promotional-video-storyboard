import numpy as np,subprocess,json
SR=48000;D=62.28;N=int(D*SR)
def load(f,af=None):
    a=['ffmpeg','-v','error','-i',f]+(['-af',af] if af else [])+['-ac','2','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(a,capture_output=True,check=True).stdout,'f4').reshape(-1,2).copy()
def rms(x):return np.sqrt((x**2).mean())
def add(b,x,t,g=1):
    i=int(t*SR);x=x[:max(0,N-i)];b[i:i+len(x)]+=x*g
vo=np.zeros((N,2),'f4')
for i,t in enumerate([3.5,7.9,12.4,17.9,22.3,26.4,35.5,45.2]):
    x=load(f'vo/f/{i+1}.wav','highpass=f=80,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3800:t=q:w=1:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=5:release=90:makeup=2')
    loud=x[np.abs(x).max(1)>.03];x*=.13/rms(loud);x[-960:]*=np.linspace(1,0,960)[:,None];add(vo,x,t)
fx=np.zeros((N,2),'f4')
def s(n,t,db,trim=None,start=0,fade=.15,peakat=None):
    x=load(f'sfx/{n}.mp3');x=x[int(start*SR):]
    if trim:x=x[:int(trim*SR)];k=min(len(x),int(fade*SR));x[-k:]*=np.linspace(1,0,k)[:,None]
    x=x/max(1e-4,np.abs(x).max())
    if peakat is not None:t=peakat-np.abs(x).max(1).argmax()/SR
    if t<0:x=x[int(-t*SR):];t=0
    add(fx,x,t,10**(db/20))
s(2520,0,-24,1.8);                         # terminal bed under the tap
s(1113,1.06,-9);s(2976,1.12,-19,.7)         # tap, soft alert
s(1489,0,-15,peakat=1.8);s(1143,0,-6,3.2,peakat=1.86)
s(1492,0,-13,peakat=3.4);s(2350,3.4,-20,2)
s(2594,5.3,-22,.4);s(2868,5.32,-19,.6);s(2589 if 0 else 2867,6.45,-15)
s(1490,0,-13,peakat=7.8);s(3120,9.0,-19,1);s(3124,9.2,-20,.8);s(3124,9.45,-20,.8);s(1492,0,-17,peakat=10.15);s(2867,10.95,-18)
s(1490,0,-13,peakat=12.3);s(3124,12.62,-20,.8)
for i in range(3):s(2580 if 0 else 1113,12.9+i*.28,-18)
s(2385,14.34,-10,.7);s(1530,14.5,-13,.5);s(1530,14.62,-14,.5);s(2380,14.96,-10,.5)
for i in range(6):s(2182 if 0 else 1113,15.14+i*.06,-19)
s(498,15.32,-9,1);s(2380,15.66,-10,.5);s(1530,15.98,-13,.5);s(2384,16.3,-13,.5)
for i in range(3):s(1530,16.42+i*.24,-17,.2)
s(1489,0,-14,peakat=17.72);s(2354,17.8,-10);s(2976,18.55,-17,.5);s(2356,18.62,-12);s(2356,19.32,-13)
s(1492,0,-13,peakat=20.56);s(2858,21.38,-11,.6)
s(1490,0,-13,peakat=22.12);s(1489,0,-17,peakat=24.1)
s(1490,0,-13,peakat=26.3);s(1530,26.55,-14,.6);s(2350,26.9,-20,2);s(1492,0,-19,peakat=27.95);s(2867,29.7,-22)
s(1490,0,-15,peakat=35.9);s(1489,0,-14,peakat=39.88);s(498,39.92,-10,1.4);s(2900,0,-16,2.5,peakat=40.75)
s(1490,0,-15,peakat=45.15)
for i in range(3):s(2354 if 0 else 1113,45.6+i*.4,-15)
s(1492,0,-17,peakat=49.6)
s(1490,0,-13,peakat=52.6);s(498,52.98,-10,1.2)
for i in range(3):s(1113,53.9+i*.42,-15)
s(1489,0,-14,peakat=56.3);s(2350,56.5,-13,2);s(2900,0,-9,2.5,peakat=57.35);s(498,57.65,-9,1.4)
for i in range(2):s(1113,58.1+i*.2,-17)
Q=[(0,80),(195,307),(553,658),(658,833),(945,1065),(1408,1557)]
vo[int(41.62*SR):int(45*SR)]=0
def cut(x):
    o=[]
    for a,b in Q:
        y=x[a*1920:b*1920].copy();k=480;y[:k]*=np.linspace(0,1,k)[:,None];y[-k:]*=np.linspace(1,0,k)[:,None];o.append(y)
    return np.concatenate(o)
vo=cut(vo);fx=cut(fx);N=len(vo)
OFF=json.load(open('off.json'));m=load('mu/464.mp3')[int(OFF*SR):][:N];h=np.array([rms(m[max(0,int((k-1.5)*SR)):int((k+1.5)*SR)]) for k in range(64)]);lv=(rms(m)/np.maximum(h,1e-3))**.7;m*=np.interp(np.arange(len(m))/SR,np.arange(64),lv)[:,None];m*=.105/rms(m)
e=np.convolve(np.abs(vo).max(1)[::480]>.015,np.ones(24)/24,'same');e=np.clip(np.convolve(e*3,np.ones(18)/18,'same'),0,1)
g=1-.72*np.interp(np.arange(N),np.arange(len(e))*480,e);g[:int(.3*SR)]*=np.linspace(0,1,int(.3*SR));g[-int(1.6*SR):]*=np.linspace(1,0,int(1.6*SR))**1.5
mix=vo*1.25+fx*.62+m*g[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','volume=2.8dB,alimiter=limit=0.86:attack=4:release=80:level=false','-t','29.64','mix30.wav'],input=mix.astype('f4').tobytes(),check=True)
for n,x in(('vo',vo*1.25),('mu',m*g[:,None]),('fx',fx*.62)):print(n,[round(20*np.log10(rms(x[int(a*SR):int((a+3)*SR)])+1e-6)) for a in range(0,28,4)])

act=np.abs(np.convolve(np.abs(vo).max(1),np.ones(4800)/4800,'same'))>.02
for a in range(0,24,6):
    q=act[a*SR:(a+6)*SR]
    if q.any():V=(vo*1.25)[a*SR:(a+6)*SR][q];Mu=(m*g[:,None])[a*SR:(a+6)*SR][q];print(a,'voice minus music dB',round(20*np.log10(rms(V)/rms(Mu)),1))
