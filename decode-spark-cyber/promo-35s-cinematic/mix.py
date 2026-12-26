import re
s=open('mix.py').read();i=s.index("vo=np.zeros");j=s.index("s(2520");s0=s[:i].replace("D=30.0","D=35.0")
fxdef=s[s.index("fx=np.zeros"):j];exec(s0)
vo=np.zeros((N,2),'f4')
def v(f,a,b,t):
    x=load(f'p2/vo/{f}.wav','highpass=f=80,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3800:t=q:w=1:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=5:release=90:makeup=2')
    r=rms(x[np.abs(x).max(1)>.03]);x=x[int(a*SR):int(b*SR)]*.13/r;k=960;x[:k]*=np.linspace(0,1,k)[:,None];x[-k:]*=np.linspace(1,0,k)[:,None];add(vo,x,t)
v('11_5',.36,1.42,.08);v('11_5',1.54,2.88,1.25);v('12_5',.2,1.14,2.87);v('12_5',1.4,2.54,3.95);v('13_5',.1,1.37,5.2);v('13_5',1.38,2.38,6.55);v('14_6',.4,1.4,7.72);v('14_6',1.8,3.02,8.74)
v('1_6',.48,1.5,10.18);v('1_6',1.8,2.86,11.50)
v('2_6',.3,2.77,13.30);v('2_6',2.78,3.68,15.72)
v('3_5',.22,1.28,17.08);v('3_5',1.42,2.72,18.72);v('3_5',2.86,4.26,20.36);v('3_5',4.44,5.34,21.66);v('3_5',5.4,6.24,22.42)
v('4_6',.2,2.06,23.25);v('4_6',3.02,4.32,25.04)
v('5_6',.28,1.62,28.60);v('5_6',1.8,3.52,30.02)
v(L6[0],L6[1],L6[2],32.15) if (L6:=json.load(open('p2/l6.json'))) else 0
exec(fxdef)
s0f=s
s(1492,0,-13,peakat=.12);s(1113,1.0,-5);s(1143,0,-6,2,peakat=1.06);s(2976,1.2,-15,1.2);s(1530,1.72,-13,.5)      # click, hit, alarm
s(1490,0,-12,peakat=2.75);s(2350,2.85,-20,1.2);s(498,4.0,-9,1);s(1492,0,-10,peakat=4.4)                         # phone, leak
s(1490,0,-12,peakat=5.1);s(2867,5.45,-20)
for i in range(3):s(1113,6.62+i*.2,-9);s(2380,6.66+i*.2,-14,.4)                                                # money goes
s(1489,0,-15,peakat=7.55);s(2385,7.6,-8,.6);s(2384,7.75,-11,.5);s(2380,8.05,-12,.5);s(2385,8.3,-13,.5);s(498,8.8,-7,1.2);s(2384,8.94,-10,.6)
s(1489,0,-9,peakat=10.12);s(1143,0,-2,3,peakat=10.2);s(2384,10.2,-9,.6)                                         # logo attacked
for i,x in enumerate((.3,.52,.7,1.0,1.2,1.45,1.75)):s([3120,2380,3124][i%3],10+x,-14-i%2*2,.22)                 # glitch bursts
s(1492,0,-9,peakat=12.35);s(498,12.38,-8,1.2);s(2350,12.4,-14,1.5)                                              # shield closes
def s(id,t,*a,**k):
    if 'peakat' in k:k['peakat']+=10
    return s0f(id,t+10,*a,**k)

                          # attack: low hit + soft alert
s(1492,0,-13,peakat=2.95)                     # riser to question, whoosh into shield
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
g*=dip(24.8,25.08,.08)*dip(9.9,10.14,.08)                                                 # music drops out just before the stamp
g[-int(.9*SR):]*=np.linspace(1,0,int(.9*SR))**1.5
mix=vo*1.25+fx*.62+m*g[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','volume=2.4dB,alimiter=limit=0.86:attack=4:release=80:level=false','-t','35','v2/mix.wav'],input=mix.astype('f4').tobytes(),check=True)
act=np.abs(np.convolve(np.abs(vo).max(1),np.ones(4800)/4800,'same'))>.02
print('voice minus music dB',[round(float(20*np.log10(rms((vo*1.25)[a*SR:(a+5)*SR][act[a*SR:(a+5)*SR]])/rms((m*g[:,None])[a*SR:(a+5)*SR][act[a*SR:(a+5)*SR]]))),1) for a in range(0,35,5)])
