# Audio for the sales cut -> work/mixs.wav; python mixsell.py reel -> work/mixr.wav
import json,subprocess,sys
REEL='reel' in sys.argv
P=json.load(open('work/planreel.json' if REEL else 'work/plansell.json'));D=P['dur'];S0=P['S'];Z=dict(P['Z'],b2=P['Z']['logo'],x2=P['Z']['end']) if REEL else P['sec'];B=60/139
if REEL: P['wipe']=[Z[k] for k in('logo','kit','code','chip','prac','cert','job','three','offer','call','enroll','end')];P['cuts']=[s[0] for s in P['sh']]
drops=[Z['b2'],min(P['beats'],key=lambda b:abs(b-S0['o3']-.42)),Z['x2']]
cmd=['ffmpeg','-v','error','-y','-ss',str(P['off']),'-i','aud/m126.mp3'];st='aresample=48000,aformat=channel_layouts=stereo';v=[];x=[]
gate='*'.join(f'(1-between(t,{d-B:.3f},{d-.02:.3f}))' for d in drops)
f=f"[0]atrim=0:{D},asetpts=N/SR/TB,volume='0.80*{gate}':eval=frame,equalizer=f=2000:t=q:w=1:g=-4,afade=t=out:st={D-1.6}:d=1.6,{st}[m];";n=1
for i,t in S0.items(): cmd+=['-i',f'tts/sell/{i}.wav'];f+=f'[{n}]{st},adelay={int(t*1000)}|{int(t*1000)}[a{n}];';v.append(f'[a{n}]');n+=1
def S(i,t,g):
    global f,n;cmd.extend(['-i',f'aud/s{i}.mp3']);ms=max(0,int(t*1000));f+=f'[{n}]{st},volume={g},adelay={ms}|{ms}[a{n}];';x.append(f'[a{n}]');n+=1
for k,w in enumerate(P['wipe']): S(1492 if k%2 else 1490,w-.18,.5)
for c in P['cuts'][1:]:
    if c not in P['wipe']: S(2568,c-.02,.45)
for t in drops+[S0['o1']+.5]: S(1143,t-.03,.5)
S(1489,S0['o3']-.05,.5);S(2568,S0['x1']+1.75,.9);S(3108,S0['x1']+1.8,.4);S(3108,D-2,.35)
f+=''.join(v)+f'amix={len(v)}:normalize=0,highpass=f=80,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3500:t=q:w=1.2:g=3,acompressor=threshold=-22dB:ratio=3:attack=6:release=90:makeup=2,loudnorm=I=-15:TP=-2,aresample=48000,apad=whole_dur={D},asplit[v][k];'
f+=''.join(x)+f'amix={len(x)}:normalize=0,apad=whole_dur={D}[x];[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=180[md];[md][v][x]amix=3:normalize=0,atrim=0:{D},volume=1.0,alimiter=limit=0.82:attack=3:release=60:level=0,aresample=48000[o]'
subprocess.run(cmd+['-filter_complex',f,'-map','[o]','-c:a','pcm_s16le','work/mixr.wav' if REEL else 'work/mixs.wav'],check=True)
