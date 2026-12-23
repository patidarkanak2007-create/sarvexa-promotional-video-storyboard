# voice (vo/*.wav) + music (aud/157.mp3) + effects (aud/s*.mp3) -> mix.wav
import subprocess,json,wave,numpy as np
TM=json.load(open('time.json'));B=TM['B'];D=B[-1];inv=lambda t:float(np.interp(t,TM['S'],B))  # scene time -> film time
LN=json.load(open('vo/len.json'));V=[(f'vo/{n:02d}.wav',t) for n,t,*_ in LN];X=[]
S=lambda i,g,*ts:X.extend((f'aud/s{i}.mp3',max(0,inv(t)),g) for t in ts)
S(1492,.34,2.95,14.95,32.75,47.45,61.75,76.75)           # paper wipes
S(1490,.34,7.85,23.85,38.45,54.15,69.45)                 # glass portals
S(1489,.28,1.08,43.0)
S(2568,.55,.92,8.98,9.73,11.78,65.88,67.08,73.15)       # clicks
S(3005,.32,4.75,5.4,5.95,6.6,7.2,10.75,16.3,16.65,17.35,20.1,20.55,21,24.95,25.35,34.5,34.8,35.1,44.2,44.4,44.6,44.8,45,45.2,48.35,48.9,49.45,49.7,50.15,50.6,51.05,55.6,55.9,62.5,62.7,62.9,63.1,71,71.3,71.8,72.05)
S(1109,.35,1.6,39.0,40.4,41.8,27.35,28.1)
S(3109,.32,30.0,36.55,43.7,75.55);S(1143,.28,57.6);S(3108,.35,78.5)
# built sounds: sub hit on every cut and big impact, noise riser into cuts
SR=48000;fx=np.zeros(int(D*SR)+SR*3);rg=np.random.default_rng(4)
def put(t,a):
    i=int(max(0,t)*SR);a=a[:len(fx)-i];fx[i:i+len(a)]+=a
def boom(g,d=.7):
    t=np.arange(int(d*SR))/SR;return g*(np.sin(2*np.pi*(42*t+9*(1-np.exp(-t*22))/2.2))*np.exp(-t*6)+.25*rg.normal(size=len(t))*np.exp(-t*60))
def riser(g,d):
    n=int(d*SR);x=rg.normal(size=n);q=np.arange(n)/n;y=np.zeros(n);p=0.
    F=np.fft.rfft(x.reshape(-1)[:n//960*960].reshape(-1,960)*np.hanning(960));k=np.arange(F.shape[1])*50
    for j in range(len(F)):
        c=400*18**(j/len(F));F[j]*=np.exp(-((np.log2((k+1)/c))**2)*1.5)
    y=np.fft.irfft(F).reshape(-1);y/=abs(y).max()+1e-9;return g*y*(np.arange(len(y))/len(y))**2.2
for b in B[1:-1]:put(b,boom(.55));put(b-TM['beat']*2,riser(.22,TM['beat']*2))
for t in (2.0,9.85,29.95,43.75,57.8,65.95,67.15,77.6,78.65):put(inv(t),boom(.4,.5))
put(B[-1]-4*TM['beat'],boom(.7,1.4))
w=wave.open('aud/fx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(fx,-1,1)*32000).astype('<i2').tobytes());w.close();X.append(('aud/fx.wav',0,.8))
cmd=['ffmpeg','-v','error','-y','-ss','0.233','-i','aud/157.mp3'];st='aresample=48000,aformat=channel_layouts=stereo'
f=f'[0]atrim=0:{D},volume=0.5,{st},afade=t=in:d=0.3,afade=t=out:st={D-1.8}:d=1.8[m];';v=[];x=[]
for i,(p,t) in enumerate(V,1):cmd+=['-i',p];f+=f'[{i}]{st},adelay={int(t*1000)}|{int(t*1000)}[a{i}];';v.append(f'[a{i}]')
for i,(p,t,g) in enumerate(X,len(V)+1):cmd+=['-i',p];f+=f'[{i}]{st},volume={g},adelay={int(t*1000)}|{int(t*1000)}[a{i}];';x.append(f'[a{i}]')
# heavy voice: slight pitch-down at same tempo, low shelf, presence, compression
f+=''.join(v)+f'amix={len(v)}:normalize=0,highpass=f=55,rubberband=pitch=0.93:formant=shifted,bass=g=4.5:f=130,equalizer=f=320:t=q:w=1.1:g=-2.5,equalizer=f=3400:t=q:w=1:g=3,acompressor=threshold=-22dB:ratio=3:attack=6:release=120:makeup=4.5,apad=whole_dur={D},asplit=3[v][k][vo];'
f+=''.join(x)+f'amix={len(x)}:normalize=0,apad=whole_dur={D}[x];[m][k]sidechaincompress=threshold=0.05:ratio=4:attack=15:release=180[md];[md][v][x]amix=3:normalize=0,atrim=0:{D},loudnorm=I=-14:TP=-1.5:LRA=8,aresample=48000[o]'
subprocess.run(cmd+['-filter_complex',f,'-map','[o]','-c:a','pcm_s16le','mix.wav','-map','[vo]','-t',str(D),'voice.wav'],check=True)
