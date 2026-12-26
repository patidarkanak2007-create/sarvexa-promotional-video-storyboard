# Audio for the high-energy cut: voice 1.2x placed phrase by phrase, 139 BPM track (drop lands on "ek chhota sa chip"), hits on the wipes -> work/mixf.wav
import json,subprocess,bisect
P=json.load(open('work/plan.json'));D=P['dur'];R=P['R'];ph=json.load(open('tts/hf_alpha/phrases.json'));B=60/139
K=P['knots'];new=lambda o:next(a[0]+(b[0]-a[0])*(o-a[1])/(b[1]-a[1]) for a,b in zip(K,K[1:]) if o<=b[1])
snap=lambda t:min(P['beats'],key=lambda b:abs(b-t));drops=[snap(new(46.6)),snap(new(71.3)),snap(new(95.6))]
cmd=['ffmpeg','-v','error','-y','-ss',str(P['off']),'-i','aud/m126.mp3'];st='aresample=48000,aformat=channel_layouts=stereo';v=[];x=[]
gate='*'.join(f'(1-between(t,{d-B:.3f},{d-.02:.3f}))' for d in drops)
f=f"[0]atrim=0:{D},asetpts=N/SR/TB,volume='0.80*{gate}':eval=frame,equalizer=f=2000:t=q:w=1:g=-4,afade=t=out:st={D-1.8}:d=1.8,{st}[m];";n=1
for i,j,t in P['vo']:
    a,b=ph[i][j];a0=max(0,a-.04);cmd+=['-i',f'tts/hf_alpha/{i+1:02d}.wav'];ms=max(0,int((t-(a-a0)/R)*1000))
    f+=f'[{n}]atrim={a0}:{b+.10},asetpts=N/SR/TB,afade=t=in:d=0.015,afade=t=out:st={b+.05-a0}:d=0.05,atempo={R},{st},adelay={ms}|{ms}[a{n}];';v.append(f'[a{n}]');n+=1
def S(i,t,g):
    global f,n;cmd.extend(['-i',f'aud/s{i}.mp3']);ms=max(0,int(t*1000));f+=f'[{n}]{st},volume={g},adelay={ms}|{ms}[a{n}];';x.append(f'[a{n}]');n+=1
for k,w in enumerate(P['wipe']): S(1492 if k%2 else 1490,w-.18,.5)
for c in P['cuts'][1:]:
    if c not in P['wipe']: S(2568,c-.02,.45)
for t in [P['hit']]+drops: S(1143,t-.03,.5)
S(3108,D-1.9,.35)
f+=''.join(v)+f'amix={len(v)}:normalize=0,highpass=f=80,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3500:t=q:w=1.2:g=3,acompressor=threshold=-22dB:ratio=3:attack=6:release=90:makeup=2,loudnorm=I=-15:TP=-2,aresample=48000,apad=whole_dur={D},asplit[v][k];'
f+=''.join(x)+f'amix={len(x)}:normalize=0,apad=whole_dur={D}[x];[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=180[md];[md]asplit[md][mo];[md][v][x]amix=3:normalize=0,atrim=0:{D},volume=1.0,alimiter=limit=0.82:attack=3:release=60:level=0,aresample=48000[o]'
subprocess.run(cmd+['-filter_complex',f,'-map','[o]','-c:a','pcm_s16le','work/mixf.wav','-map','[mo]','work/md.wav'],check=True)
