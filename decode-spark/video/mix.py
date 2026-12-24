# Voice + music + hits on a 120 BPM grid. Music: Mixkit track 132, its drop placed on the logo reveal at 7 s. Booms, riser and heartbeat are synthesised here.
import subprocess,numpy as np,soundfile as sf
SR=48000;D=48.5;T=[0,3,7,10.5,15.5,21.5,25,29,32,36,40.5]
VO=[(1,.12),(2,3.1),(3,7.4),(4,10.7),(5,15.75),(6,21.75),(7,25.15),(8,29.15),(9,32.15),(10,36.1),(11,38.0),(12,40.8)]
n=int(SR*D);fx=np.zeros(n);rng=np.random.default_rng(3)
def add(t,a):
    i=int(t*SR);
    if i<0: a=a[-i:];i=0
    a=a[:n-i];fx[i:i+len(a)]+=a
def boom(g,d=1.1,f=48):
    t=np.arange(int(SR*d))/SR;ph=2*np.pi*(f*t+95*(1-np.exp(-t*22))/22)
    return g*(np.tanh(2.2*np.sin(ph)*np.exp(-t*4.2))+.35*rng.standard_normal(len(t))*np.exp(-t*38))
def riser(d,g):
    t=np.arange(int(SR*d))/SR;x=np.diff(rng.standard_normal(len(t)+1));return g*x*(t/d)**3
def heart(g):
    t=np.arange(int(SR*.3))/SR;b=np.sin(2*np.pi*(52*t+4*(1-np.exp(-t*30))))*np.exp(-t*16);o=np.zeros(int(SR*.6));o[:len(b)]+=b;o[int(SR*.24):int(SR*.24)+len(b)]+=.7*b;return g*np.tanh(o*1.5)
add(0,boom(.55,.8));add(1.5,boom(.8))
for k in range(4): add(3+.86*k,heart(.7))
add(5,riser(2,.22));add(7,boom(.9,.6,46))
for c in T[3:9]: add(c,boom(.42,.7,52))
add(19.55,boom(.6));add(36,boom(.5));add(37.9,boom(.45,.7));add(39.0,riser(1.5,.18));add(39.4,boom(.5,.7));add(40.5,boom(1,1.6,42))
sf.write('fx.wav',fx*.8,SR)
ev=[(f'tts/{i:02d}.wav',t,1.5,1) for i,t in VO]
S=lambda i,t,v:ev.append((f'aud/s{i}.mp3',max(0,t),v,0))
S(1492,6.55,.45);S(1492,40.05,.45);S(3109,8.05,.12);S(3109,41.55,.25)
for c in T[3:9]: S(1490,c-.3,.35)
for t in (10.75,12.1,13.15,15.72,16.35,17.35,18.45,25.2,26.5,26.95,28.15,32.3,33,34,34.75,42.6): S(3005,t,.35)
for t in (22.35,23.1,23.7): S(1109,t,.4);S(2568,t+.28,.3)
S(1490,29.5,.3)
for d in (3.06,3.36,3.64,4.02,4.24,4.76,5.02,5.3,5.6,5.88): S(2568,40.5+d-.03,.25)
cmd=['ffmpeg','-v','error','-y','-ss','8.998','-i','aud/m132.mp3','-i','fx.wav']
# held low under the interview question, builds, then opens up at the drop
f="[0]atempo=0.99166,aresample=48000,aformat=channel_layouts=stereo,atrim=0:48.5,asplit[q][w];[q]lowpass=f=420,volume='if(lt(t,3),0.55,if(lt(t,7),0.7,0))':eval=frame[ql];[w]volume='if(lt(t,5),0,if(lt(t,7),0.25*(t-5)/2,if(between(t,36,37.9),0.28,if(between(t,7.35,10.5),0.42,0.68))))':eval=frame[wh];[ql][wh]amix=2:normalize=0,afade=t=out:st=46.6:d=1.9[m];[1]aformat=channel_layouts=stereo,volume=0.62[fx];"
v=[];x=[]
for i,(p,t,g,isv) in enumerate(ev,2):
    cmd+=['-i',p];f+=f'[{i}]aresample=48000,aformat=channel_layouts=stereo,volume={g},adelay={int(t*1000)}|{int(t*1000)}[a{i}];';(v if isv else x).append(f'[a{i}]')
f+=''.join(v)+f'amix={len(v)}:normalize=0,highpass=f=95,equalizer=f=230:t=q:w=1:g=3,equalizer=f=450:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1:g=3.5,highshelf=f=9000:g=2,acompressor=threshold=-24dB:ratio=4:attack=9:release=90:makeup=2.6,asoftclip=type=tanh:threshold=.9,apad=whole_dur=48.5,asplit[v][k];'
f+=''.join(x)+f'amix={len(x)}:normalize=0,apad=whole_dur=48.5[x];[m][k]sidechaincompress=threshold=.035:ratio=5.5:attack=30:release=260[md];[md][v][x][fx]amix=4:normalize=0,atrim=0:48.5,acompressor=threshold=-12dB:ratio=2:attack=20:release=200,loudnorm=I=-13:TP=-1.2:LRA=11,aresample=48000[o]'
subprocess.run(cmd+['-filter_complex',f,'-map','[o]','-c:a','pcm_s16le','mix.wav'],check=True)
