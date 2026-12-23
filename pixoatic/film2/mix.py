# film 2 sound, run from pixoatic/: python3 film2/mix.py  -> film2/mix.wav  (voice + looped music at 120 bpm + effects on every landing)
import subprocess,json,wave,numpy as np
from scipy.signal import butter,sosfiltfilt
SR=48000;s=open('film2/time.js').read();T=json.loads(s[s.index('{'):]);S=T['S'];D=S[-1];N=int((D+2)*SR);bt=.5
def load(p,ch=1,a=[]):return np.frombuffer(subprocess.run(['ffmpeg','-v','error',*a,'-i',p,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,ch).squeeze()
def save(p,a):
    w=wave.open(p,'wb');w.setnchannels(1 if a.ndim==1 else 2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(a,-1,1)*32000).astype('<i2').tobytes());w.close()
def put(o,t,a):
    i=int(max(0,t)*SR);a=a[:len(o)-i];o[i:i+len(a)]+=a
# music: 48 bars looped, muffled under the detailed scenes, a beat of silence before the big turns
m=load('aud/868.mp3',2);L=96*SR;x=int(.015*SR);r=np.linspace(0,1,x)[:,None];bed=np.zeros((N+L+x*2,2),'f4')
for k in range(N//L+1):
    c=m[:L+x].copy();c[-x:]*=1-r
    if k:c[:x]*=r
    bed[k*L:k*L+len(c)]+=c
bed=bed[:N];lp=sosfiltfilt(butter(2,480,fs=SR,output='sos'),bed,axis=0).astype('f4');g=np.ones(N,'f4')
for i in (3,6,9,15,17,20):g[int(S[i]*SR):int((S[i+1]-1)*SR)]=.14
w=int(.2*SR);g=np.convolve(g,np.ones(w)/w,'same')[:,None];bed=bed*g+lp*1.2*(1-g);gate=np.ones(N,'f4')
for l,j in ((0,2),(4,0),(23,2)):
    a=[q for q in T['L'] if q[2]==l][j][0];gate[int((a-.5)*SR):int((a-.06)*SR)]=0
gate[int((D-2.4)*SR):int(D*SR)]*=np.linspace(1,0,int(D*SR)-int((D-2.4)*SR));gate[int(D*SR):]=0
k=int(.02*SR);bed*=np.convolve(gate,np.ones(k)/k,'same')[:,None]
vo=np.zeros(N,'f4');fx=np.zeros(N,'f4')
for i,l in enumerate(T['L']):put(vo,l[0],load(f'film2/vo/{i:02d}.wav'))
A={i:load(f'aud/s{i}.mp3') for i in (1492,1490,2568,3005,1109,3108,3124)}
def tone(f0,f1,d,v):t=np.arange(int(d*SR))/SR;f=f0*(f1/f0)**(t/d);return (np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*5/d)*v).astype('f4')
for i,b in enumerate(S[1:-1]):put(fx,b-.6,A[1492 if i%2 else 1490]*.34);put(fx,b-.02,tone(130,42,.5,.5))
last=-9;n=0
for t,kd,c,st in json.load(open('film2/hits.json')):
    if kd=='click':put(fx,t,A[2568]*.6);continue
    if kd=='out':continue
    if t-last<.1:continue
    last=t;n+=1
    if kd=='pop':put(fx,t+.06,tone(320+60*(n%4),760+90*(n%3),.12,.2))
    elif kd=='rise':put(fx,t,A[3005]*.3)
    else:put(fx,t+.12,tone(210,90,.16,.3));put(fx,t+.1,A[3005]*.16)
    if st>0:
        for j in range(1,min(c,18)):put(fx,t+j*st+.05,tone(420+22*j,700+30*j,.07,.09))
LN=lambda s,j:[q for q in T['L'] if q[2]==s][j]
put(fx,LN(23,3)[0]-.05,A[3108]*.35);put(fx,LN(23,3)[0],tone(120,36,1.2,.7));put(fx,LN(8,3)[4][-1]+.35,tone(140,38,.7,.8))
save('aud/f2bed.wav',bed);save('aud/f2vo.wav',vo);save('aud/f2fx.wav',fx*.8)
f=f'''[0]volume=0.46[m];[1]aformat=channel_layouts=stereo,highpass=f=55,rubberband=pitch=0.93:formant=shifted,bass=g=4.5:f=130,equalizer=f=320:t=q:w=1.1:g=-2.5,equalizer=f=3400:t=q:w=1:g=3,acompressor=threshold=-22dB:ratio=3:attack=6:release=120:makeup=4.5,asplit=3[v][k][vo];
[2]aformat=channel_layouts=stereo[x];[m][k]sidechaincompress=threshold=0.05:ratio=4:attack=15:release=180[md];[md][v][x]amix=3:normalize=0,atrim=0:{D},loudnorm=I=-14:TP=-1.5:LRA=8,aresample=48000[o]'''.replace('\n','')
subprocess.run(['ffmpeg','-v','error','-y','-i','aud/f2bed.wav','-i','aud/f2vo.wav','-i','aud/f2fx.wav','-filter_complex',f,'-map','[o]','-c:a','pcm_s16le','film2/mix.wav','-map','[vo]','-t',str(D),'aud/f2voice.wav'],check=True)
