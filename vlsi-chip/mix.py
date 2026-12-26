# Voice + music (ducked; swell lands on the logo reveal) + effects -> work/mix.wav
import subprocess
D=106;V='tts/hf_alpha';ev=[(f'{V}/{i+1:02d}.wav',t,1,1) for i,t in enumerate([1.3,10.1,17.2,24.4,31.3,40.3,54.4,67.2,78,50.0,90.15,96.3])]
S=lambda i,t,v:ev.append((f'aud/s{i}.mp3',max(0,t),v,0))
S(1486,.1,.40);S(1143,4.45,.30);S(2350,1.2,.22)
for t in(9.1,16.1,23.3,30.5,39.6): S(1492,t,.36)
for t in(11.7,14.0,19.85,27.15,33.75,36.15): S(1490,t,.34)
for t in(10.0,17.2,19.45,20.86,34.2,36.5,40.65): S(2568,t,.55)
S(1489,26.0,.3);S(1489,27.55,.3);S(3109,31.0,.4);S(3109,29.3,.3)
for k in range(4): S(3005,32.2+k*.14,.18)
S(2568,44.0,.5);S(2568,7.35,.6);S(1489,45.3,.3);S(1143,45.5,.22);S(3108,49.0,.3);S(1492,49.85,.4)
for k in range(8): S(3005,50.55+k*.16,.14)
S(3108,51.0,.3);S(1143,53.3,.22);S(1492,57.0,.3);S(3109,58.4,.35);S(3108,60.8,.25)
for t in(66.75,77.45,81.95): S(1490,t,.34)
S(1492,70.95,.32);S(1489,70.6,.3);S(1143,71.3,.25);S(3108,72.3,.3)
for k in range(3): S(2568,78.3+k*.45,.45);S(3005,78.95+k*.45,.2)
S(1492,87.2,.34);S(3109,87.9,.4);S(1489,89.3,.4);S(1143,89.9,.32)
for t in(90.15,91.54,93.27): S(2568,t,.45)
S(1492,95.1,.36)
for k in range(5): S(3005,96.1+k*.2,.12)
S(3108,104.4,.35)
cmd=['ffmpeg','-v','error','-y','-ss','3.0','-i','aud/m31.mp3'];st='aformat=channel_layouts=stereo';v=[];x=[]
f=f'[0]atrim=0:{D},asetpts=N/SR/TB,volume=0.40,equalizer=f=1800:t=q:w=1:g=-5,afade=t=in:d=1.2,afade=t=out:st={D-3}:d=3,aresample=48000,{st}[m];'
for i,(p,t,g,isv) in enumerate(ev,1):
    cmd+=['-i',p];ms=int(t*1000);pre='highpass=f=75,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3500:t=q:w=1.2:g=2.5,loudnorm=I=-17:TP=-2,' if isv else ''
    f+=f'[{i}]{pre}aresample=48000,{st},volume={g},adelay={ms}|{ms}[a{i}];';(v if isv else x).append(f'[a{i}]')
f+=''.join(v)+f'amix={len(v)}:normalize=0,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=1.5,apad=whole_dur={D},asplit[v][k];'
f+=''.join(x)+f'amix={len(x)}:normalize=0,apad=whole_dur={D}[x];[k]asplit[k1][k2];[m][k1]sidechaincompress=threshold=0.015:ratio=9:attack=30:release=600[md];[x][k2]sidechaincompress=threshold=0.03:ratio=4:attack=10:release=250[xd];[md][v][xd]amix=3:normalize=0,atrim=0:{D},loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[o]'
subprocess.run(cmd+['-filter_complex',f,'-map','[o]','-c:a','pcm_s16le','work/mix.wav'],check=True)
