# trim silence, join with short gaps, x1.06, write per-scene wavs at the 25 fps grid + word times
import numpy as np,subprocess,soundfile as sf,json,sys
from faster_whisper import WhisperModel
def L(f,r):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar',str(r),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
m=WhisperModel('large-v3-turbo',compute_type='int8',cpu_threads=4)
W=lambda a:[(w.word.strip(),round(w.start,2),round(w.end,2)) for x in m.transcribe(a,language='hi',word_timestamps=True,beam_size=3,temperature=0)[0] for w in x.words]
R=48000
S=[('s1','L1_1',None),('s2','M2_0',None),('s3','N1_0',None),('s4','N2_1',None),('s5','L5_1',None),('s6','L6_1',None),('s8','N3_1',None),('s7','N4_1',None),('s9','M1_1',1.89)]
F=25;T=0;out=[];Z=[]
for k,f,c in S:
    a=L(f'rk/vo/{f}.wav',R).copy()
    if c:a=a[:int(c*R)];a[-960:]*=np.linspace(1,0,960)
    e=np.convolve(np.abs(a),np.ones(480)/480,'same');i=np.where(e>.012)[0];a=a[max(0,i[0]-int(.03*R)):min(len(a),i[-1]+int(.07*R))]
    a=a/np.sqrt((a[np.abs(a)>.02]**2).mean())*.13;sf.write('rk/vo/_a.wav',a,R)
    subprocess.run('ffmpeg -v error -y -i rk/vo/_a.wav -af highpass=f=80,equalizer=f=3200:t=q:w=1.2:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=5:release=90,atempo=1.06 -ar 48000 rk/vo/_b.wav',shell=True,check=True)
    a=L('rk/vo/_b.wav',R);n=int(np.ceil((len(a)/R+.02)*F));a=np.pad(a,(0,n*R//F-len(a)));sf.write(f'rk/vo/c_{k}.wav',a,R)
    w=W(L(f'rk/vo/c_{k}.wav',16000));Z.append(dict(k=k,t0=T/F,n=n,w=[(x,round(p+T/F,2),round(q+T/F,2)) for x,p,q in w]));T+=n;out.append(a);print(k,n,round(Z[-1]['t0'],2),w,flush=True)
json.dump(dict(F=F,N=T,S=Z),open('rk/cut.json','w'),ensure_ascii=False,default=float);sf.write('rk/vo/all.wav',np.concatenate(out),R);print('TOTAL',T,T/F)
