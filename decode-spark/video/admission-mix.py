# Admission ad sound: voice + music + hits. Times come from admission-sync.js. Quiet music for the question, then it opens on the logo.
import subprocess,re,json,numpy as np,soundfile as sf
J=open('admission-sync.js').read();J=J[J.index('={')+1:J.rindex('}')+1];X=json.loads(re.sub(r'([{,]\s*)(\w+):',r'\1"\2":',J));T,Q,VO=X['T'],X['Q'],X['VO']
SR=48000;D=T[-1];n=int(SR*D);fx=np.zeros(n);rng=np.random.default_rng(5)
def add(t,a):
    i=int(max(0,t)*SR);a=a[:n-i];fx[i:i+len(a)]+=a
def boom(g,d=1.1,f=46):
    t=np.arange(int(SR*d))/SR;ph=2*np.pi*(f*t+95*(1-np.exp(-t*22))/22);return g*(np.tanh(2.2*np.sin(ph)*np.exp(-t*4.2))+.2*rng.standard_normal(len(t))*np.exp(-t*38))
def riser(d,g):
    t=np.arange(int(SR*d))/SR;return g*np.diff(rng.standard_normal(len(t)+1))*(t/d)**3
def bell(g):
    t=np.arange(int(SR*1.8))/SR;return g*sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*q) for f,a,q in((1318.5,1,3),(1975.5,.6,4),(2637,.45,5),(3951,.2,7)))
add(T[0],boom(.4));add(T[1]+Q['ad']-1.1,riser(1.1,.13));add(T[1]+Q['ad'],bell(.05))
BIG=[Q['en'],T[1],T[1]+Q['ad'],T[2]+Q['no'],T[3]+Q['pj'],T[3]+Q['js'],T[4]+Q['off'],T[4]+Q['cl']]
CUT=[*(T[1]+a for a in Q['c4']),T[2],T[2]+Q['we'],T[2]+Q['on'],T[3],T[3]+Q['ce'],T[4]]
for c in BIG: add(c,boom(.5,1,46))
for c in CUT: add(c,boom(.28,.5,60))
add(T[3]+Q['ce']+.2,bell(.05));add(T[4]+Q['off']-.9,riser(.9,.13));add(T[4]+Q['ca'],bell(.05))
sf.write('admission-fx.wav',fx*.8,SR)
ev=[(f'tts-admission/{i:02d}.wav',t,1.5,1) for i,t in enumerate(VO,1)];S=lambda i,t,v:ev.append((f'aud/s{i}.mp3',max(0,t),v,0))
for c in BIG+CUT: S(1490,c-.25,.17)
for a in (T[0]+Q['it']-.5,*(T[2]+Q['we']+.1+i*.06 for i in range(0,7,2)),*(T[3]+Q['js']+.35+i*.16 for i in range(3))): S(3005,a,.18)
a=T[1]
f=f"[0]atempo=0.99166,aresample=48000,aformat=channel_layouts=stereo,atrim=0:{D},asplit[q][w];[q]lowpass=f=420,volume='if(lt(t,{a}),0.55,0)':eval=frame[ql];[w]volume='if(lt(t,{a}),0.1,0.5)':eval=frame[wh];[ql][wh]amix=2:normalize=0,afade=t=out:st={D-1.2}:d=1.2[m];[1]aformat=channel_layouts=stereo,volume=0.5[fx];"
off=15.998-T[1];cmd=['ffmpeg','-v','error','-y','-ss',str(round(off,3)),'-i','aud/m132.mp3','-i','admission-fx.wav'];v=[];x=[]
for i,(pp,t,g,isv) in enumerate(ev,2):
    cmd+=['-i',pp];f+=f'[{i}]aresample=48000,aformat=channel_layouts=stereo,volume={g},adelay={int(t*1000)}|{int(t*1000)}[a{i}];';(v if isv else x).append(f'[a{i}]')
f+=''.join(v)+f'amix={len(v)}:normalize=0,highpass=f=90,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1:g=2.5,highshelf=f=8500:g=2,acompressor=threshold=-22dB:ratio=3:attack=10:release=120:makeup=2.2,alimiter=limit=.89,apad=whole_dur={D},asplit[v][k];'
f+=''.join(x)+f'amix={len(x)}:normalize=0,apad=whole_dur={D}[x];[m][k]sidechaincompress=threshold=.035:ratio=5:attack=40:release=380[md];[md][v][x][fx]amix=4:normalize=0,atrim=0:{D},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[o]'
subprocess.run(cmd+['-filter_complex',f,'-map','[o]','-c:a','pcm_s16le','admission-mix.wav'],check=True)
