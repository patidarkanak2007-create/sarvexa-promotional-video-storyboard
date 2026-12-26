import re
s=open('mix.py').read();i=s.index("vo=np.zeros");j=s.index("s(2520");s0=s[:i].replace("D=30.0","D=25.0")
fxdef=s[s.index("fx=np.zeros"):j];exec(s0)
vo=np.zeros((N,2),'f4')
def v(f,a,b,t):
    x=load(f'p2/vo/{f}.wav','highpass=f=80,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3800:t=q:w=1:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=5:release=90:makeup=2')
    r=rms(x[np.abs(x).max(1)>.03]);x=x[int(a*SR):int(b*SR)]*.13/r;k=960;x[:k]*=np.linspace(0,1,k)[:,None];x[-k:]*=np.linspace(1,0,k)[:,None];add(vo,x,t)
v('1_6',.48,1.5,.18);v('1_6',1.8,2.86,1.5)
v('2_6',.3,2.77,3.3);v('2_6',2.78,3.68,5.72)
v('3_5',.22,1.28,7.08);v('3_5',1.42,2.72,8.72);v('3_5',2.86,4.26,10.36);v('3_5',4.44,5.34,11.66);v('3_5',5.4,6.24,12.42)
v('4_6',.2,2.06,13.25);v('4_6',3.02,4.32,15.04)
v('5_6',.28,1.62,18.6);v('5_6',1.8,3.52,20.02)
v(L6[0],L6[1],L6[2],22.15) if (L6:=json.load(open('p2/l6.json'))) else 0
exec(fxdef)
s(1143,0,-7,3,peakat=.12);s(2976,.15,-20,.9)                          # attack: low hit + soft alert
s(1489,0,-16,peakat=1.5);s(1492,0,-13,peakat=2.95)                     # riser to question, whoosh into shield
s(2350,3.4,-20,2);s(498,3.95,-13,1);s(2385,5.68,-14,.6);s(1113,6.1,-15)
s(1490,0,-13,peakat=7.0);s(3120,7.25,-19,1);s(2867,7.95,-14)           # threat hunting: scan, found
s(1490,0,-14,peakat=8.7);s(2380,9.66,-9,.6);s(1113,9.75,-13)           # network defense: blocked
s(1490,0,-14,peakat=10.35)
for i in range(9):s(1113,10.5+i*.075,-25)                              # typing
for i in range(5):s(1113,11.2+i*.07,-25)
s(2867,11.62,-17)
s(498,13.02,-9,1.2);s(1530,14.4,-9,.5);s(1489,0,-13,peakat=15.05);s(1143,0,-4,3,peakat=15.28);s(2380,15.3,-8,.6)
for i in range(4):s(1113,16.16+i*.12,-15)
s(1492,0,-14,peakat=17.85);s(2350,18.55,-14,2);s(2900,0,-10,2.5,peakat=19.3)
s(1490,0,-15,peakat=22.0)
for i in range(5):s(1113,22.2+i*.07,-19)
s(498,22.42,-13,1);s(2354,22.72,-12)
m=load('mu/136.mp3')[int(.14*SR):][:N];m*=.115/rms(m)
e=np.convolve(np.abs(vo).max(1)[::480]>.015,np.ones(24)/24,'same');e=np.clip(np.convolve(e*3,np.ones(18)/18,'same'),0,1)
g=1-.70*np.interp(np.arange(N),np.arange(len(e))*480,e)
def dip(a,b,k):
    i,j=int(a*SR),int(b*SR);r=int(.03*SR);w=np.ones(N);w[i:j]=k;w=np.convolve(w,np.ones(r)/r,'same');return w
g*=dip(14.8,15.08,.08)                                                 # music drops out just before the stamp
g[-int(.9*SR):]*=np.linspace(1,0,int(.9*SR))**1.5
mix=vo*1.25+fx*.62+m*g[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','volume=2.4dB,alimiter=limit=0.86:attack=4:release=80:level=false','-t','25','p2/mix.wav'],input=mix.astype('f4').tobytes(),check=True)
act=np.abs(np.convolve(np.abs(vo).max(1),np.ones(4800)/4800,'same'))>.02
print('voice minus music dB',[round(float(20*np.log10(rms((vo*1.25)[a*SR:(a+5)*SR][act[a*SR:(a+5)*SR]])/rms((m*g[:,None])[a*SR:(a+5)*SR][act[a*SR:(a+5)*SR]]))),1) for a in range(0,25,5)])
