# Sound for the character sample -> work/sample.wav
import subprocess
D=15.4;V='tts/hf_alpha';ev=[(f'{V}/01.wav',1.3,1,1),(f'{V}/02.wav',9.7,1,1)]
S=lambda i,t,v:ev.append((f'aud/s{i}.mp3',max(0,t),v,0))
for k in range(4): S(3005,3.35+k*.2,.2)
S(1490,3.05,.25);S(1492,4.8,.3);S(3108,7.0,.4);S(3109,7.25,.3);S(1492,8.95,.3);S(1490,9.75,.25);S(1489,13.0,.2)
cmd=['ffmpeg','-v','error','-y','-ss','3.0','-i','aud/m31.mp3'];st='aformat=channel_layouts=stereo';v=[];x=[]
f=f'[0]atrim=0:{D},asetpts=N/SR/TB,volume=0.40,equalizer=f=1800:t=q:w=1:g=-5,afade=t=in:d=1.2,afade=t=out:st={D-3}:d=3,aresample=48000,{st}[m];'
for i,(p,t,g,isv) in enumerate(ev,1):
    cmd+=['-i',p];ms=int(t*1000);pre='highpass=f=75,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3500:t=q:w=1.2:g=2.5,loudnorm=I=-17:TP=-2,' if isv else ''
    f+=f'[{i}]{pre}aresample=48000,{st},volume={g},adelay={ms}|{ms}[a{i}];';(v if isv else x).append(f'[a{i}]')
f+=''.join(v)+f'amix={len(v)}:normalize=0,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=1.5,apad=whole_dur={D},asplit[v][k];'
f+=''.join(x)+f'amix={len(x)}:normalize=0,apad=whole_dur={D}[x];[k]asplit[k1][k2];[m][k1]sidechaincompress=threshold=0.015:ratio=9:attack=30:release=600[md];[x][k2]sidechaincompress=threshold=0.03:ratio=4:attack=10:release=250[xd];[md][v][xd]amix=3:normalize=0,atrim=0:{D},loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[o]'
subprocess.run(cmd+['-filter_complex',f,'-map','[o]','-c:a','pcm_s16le','work/sample.wav'],check=True)
