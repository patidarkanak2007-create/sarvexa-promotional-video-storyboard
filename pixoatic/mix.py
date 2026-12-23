# voice (vo/*.wav) + music (aud/130.mp3) + effects (aud/s*.mp3) -> mix.wav
import subprocess,json
D=81.4;LN=json.load(open('vo/len.json'));V=[(f'vo/{n:02d}.wav',t) for n,t,*_ in LN];X=[]
S=lambda i,g,*ts:X.extend((f'aud/s{i}.mp3',max(0,t),g) for t in ts)
S(1492,.34,2.95,14.95,32.75,47.45,61.75,76.75)           # paper wipes
S(1490,.34,7.85,23.85,38.45,54.15,69.45)                 # glass portals
S(1489,.28,1.45,43.0)
S(2568,.55,1.22,8.98,9.73,11.78,65.88,67.08,73.15)       # clicks
S(3005,.32,4.75,5.4,5.95,6.6,7.2,10.75,16.3,16.65,17.35,20.1,20.55,21,24.95,25.35,34.5,34.8,35.1,44.2,44.4,44.6,44.8,45,45.2,48.35,48.9,49.45,49.7,50.15,50.6,51.05,55.6,55.9,62.5,62.7,62.9,63.1,71,71.3,71.8,72.05)
S(1109,.35,2.05,39.0,40.4,41.8,27.35,28.1)
S(3109,.32,30.0,36.55,43.7,75.55);S(1143,.28,57.6);S(3108,.35,78.5)
cmd=['ffmpeg','-v','error','-y','-i','aud/130.mp3'];st='aresample=48000,aformat=channel_layouts=stereo'
f=f'[0]atrim=0:{D},volume=0.36,{st},afade=t=in:d=0.3,afade=t=out:st={D-2.4}:d=2.4[m];';v=[];x=[]
for i,(p,t) in enumerate(V,1):cmd+=['-i',p];f+=f'[{i}]{st},adelay={int(t*1000)}|{int(t*1000)}[a{i}];';v.append(f'[a{i}]')
for i,(p,t,g) in enumerate(X,len(V)+1):cmd+=['-i',p];f+=f'[{i}]{st},volume={g},adelay={int(t*1000)}|{int(t*1000)}[a{i}];';x.append(f'[a{i}]')
# heavy voice: slight pitch-down at same tempo, low shelf, presence, compression
f+=''.join(v)+f'amix={len(v)}:normalize=0,highpass=f=55,rubberband=pitch=0.955:formant=shifted,bass=g=4.5:f=130,equalizer=f=320:t=q:w=1.1:g=-2.5,equalizer=f=3400:t=q:w=1:g=3,acompressor=threshold=-22dB:ratio=3:attack=6:release=120:makeup=4.5,apad=whole_dur={D},asplit=3[v][k][vo];'
f+=''.join(x)+f'amix={len(x)}:normalize=0,apad=whole_dur={D}[x];[m][k]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=380[md];[md][v][x]amix=3:normalize=0,atrim=0:{D},loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[o]'
subprocess.run(cmd+['-filter_complex',f,'-map','[o]','-c:a','pcm_s16le','mix.wav','-map','[vo]','-t',str(D),'voice.wav'],check=True)
