# music beds from Mixkit tracks, cut on the first downbeat and levelled bar by bar:
# aud/m1.wav (706 "Games Music", 140 bpm, part one) and aud/m2.wav (53 "Training", 120 bpm, part two)
import subprocess,wave,numpy as np
SR=48000
def bed(i,start,bpm,real,rms,out,eq):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'aud/{i}.mp3','-af',f'aresample=48000,asetrate={round(SR*bpm/real*1000)/1000:.0f},aresample=48000,atrim=start={start*real/bpm},{eq}','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4').reshape(-1,2)
    b=int(240/bpm*SR);n=len(a)//b;r=np.array([a[k*b:(k+1)*b].std() for k in range(n)])
    g=np.clip((rms/np.maximum(r,.02))**.75,.4,1.8);g=np.interp(np.arange(len(a)),(np.arange(n)+.5)*b,g)
    y=np.tanh(a*g[:,None]*.9)/.9;w=wave.open(out,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes());w.close()
    print(out,n,'bars',' '.join(f'{x:.2f}' for x in [y[k*b:(k+1)*b].std() for k in range(n)]))
EQ='equalizer=f=2200:t=q:w=.8:g={}'
bed(706,1.760,140,139.98,.25,'aud/m1.wav',EQ.format(-2))
bed(53,.180,120,120.02,.21,'aud/m2.wav',EQ.format(-3)+',bass=g=2:f=90')
