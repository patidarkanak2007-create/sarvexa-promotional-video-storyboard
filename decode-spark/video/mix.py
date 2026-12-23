# Voice + music + effects, everything placed on the 120 BPM grid. Music is Mixkit track 822, started at 34.13 s so its drop lands on the closing card.
import subprocess
T=[0,3,8,14,21,26,31,36,42];VO=[.4,.35,.3,.25,.3,.3,.4,.3,.6]
ev=[(f'tts/{i+1:02d}.wav',T[i]+VO[i],1.5,1) for i in range(9)]
S=lambda i,t,v:ev.append((f'aud/s{i}.mp3',max(0,t),v,0))
S(1489,.95,.3);S(1492,2.55,.5);S(3109,4.05,.3)
for c in (8,14,21,26,31,36): S(1490,c-.35,.4)
S(1492,41.55,.55);S(3109,43.05,.3)
for t in (8.3,9.75,10.7,14.22,14.85,16.05,17.3,26.4,27.75,28.35,29.45,36.35,37.2,38.6,39.55): S(3005,t,.4)
for t in (22.25,23.3,23.95): S(1109,t,.45);S(2568,t+.3,.35)
S(1143,18.4,.3);S(1489,31.1,.35);S(1490,31.8,.35);S(3109,33,.25);S(3108,40.5,.3)
for d in (1.54,1.88,2.2,2.62,2.9,3.24,3.72,4.02,4.36,4.68): S(2568,42+d-.03,.3)
cmd=['ffmpeg','-v','error','-y','-ss','34.13','-i','aud/m822.mp3']
f='[0]atrim=0:50,volume=.62,afade=t=in:d=0.4,afade=t=out:st=47.8:d=2.2,aresample=48000,aformat=channel_layouts=stereo[m];';v=[];x=[]
for i,(p,t,g,isv) in enumerate(ev,1):
    cmd+=['-i',p];f+=f'[{i}]aresample=48000,aformat=channel_layouts=stereo,volume={g},adelay={int(t*1000)}|{int(t*1000)}[a{i}];';(v if isv else x).append(f'[a{i}]')
f+=''.join(v)+f'amix={len(v)}:normalize=0,highpass=f=85,equalizer=f=3200:t=q:w=1:g=2.5,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=1.6,apad=whole_dur=50,asplit[v][k];'
f+=''.join(x)+f'amix={len(x)}:normalize=0,apad=whole_dur=50[x];[m][k]sidechaincompress=threshold=.03:ratio=6:attack=40:release=380[md];[md][v][x]amix=3:normalize=0,atrim=0:50,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[o]'
subprocess.run(cmd+['-filter_complex',f,'-map','[o]','-c:a','pcm_s16le','mix.wav'],check=True)
