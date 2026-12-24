# Own arrangement of "Carol of the Bells" (Leontovych, 1916, public domain): celesta, harp, choir, strings
import mido,subprocess,numpy as np,wave
from mido import Message as M
T=480*3; ev=[]
mid=mido.MidiFile(ticks_per_beat=480); tr=mido.MidiTrack(); mid.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo',tempo=333333))
pr={0:8,1:46,2:48,3:52,4:9,5:14,6:60,7:47}
for c,p in pr.items(): ev.append((0,M('program_change',channel=c,program=p)));ev.append((0,M('control_change',channel=c,control=91,value=95)))
for c,p in {0:70,1:40,2:64,3:58,4:88,5:64,6:80,7:64}.items(): ev.append((0,M('control_change',channel=c,control=10,value=p)))
def n(ch,b,beat,d,p,v): s=int((b*3+beat)*480); ev.append((s,M('note_on',channel=ch,note=p,velocity=v))); ev.append((s+int(d*480),M('note_off',channel=ch,note=p)))
for b in range(8):
    for i,(q,p) in enumerate([(0,79),(1,78),(1.5,79),(2,76)]):
        v=[104,82,88,92][i]; n(0,b,q,1.4,p,v)
        if b>=2: n(4,b,q,1,p+12,[62,42,48,52][i])
        if b>=4: n(0,b,q,1.2,p+12,v-14); n(2,b,q,.9,p,74); n(5,b,q,1,p,50) if i==0 else None
bass=[52,50,48,47,52,50,48,47]; ch=[(64,67,71),(62,66,71),(64,67,72),(63,66,71)]*2
for b in range(8):
    if b>=1: n(2,b,0,2.9,bass[b],40+b*6); 
    if b>=2:
        for p in ch[b]: n(3,b,0,2.95,p,44+b*6); n(2,b,0,2.9,p,36+b*6)
    if b>=4:
        n(2,b,0,2.9,bass[b]-12,88); n(6,b,0,2.6,ch[b][0]-0,62); n(7,b,0,1,bass[b]-12,95 if b%2==0 else 70)
        for i,p in enumerate([ch[b][0],ch[b][1],ch[b][2],ch[b][0]+12,ch[b][2],ch[b][1]]): n(1,b,i*.5,.6,p,68)
    for q in ([0,1,1.5,2] if b>=2 else [0,2]): n(9,b,q,.3,83,55+b*6)
for i in range(18): n(1,7,1.2+i*.1,.8,[64,66,68,71,73,76][i%6]+12*(i//6),58+i*2)     # gliss into logo
for p in(40,52,59,64,68,71,76): n(2,8,0,6.6,p,92); n(3,8,0,6.2,p if p>50 else p+24,84)
for p in(52,59,64,68): n(6,8,0,4.5,p,76)
n(7,8,0,3,40,112); n(5,8,0,5,76,88); n(9,8,0,2,49,62)
for i,p in enumerate([88,92,95,100]): n(0,8,i*.5+.0,3,p,92-i*6); n(4,8,i*.5,3,p,62)
for q in(0,1,2,3): n(9,8,q,.3,83,72-q*14)
ev.sort(key=lambda e:e[0]); l=0
for t,m in ev: tr.append(m.copy(time=t-l)); l=t
mid.save('m.mid'); subprocess.run('fluidsynth -ni -g 0.6 -R 1 -C 0 -r 48000 -F m.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 m.mid -o synth.reverb.room-size=0.85 -o synth.reverb.level=0.75 -o synth.reverb.width=1.0',shell=True,check=True,stdout=subprocess.DEVNULL)
w=wave.open('m.wav'); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2)/32768.
SR=48000; N=int(SR*10.8); m=np.zeros((N,2)); x=x[:N]; m[:len(x)]=x; m/=abs(m).max()
from scipy.signal import butter,sosfilt
r=np.random.default_rng(3); t=np.arange(N)/SR
def bp(a,b): return np.stack([sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),r.standard_normal(N)) for _ in(0,1)],1)
wind=bp(200,900)*(.5+.3*np.sin(t*1.3)+.2*np.sin(t*2.9))[:,None]*np.clip((8.2-t)/.5,0,1)[:,None]*.05
from tl import effort,camx
e=np.interp(t,np.arange(0,11,.02),[effort(q) for q in np.arange(0,11,.02)]); cr=bp(1500,6500)*(r.random(N//240+1).repeat(240)[:N]**3*e*(t<2.6))[:,None]*.10
drag=bp(700,3500)*(e*(t>3)*np.clip((7.6-t),0,1))[:,None]*.035
wh=bp(250,2200)*(np.exp(-((t-3.0)/.42)**2)*.13+np.exp(-((t-7.85)/.16)**2)*.16)[:,None]
sfx=wind+cr+drag+wh; fade=np.clip((10.75-t)/1.2,0,1)[:,None]
def out(f,y): y=np.tanh(y*1.15)*.9*fade; w=wave.open(f,'w'); w.setparams((2,2,SR,0,'NONE','')); w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes()); w.close()
out('mix.wav',m*.85+sfx); out('sfx.wav',sfx*2)
for a in range(11): print(a,round(20*np.log10(1e-9+np.sqrt((m[a*SR:(a+1)*SR]**2).mean())),1),end=' | ')
