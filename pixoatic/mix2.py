# part 2 sound: vo2 voice + looped music (aud/bed2.wav) + effects on every on-screen hit -> mix2.wav, voice2.wav
import subprocess,json,wave,numpy as np
SR=48000;s=open('time2.js').read();T=json.loads(s[s.index('{'):]);B=T['S'];D=B[-1];bt=60/140;N=int((D+3)*SR);rg=np.random.default_rng(4)
def load(p):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'f4')
def save(p,a):
    w=wave.open(p,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(a,-1,1)*32000).astype('<i2').tobytes());w.close()
def put(o,t,a):
    i=int(max(0,t)*SR);a=a[:len(o)-i];o[i:i+len(a)]+=a
vo=np.zeros(N,'f4');fx=np.zeros(N,'f4')
for i,l in enumerate(T['L']):put(vo,l[0],load(f'vo2/{i:02d}.wav'))
A={i:load(f'aud/s{i}.mp3') for i in (1492,1490,2568,3005,1109,1489,3108)}
src=open('mix.py').read();exec(src[src.index('def boom'):src.index('for b in B[1:-1]')])
for i,b in enumerate(B[1:-1]):
    put(fx,b-.33 if i%2==0 else b-.05,A[1492 if i%2==0 else 1490]*.3);put(fx,b,boom(.55));put(fx,b-bt*2,riser(.2,bt*2))
put(fx,0,boom(.7));last=-9
for t,k in json.load(open('hits2.json')):
    if t-last<.09:continue
    last=t
    if k>=1:put(fx,t,boom(.34,.5));put(fx,t-.02,A[2568]*.5)
    elif k>=.7:put(fx,t-.02,A[2568]*.42)
    else:put(fx,t,A[3005]*.26)
for l in T['L'][::9]:put(fx,l[0]-.1,A[1109]*.22)
put(fx,B[17]+6.2,A[3108]*.33);put(fx,D-4*bt,boom(.7,1.4))
save('aud/vo2.wav',vo);save('aud/fx2.wav',fx*.8)
f=f'''[0]volume=0.5[m];[1]aformat=channel_layouts=stereo,highpass=f=55,rubberband=pitch=0.93:formant=shifted,bass=g=4.5:f=130,equalizer=f=320:t=q:w=1.1:g=-2.5,equalizer=f=3400:t=q:w=1:g=3,acompressor=threshold=-22dB:ratio=3:attack=6:release=120:makeup=4.5,asplit=3[v][k][vo];
[2]aformat=channel_layouts=stereo[x];[m][k]sidechaincompress=threshold=0.05:ratio=4:attack=15:release=180[md];[md][v][x]amix=3:normalize=0,atrim=0:{D},loudnorm=I=-14:TP=-1.5:LRA=8,aresample=48000[o]'''.replace('\n','')
subprocess.run(['ffmpeg','-v','error','-y','-i','aud/bed2.wav','-i','aud/vo2.wav','-i','aud/fx2.wav','-filter_complex',f,'-map','[o]','-c:a','pcm_s16le','mix2.wav','-map','[vo]','-t',str(D),'voice2.wav'],check=True)
