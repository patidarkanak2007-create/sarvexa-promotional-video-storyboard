# part 2 music: the same track looped on 48 bars, with filtered "calm" passages under the detailed scenes -> aud/bed2.wav
import subprocess,json,wave,numpy as np
from scipy.signal import butter,sosfiltfilt
s=open('time2.js').read();S=json.loads(s[s.index('{'):])['S'];D=S[-1];SR=48000;bt=60/140
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss','0.233','-i','aud/157.mp3','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,2)
L=int(round(48*4*bt*SR));n=int((D+1)*SR);x=int(.012*SR);o=np.zeros((n+L+x*2,2),'f4');r=np.linspace(0,1,x)[:,None]
for k in range(n//L+1):
    c=a[:L+x].copy();c[-x:]*=1-r
    if k:c[:x]*=r
    o[k*L:k*L+len(c)]+=c
o=o[:n];lp=sosfiltfilt(butter(2,420,fs=SR,output='sos'),o,axis=0).astype('f4')
g=np.ones(n,'f4');calm={2,5,7,12,14,17}   # scenes with the filtered bed
for i in range(18):
    if i+1 in calm:g[int(S[i]*SR):int((S[i+1]-2*bt)*SR)]=.12
w=int(.25*SR);g=np.convolve(g,np.ones(w)/w,'same')[:,None];y=o*g+lp*1.25*(1-g)
f=np.ones(n,'f4');e=int(D*SR);m=int(2.2*SR);f[e-m:e]=np.linspace(1,0,m);f[e:]=0;y=(y*f[:,None])[:e]
w=wave.open('aud/bed2.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes());w.close()
