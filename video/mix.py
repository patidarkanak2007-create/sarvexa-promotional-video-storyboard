import subprocess,sys
L=sys.argv[1];D=[5,3,5,7,11,11,11,13,12,10,5,8];B=[0]
for d in D:B.append(B[-1]+d)
off={1:.5,3:.4,4:.35,11:.35,12:.9}
Q={'en':{5:[3.22,4.72,5.94,7.1],6:[2.02,3.58,4.9,6.1],7:[1.52,2.2,3.18,3.74],8:[2.5,3.28,4.5,5.4,6.28],9:[0,.92,1.84,2.66,4.44,5.32,5.78,6.28,7.44],10:[2.6,3.66,4.54,5.3]},
'hi':{5:[2.92,4.44,5.48,6.82],6:[1.6,3.1,4.56,5.78],7:[1.86,2.86,4.12,4.82],8:[2.52,3.18,4.44,5.62,7],9:[0,.76,1.78,2.68,3.98,4.62,5.3,5.98,7.8],10:[3.08,3.94,5.04,6.6]}}[L]
ev=[]
for n in range(1,13):
    if n!=2: ev.append((f'tts/{L}/{n:02d}.wav',B[n-1]+off.get(n,1.3),1.0,1))
S=lambda i,t,v:ev.append((f'aud/s{i}.mp3',max(0,t),v,0))
S(1489,.1,.35);S(1492,3.2,.4);S(2568,5.72,.9);S(1143,5.75,.35);S(1490,6.7,.45);S(3108,9.6,.4);S(2350,7.8,.25)
for b in range(3,11): S(1492 if b%2 else 1490,B[b]-.55,.4)
S(1489,92.4,.4)
for n in range(5,11): S(1109,B[n-1]+(4.25 if n==9 else .95),.5)
for k in range(6): S(3005,B[3]+2.0+k*.35,.3)
for n in Q:
    for k,c in enumerate(Q[n]): S(2568 if n==10 or (n==9 and k>3) else 3005,B[n-1]+1.3+c-.25,.35)
S(3109,B[4]+1.4,.35);S(2014,B[5]+.5,.25);S(3109,B[8]+.3,.3);S(1107,B[9]+.8,.35);S(3108,94.9,.4);S(3005,95.2,.5);S(3109,97.6,.3)
cmd=['ffmpeg','-v','error','-y','-i','aud/m31.mp3']
f='[0]atrim=0:101,volume=0.5,afade=t=in:d=0.6,afade=t=out:st=97.2:d=3.8,aresample=48000,aformat=channel_layouts=stereo[m];';v=[];x=[]
for i,(p,t,g,isv) in enumerate(ev,1):
    cmd+=['-i',p];ms=int(t*1000);f+=f'[{i}]aresample=48000,aformat=channel_layouts=stereo,volume={g*(1.5 if isv else 1)},adelay={ms}|{ms}[a{i}];';(v if isv else x).append(f'[a{i}]')
f+=''.join(v)+f'amix={len(v)}:normalize=0,highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=1.6,apad=whole_dur=101,asplit[v][k];'
f+=''.join(x)+f'amix={len(x)}:normalize=0,apad=whole_dur=101[x];[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=60:release=450[md];[md][v][x]amix=3:normalize=0,atrim=0:101,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[o]'
subprocess.run(cmd+['-filter_complex',f,'-map','[o]','-c:a','pcm_s16le',f'{L}.wav'],check=True)
