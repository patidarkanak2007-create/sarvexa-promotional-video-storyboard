# Original score, synthesised and locked to the edit's beat grid. No samples, no third-party music.
import numpy as np,json,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;D=json.load(open('w2/data.json'));T=D['T'];BT=D['beat'];END=T['h'];N=int((END+1)*SR);rng=np.random.default_rng(5)
hz=lambda m:440*2**((m-69)/12);tt=lambda d:np.arange(int(d*SR))/SR
def flt(x,f,k='low',o=2):return sosfilt(butter(o,f,k,fs=SR,output='sos'),x)
def bus():return np.zeros((N,2))
def add(b,x,t,g=1,pan=0):
    i=max(0,int(t*SR))
    if i>=N:return
    x=x[:N-i];b[i:i+len(x),0]+=x*g*np.cos((pan+1)*np.pi/4)*1.2;b[i:i+len(x),1]+=x*g*np.sin((pan+1)*np.pi/4)*1.2
def env(n,a,r):e=np.ones(n);a=int(a*SR);r=int(r*SR);e[:a]=np.sin(np.linspace(0,np.pi/2,a))**2;e[-r:]*=np.cos(np.linspace(0,np.pi/2,r))**2;return e
def saw(f,d,ph=0):t=tt(d);return sum(np.sin(2*np.pi*f*k*t+ph*k)/k for k in range(1,int(min(24,9000/f))+1))
def pad(m,d,br):
    x=np.stack([sum(saw(hz(m)*(1+c),d,rng.random()*6) for c in cs) for cs in([-.0035,.0012],[.0031,-.0016])],1)
    return np.stack([flt(x[:,i],br) for i in(0,1)],1)*env(len(x),.7,.9)[:,None]
def keys(m,d=1.6,v=1):
    t=tt(d);f=hz(m);x=sum(a*np.sin(2*np.pi*f*k*(1+.0004*k*k)*t)*np.exp(-t*(2.2+1.5*k)) for k,a in((1,1),(2,.42*v),(3,.2*v),(4,.1),(6,.05)))
    x[:200]*=np.linspace(0,1,200);n=flt(rng.normal(size=len(t)),2500)*np.exp(-t*90)*.05;return (x+n)*np.minimum(1,(d-t)*20)
def bell(m,d=2.5):t=tt(d);f=hz(m);return (np.sin(2*np.pi*f*t+1.6*np.exp(-t*4)*np.sin(2*np.pi*f*3.5*t))*np.exp(-t*2.6))*np.minimum(1,(d-t)*10)
def kick():t=tt(.42);return np.sin(2*np.pi*(46*t+ (118/38)*(1-np.exp(-38*t))))*np.exp(-t*8.5)+flt(rng.normal(size=len(t)),3000)*np.exp(-t*160)*.15
def clap():
    t=tt(.3);n=sosfilt(butter(2,[900,5200],'band',fs=SR,output='sos'),rng.normal(size=len(t)));e=sum(np.where(t>=o,np.exp(-(t-o)*(140 if o<.02 else 19)),0) for o in(0,.010,.021));return n*e
