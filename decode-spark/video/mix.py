# Voice + music + soft hits on a 120 BPM grid. Scene and word times come from sync.js. Music: Mixkit track 132, its lift placed on the logo reveal.
import subprocess,re,json,numpy as np,soundfile as sf
J=open('sync.js').read();J=J[J.index('{'):J.rindex('}')+1];X=json.loads(re.sub(r'([{,]\s*)(\w+):',r'\1"\2":',J));T=X['T'];Q=X['Q'];VO=X['VO']
SR=48000;D=T[-1];n=int(SR*D);fx=np.zeros(n);rng=np.random.default_rng(3)
def add(t,a):
    i=int(t*SR);
    if i<0: a=a[-i:];i=0
    a=a[:n-i];fx[i:i+len(a)]+=a
def boom(g,d=1.1,f=48):
    t=np.arange(int(SR*d))/SR;ph=2*np.pi*(f*t+95*(1-np.exp(-t*22))/22)
    return g*(np.tanh(2.2*np.sin(ph)*np.exp(-t*4.2))+.2*rng.standard_normal(len(t))*np.exp(-t*38))
def riser(d,g):
    t=np.arange(int(SR*d))/SR;x=np.diff(rng.standard_normal(len(t)+1));return g*x*(t/d)**3
def bell(g):                                   # soft shimmer for the gold shine
    t=np.arange(int(SR*1.8))/SR;return g*sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*q) for f,a,q in((1318.5,1,3),(1975.5,.6,4),(2637,.45,5),(3951,.2,7)))
add(0,boom(.45,.8));add(Q['h1'],boom(.6));add(T[2]-2,riser(2,.14));add(T[2],boom(.7,.6,46))
add(T[4]+Q['n'],boom(.4));add(T[7]+Q['ct']+1.1,bell(.05));add(T[8]+Q['hp'],boom(.7,1.2,44));add(T[8]+Q['hp']+.1,bell(.05))
add(T[10],boom(.35));add(T[11]+.5,bell(.045));add(T[11]+2,boom(.7,1.2,44));add(T[12]-1.5,riser(1.5,.12));add(T[12],boom(.7,1.4,42))
sf.write('fx.wav',fx*.8,SR)
ev=[(f'tts/{i:02d}.wav',t,1.5,1) for i,t in enumerate(VO,1)]
S=lambda i,t,v:ev.append((f'aud/s{i}.mp3',max(0,t),v,0))
for c in (T[2],T[12]): S(1492,c-.45,.3)
for c in T[3:12]: S(1490,c-.3,.2)
for a in (.3,Q['on'],Q['wk']): S(3005,T[3]+a,.22)
for a in Q['k']: S(3005,T[4]+a,.22)
for a in (.85,1.6,2.2): S(1109,T[5]+a,.25)
for a in Q['m']: S(3005,T[6]+a,.25)
for a in (Q['c1'],Q['c2'],Q['c3']): S(3005,T[8]+a,.2)
for a in Q['D']: S(2568,T[12]+a-.03,.14)
cmd=['ffmpeg','-v','error','-y','-ss',str(round(15.998-T[2],3)),'-i','aud/m132.mp3','-i','fx.wav']
a,b=T[2],T[3];p,q=T[10],T[10]+Q['p1']
f=f"[0]atempo=0.99166,aresample=48000,aformat=channel_layouts=stereo,atrim=0:{D},asplit[q][w];[q]lowpass=f=420,volume='if(lt(t,{a}),0.5,0)':eval=frame[ql];[w]volume='if(lt(t,{a-2}),0,if(lt(t,{a}),0.2*(t-{a-2})/2,if(between(t,{a}+.35,{b}),0.36,if(between(t,{p},{q}),0.26,0.5))))':eval=frame[wh];[ql][wh]amix=2:normalize=0,afade=t=out:st={D-2}:d=1.9[m];[1]aformat=channel_layouts=stereo,volume=0.5[fx];"
v=[];x=[]
for i,(pp,t,g,isv) in enumerate(ev,2):
    cmd+=['-i',pp];f+=f'[{i}]aresample=48000,aformat=channel_layouts=stereo,volume={g},adelay={int(t*1000)}|{int(t*1000)}[a{i}];';(v if isv else x).append(f'[a{i}]')
f+=''.join(v)+f'amix={len(v)}:normalize=0,highpass=f=90,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1:g=2.5,highshelf=f=8500:g=2,acompressor=threshold=-22dB:ratio=3:attack=10:release=120:makeup=2.2,alimiter=limit=.89,apad=whole_dur={D},asplit[v][k];'
f+=''.join(x)+f'amix={len(x)}:normalize=0,apad=whole_dur={D}[x];[m][k]sidechaincompress=threshold=.035:ratio=5:attack=40:release=380[md];[md][v][x][fx]amix=4:normalize=0,atrim=0:{D},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[o]'
subprocess.run(cmd+['-filter_complex',f,'-map','[o]','-c:a','pcm_s16le','mix.wav'],check=True)
