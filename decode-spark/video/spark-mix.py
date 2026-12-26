# SPARK reel sound: voice + music + hits. Times come from spark-sync.js. Quiet music for the question, then it opens on the logo.
import subprocess,re,json,numpy as np,soundfile as sf
J=open('spark-sync.js').read();J=J[J.index('={')+1:J.rindex('}')+1];X=json.loads(re.sub(r'([{,]\s*)(\w+):',r'\1"\2":',J));T,Q,VO=X['T'],X['Q'],X['VO']
SR=48000;D=T[-1];n=int(SR*D);fx=np.zeros(n);rng=np.random.default_rng(5)
def add(t,a):
    i=int(max(0,t)*SR);a=a[:n-i];fx[i:i+len(a)]+=a
def boom(g,d=1.1,f=46):
    t=np.arange(int(SR*d))/SR;ph=2*np.pi*(f*t+95*(1-np.exp(-t*22))/22);return g*(np.tanh(2.2*np.sin(ph)*np.exp(-t*4.2))+.2*rng.standard_normal(len(t))*np.exp(-t*38))
def riser(d,g):
    t=np.arange(int(SR*d))/SR;return g*np.diff(rng.standard_normal(len(t)+1))*(t/d)**3
def bell(g):
    t=np.arange(int(SR*1.8))/SR;return g*sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*q) for f,a,q in((1318.5,1,3),(1975.5,.6,4),(2637,.45,5),(3951,.2,7)))
add(T[0],boom(.35));add(T[0]+Q['st'],boom(.5));add(T[1]-1.4,riser(1.4,.14));add(T[1],boom(.6,1.3,42));add(T[1]+.9,bell(.05))
for a in Q['c4']: add(T[1]+a,boom(.26,.5,60))
for a in Q['b']: add(T[2]+a,boom(.28,.6,55))
add(T[2]+Q['b'][1]+.4,bell(.05));add(T[3]-1,riser(1,.13));add(T[3],boom(.6,1.3,42))
for i in range(4): add(T[3]+Q['off']+i*.14,boom(.4,.5,60))
add(T[3]+Q['cl'],bell(.05));add(T[4],boom(.5,1.2,44));add(T[4]+Q['cm'],bell(.05))
sf.write('spark-fx.wav',fx*.8,SR)
ev=[(f'tts-spark/{i:02d}.wav',t,1.5,1) for i,t in enumerate(VO,1)];S=lambda i,t,v:ev.append((f'aud/s{i}.mp3',max(0,t),v,0))
for t in T[1:5]: S(1490,t-.3,.2)
for i in range(4): S(3005,T[1]+1+i*.16,.18)
for a in Q['c4']: S(3005,T[1]+a,.2)
for a in Q['b']: S(1109,T[2]+a,.22)
for a in Q['c']: S(3005,T[3]+a,.2)
for a in (.75,.9,1.05): S(3005,T[4]+a,.18)
a=T[1]
f=f"[0]atempo=0.99166,aresample=48000,aformat=channel_layouts=stereo,atrim=0:{D},asplit[q][w];[q]lowpass=f=420,volume='if(lt(t,{a}),0.55,0)':eval=frame[ql];[w]volume='if(lt(t,{a}),0.1,0.5)':eval=frame[wh];[ql][wh]amix=2:normalize=0,afade=t=out:st={D-1.2}:d=1.2[m];[1]aformat=channel_layouts=stereo,volume=0.5[fx];"
off=15.998-T[1];cmd=['ffmpeg','-v','error','-y','-ss',str(round(off,3)),'-i','aud/m132.mp3','-i','spark-fx.wav'];v=[];x=[]
for i,(pp,t,g,isv) in enumerate(ev,2):
    cmd+=['-i',pp];f+=f'[{i}]aresample=48000,aformat=channel_layouts=stereo,volume={g},adelay={int(t*1000)}|{int(t*1000)}[a{i}];';(v if isv else x).append(f'[a{i}]')
f+=''.join(v)+f'amix={len(v)}:normalize=0,highpass=f=90,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1:g=2.5,highshelf=f=8500:g=2,acompressor=threshold=-22dB:ratio=3:attack=10:release=120:makeup=2.2,alimiter=limit=.89,apad=whole_dur={D},asplit[v][k];'
f+=''.join(x)+f'amix={len(x)}:normalize=0,apad=whole_dur={D}[x];[m][k]sidechaincompress=threshold=.035:ratio=5:attack=40:release=380[md];[md][v][x][fx]amix=4:normalize=0,atrim=0:{D},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[o]'
subprocess.run(cmd+['-filter_complex',f,'-map','[o]','-c:a','pcm_s16le','spark-mix.wav'],check=True)