def hat(d=.05):t=tt(d*4);return flt(rng.normal(size=len(t)),7500,'high')*np.exp(-t/d)
def bass(m,d):t=tt(d);f=hz(m);return np.tanh(1.6*(np.sin(2*np.pi*f*t)+.25*np.sin(4*np.pi*f*t)))*env(len(t),.015,.08)
mel,pds,low,dr=bus(),bus(),bus(),bus()
# 4-beat bars: Bbmaj9  F/A  Gm9  C(sus)  -> resolves to F on the logo
CH=[([58,62,65,69,72],34),([57,60,65,67,72],33),([55,58,62,65,69],31),([55,60,62,67,70],36)]
bar=4*BT;LB=T['g'];nb=int(np.ceil(LB/bar));k=0;b0=LB-nb*bar;kt=[]
for j in range(nb):
    s=b0+j*bar;c,r=CH[(j-nb)%4]
    if s<-bar:continue
    e=min(bar+.6,LB-s+.25);S=max(s,0)
    sec=0 if S<T['a']-.1 else 1 if S<T['b']-.1 else 2 if S<T['d']-.1 else 3
    if T['i']-.1<=S<T['j']-.1:sec=2
    for m in c[:4]:
        p=pad(m-(0 if m<66 else 12),bar+.7,[700,900,1500,2100][sec]);i=int(S*SR);o=int((S-s)*SR);p=p[o:];L_=min(len(p),N-i);pds[i:i+L_]+=p[:L_]*.05
    for q in range(8):
        t=s+q*BT/2
        if t<.0 or t>=LB-.05:continue
        n=c[[0,2,4,3,1,3,4,2][q]]+12
        if sec==0 and q%2:continue
        add(mel,keys(n,1.8,[.6,.8,1.1,1.2][sec]),t+rng.normal()*.004,[.13,.15,.17,.17][sec]*(1.2 if q%4==0 else 1),[-.4,.35][q%2])
        if sec>=2:
            add(low,bass(r+(12 if q in(3,6) else 0),BT*.42),t,.17)
            add(dr,hat(.028),t+BT/4,.035,.25)
            if sec==3:add(dr,hat(.02 if q%2==0 else .06),t,.05,-.2)
    if sec==1:add(low,bass(r,bar*.95),max(s,0),.13)
    if sec>=2:
        for q in range(4):
            t=s+q*BT
            if 0<=t<LB-.1:
                add(dr,kick(),t,.5);kt.append(t)
                if sec==3 and q%2:add(dr,clap(),t,.16)
    for q,n in((2.5,c[4]+24),(3.5,c[3]+24)):
        if sec>=2 and s+q*BT<LB:add(mel,bell(n),s+q*BT,.035,.5)
# riser to logo: filtered noise and rising tone
d=2*BT*2;t=tt(d);x=rng.normal(size=len(t));sw=np.zeros(len(t));B=24
for i in range(B):
    a,b=i*len(t)//B,(i+1)*len(t)//B;w=np.zeros(len(t));w[max(0,a-600):b+600]=1;w=np.convolve(w,np.ones(600)/600,'same');sw+=sosfilt(butter(2,[300*1.12**i,min(18000,900*1.13**i)],'band',fs=SR,output='sos'),x)*w
add(dr,sw*(t/d)**2.4,LB-d,.14)
# logo: F major add9, bells climbing with the arc
add(low,np.sin(2*np.pi*(38*tt(2.4)+6*(1-np.exp(-5*tt(2.4)))))*np.exp(-tt(2.4)*1.9),LB,.6);add(dr,kick(),LB,.55)
for m in(41,53,57,60,65,67,72):
    p=pad(m,END-LB+.9,2600 if m>50 else 900);i=int(LB*SR);L_=min(len(p),N-i);pds[i:i+L_]+=p[:L_]*.05
for i,m in enumerate((65,67,69,72,77,79,84,89)):add(mel,bell(m,3),LB+.12+i*.11,.075,-.6+i*.17);add(mel,keys(m-12,2.6),LB+.12+i*.11,.09,.4-i*.1)
for i,m in enumerate((60,65,69,72)*2):
    s=LB+4*BT+i*BT/2
    if s<END-1.2:add(mel,keys(m+12,2.2),s,.09,[-.3,.3][i%2])
# reverb + kick ducking
rt=tt(2.6);ir=np.stack([flt(rng.normal(size=len(rt)),6500)*np.exp(-rt*2.5) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
rv=lambda x,g:np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)*g
dk=np.ones(N)
for q in kt:i=int(q*SR);w=1-.42*np.exp(-tt(.4)*9);dk[i:i+len(w)]=np.minimum(dk[i:i+len(w)],w[:N-i])
m=(pds+low+rv(pds,.3))*dk[:,None]+mel+rv(mel,.45)+dr+rv(dr,.06)
m*=np.interp(np.arange(N)/SR,[0,.25,END-1.6,END],[0,1,1,0])[:,None];m=np.tanh(m*1.1);m=m/abs(m).max()*.8
sf.write('music2.wav',m[:int(END*SR)],SR);print('music',END,'peak',abs(m).max())
