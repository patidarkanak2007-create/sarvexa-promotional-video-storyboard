# music loudness per band at 30 fps -> bands.json (drives the equaliser and beat motion)
import subprocess,json,numpy as np
D=json.load(open('time.json'))['B'][-1]
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss','0.233','-t',str(D+1),'-i','aud/157.mp3','-ac','1','-ar','22050','-f','f32le','-'],capture_output=True).stdout,'f4')
a=np.pad(a,(1024,2048));o=[];e=np.geomspace(2,700,33).astype(int)
for i in range(int(D*30)+2):
    x=a[int(i/30*22050):][:2048];F=np.log1p(np.abs(np.fft.rfft(x*np.hanning(len(x)))));o.append([F[p:max(q,p+1)].mean() for p,q in zip(e,e[1:])])
o=np.array(o);lo,hi=np.percentile(o,15,0),np.percentile(o,98,0);o=np.clip((o-lo)/(hi-lo),0,1)
for i in range(1,len(o)):o[i]=np.maximum(o[i],o[i-1]*.8)
json.dump((o*99).astype(int).tolist(),open('bands.json','w'),separators=(',',':'))
