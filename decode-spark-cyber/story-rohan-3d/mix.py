import json,re
T=json.load(open('v5/tl.json'));VO=json.load(open('v5/vo.json'));D0=T['end']
s=open('mix.py').read();i=s.index("vo=np.zeros");j=s.index("s(2520");s0=s[:i].replace("D=30.0",f"D={D0}")
fxdef=s[s.index("fx=np.zeros"):j];exec(s0)
vo=np.zeros((N,2),'f4')
# light processing only, so the voice keeps its natural breath and dynamics
def v(f,a,b,t,g=1):
    x=load(f'v4/vo/{f}.wav','highpass=f=75,equalizer=f=280:t=q:w=1:g=-1.5,equalizer=f=4200:t=q:w=1:g=1.5,acompressor=threshold=-18dB:ratio=2:attack=12:release=140:makeup=1.5')
    r=rms(x[np.abs(x).max(1)>.03]);x=x[int(a*SR):int(b*SR)]*.13*g/r;k=960;x[:k]*=np.linspace(0,1,k)[:,None];x[-k:]*=np.linspace(1,0,k)[:,None];add(vo,x,t)
for q in VO:v(*q)
exec(fxdef)
def hitp(t,d=-4):s(1143,0,d,3,peakat=t+.06)
def wh(t,d=-13):s(1490,0,d,peakat=t)
hitp(.02,-1);s(2976,.1,-13,1.6);s(2380,.05,-9,.4);s(1492,0,-11,peakat=T['s2']);s(498,T['ye'],-8,1);s(1113,T['baje'],-9)
for k in range(6):s(498,.55+k*.0+T['s2']+k*.62-.5,-17,.5) if T['s2']+k*.62<T['laal'] else 0        # heartbeat
hitp(T['laal'],-6);s(2594,T['login'],-9,1.2);hitp(T['login'],-5);s(2594,T['scan'],-8,1.2);hitp(T['scan'],-3);s(2868,T['scan']+.5,-15,1)
wh(T['s3']);s(2858,T['wo']+.08,-7);s(498,T['wo']+.12,-10,1)
s(2385,T['av']-.05,-9,.6);s(2384,T['av']+.42,-9,.35);s(2384,T['tr']+.42,-9,.35);s(2385,T['tr'],-9,.6);s(2385,T['kk'],-8,.6);hitp(T['kk']+.05,-8)
s(1492,0,-14,peakat=T['s4']);s(2354,T['m1'],-8);s(2354,T['m1b'],-8);s(2356,T['m2'],-7);s(2356,T['m3'],-7);s(2356,T['s6']-.75,-7)
s(1489,0,-14,peakat=T['s6']);s(1492,0,-10,peakat=T['s6']);s(2350,T['ds']-.3,-14,2);s(498,T['k70'],-9,1.2);s(1530,T['off']-.75,-9,.5);hitp(T['off']+.1,-4);s(2380,T['off']+.12,-8,.6)
wh(T['s7'],-15);s(2354,T['q7'],-9)
hitp(T['s8'],-6);wh(T['th'],-12);s(2867,T['th']+.45,-14);wh(T['nd'],-12);wh(T['hl'],-12)
for k in range(12):s(1113,T['hl']+.1+k*.07,-21)
wh(T['s9'],-12);wh(T['dr'],-14);hitp(T['at'],-3);s(2976,T['at'],-14,1.6);s(1489,0,-9,peakat=T['bl']-.02);hitp(T['bl'],-2);s(2350,T['bl']+.1,-11,2)
s(1492,0,-13,peakat=T['s10']);s(2350,T['s10']+.2,-15,2);hitp(T['ks'],-9);s(1489,0,-9,peakat=T['lg']-.05);hitp(T['lg'],-2);s(2900,0,-7,3,peakat=T['lg']+.35)
wh(T['s11'],-15)
for k in range(5):s(1113,T['cy']-.15+k*.08,-15)
s(2354,T['cy']+.35,-9)
def track(f,o,a,b,lvl,fi,fo):
    x=load(f)[int(o*SR):][:int((b-a)*SR)].copy();e=np.sqrt(np.convolve((x**2).mean(1)[::480],np.ones(300)/300,'same'))+1e-5;x*=np.interp(np.arange(len(x)),np.arange(len(e))*480,e**-.7)[:,None];x*=lvl/rms(x)
    n=int(fi*SR);x[:n]*=np.linspace(0,1,n)[:,None];n=int(fo*SR);x[-n:]*=np.linspace(1,0,n)[:,None];y=np.zeros((N,2),'f4');k=int(a*SR);y[k:k+len(x)]=x[:N-k];return y
m=track('mu/552.mp3',14,0,T['s6']+.3,.105,.4,.5)+track('mu/136.mp3',.14,T['s6'],D0,.112,.05,1.3)
e=np.convolve(np.abs(vo).max(1)[::480]>.015,np.ones(24)/24,'same');e=np.clip(np.convolve(e*3,np.ones(18)/18,'same'),0,1)
g=1-.70*np.interp(np.arange(N),np.arange(len(e))*480,e)
def dip(a,b,k):
    i,j=int(a*SR),int(b*SR);r=int(.03*SR);w=np.ones(N);w[i:j]=k;return np.convolve(w,np.ones(r)/r,'same')
for a in('off','at','bl','lg'):g*=dip(T[a]-.22,T[a]+.04,.06)
g*=dip(T['ks']+.5,T['lg'],.35)
mg=m*g[:,None];mix=vo*1.25+fx*.62+mg
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','volume=2.4dB,alimiter=limit=0.86:attack=4:release=80:level=false','-t',str(D0),'v5/mix.wav'],input=mix.astype('f4').tobytes(),check=True)
act=np.abs(np.convolve(np.abs(vo).max(1),np.ones(4800)/4800,'same'))>.02
print('voice over music dB',[round(float(20*np.log10(rms((vo*1.25)[a*SR:(a+5)*SR][act[a*SR:(a+5)*SR]])/rms(mg[a*SR:(a+5)*SR][act[a*SR:(a+5)*SR]]))),1) for a in range(0,int(D0)-4,5)])

e=[float(np.sqrt((vo[int(i/25*SR):int((i+1)/25*SR)]**2).mean()+1e-12)) for i in range(int(D0*25)+2)];q=np.percentile([x for x in e if x>.01],90);json.dump([round(max(0,x/q-.12),3) for x in e],open('v5/env.json','w'))
