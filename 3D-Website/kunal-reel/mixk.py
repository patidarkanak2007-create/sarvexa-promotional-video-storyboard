import re,numpy as np,subprocess,soundfile as sf,json
src=open('mix4.py').read();R=48000;D=30.;N=int(D*R);t=np.arange(N)/R
exec(src[src.index('def L('):src.index('\nimport json')])
fx=np.zeros((N,2),np.float32);exec(src[src.index('def put('):src.index('put(.05,boom')])
Q=json.load(open('k3/cues.json'));K=1/.918
import sys;tr=sys.argv[1];s0=float(sys.argv[2])
m=L(f'aud/{tr}.mp3');s=int(s0*R);mu=m[s:s+N].copy();x=int(.6*R);w=np.linspace(0,1,x)[:,None]
mu[-x:]=mu[-x:]*np.cos(w*np.pi/2)+m[s-x:s]*np.sin(w*np.pi/2)          # tail runs into the exact start: no click on loop
mu=mu/np.sqrt((mu**2).mean())*.055
g=np.interp(t,[0,Q['snap']-.5,Q['snap']-.1,Q['snap']+.05,29.3,30],[.5,.5,.12,1,1,.5]);mu*=g[:,None]
v=L('k3/vo/take.wav');v=v/np.sqrt((v[np.abs(v).max(1)>.02]**2).mean())*.15;sf.write('k3/vo/a.wav',v,R)
af=re.search(r"'(highpass=f=95.*?)'",src)[1];subprocess.run(['ffmpeg','-v','error','-y','-i','k3/vo/a.wav','-af',af,'k3/vo/b.wav'],check=True)
v=L('k3/vo/b.wav')[:N];v=v/np.sqrt((v[np.abs(v).max(1)>.02]**2).mean())*.13;v=np.pad(v,((0,N-len(v)),(0,0)))
for k in range(4):put(Q['snap']*(.30+.17*k),s_(3005),.6)
put(Q['snap']-1.1,riser(1.1),.4);put(Q['snap'],boom(2.2),.75);whoosh(Q['snap']+.2,1492,.5)
put(Q['p40'],s_(3005),.4);put(Q['off'],boom(.7,130,50),.55);put(Q['lock'],boom(1.6,80,38),.5);put(Q['lock']+.25,s_(3124),.5)
whoosh(Q['ai'],1490,.35);whoosh(Q['cy'],1489,.35);whoosh(Q['end'],1492,.3);put(Q['end']+.2,s_(3109),.3);whoosh(29.6,1492,.4)
a=np.abs(v).max(1);e=np.convolve(a,np.ones(4800)/4800,'same');mu*=(1-.45*np.clip(e/.06,0,1))[:,None]
i=e>.02;print('v',np.sqrt((v**2).mean()),'mu',np.sqrt((mu**2).mean()),i.mean());print('voice over music dB',round(20*np.log10(np.sqrt((v[i]**2).mean())/np.sqrt((mu[i]**2).mean())),1))
sf.write('k3/raw.wav',v+mu+fx,R)
subprocess.run('ffmpeg -v error -y -i k3/raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 -t 30 k3/mix.wav',shell=True,check=True)
z=L('k3/mix.wav');print('len',len(z)/R,'seam jump',float(np.abs(z[0]-z[-1]).max()))
