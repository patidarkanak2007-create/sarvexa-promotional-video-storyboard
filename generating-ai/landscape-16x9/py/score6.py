# Original score, synthesised and locked to the edit's beat grid. No samples, no third-party music.
from scipy.signal import fftconvolve as _fc
def fconv(a,b,mode='full'):return _fc(a,b,mode)
import numpy as np,json,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;D=json.load(open('w6/data.json'));T=D['T'];q=D['q'];BT=.5;END=D['end'];N=int((END+1)*SR);rng=np.random.default_rng(5)
hz=lambda m:440*2**((m-69)/12);tt=lambda d:np.arange(int(d*SR))/SR
def flt(x,f,k='low',o=2):return sosfilt(butter(o,f,k,fs=SR,output='sos'),x)
def bus():return np.zeros((N,2))
def add(b,x,t,g=1,pan=0):
    i=int(t*SR)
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
# F minor drive, lifts to A flat major at the course, resolves on the logo
CH=[([53,56,60,63,67],29),([49,56,60,63,65],37),([51,55,58,63,65],39),([48,55,58,60,63],36)]
UP=[([56,60,63,67,70],32),([51,58,62,67,70],39),([53,56,60,63,67],29),([49,56,60,65,68],37)]
bar=2.0;LB=T[8];kt=[];nb=int(np.ceil(LB/bar));b0=0
drop=T[3];stop=q['on']
for j in range(nb):
    s0=j*bar;C_=UP if s0>=T[5]-.1 else CH;c,r=C_[j%4];full=s0>=drop-.6
    p=np.stack([x for x in [sum(pad(m,min(bar+.4,LB-s0+.2),1700 if full else 800) for m in c[:4])]][0:1])[0];i=int(s0*SR);L_=min(len(p),N-i);pds[i:i+L_]+=p[:L_]*.045
    for z in range(8):
        t=s0+z*.25
        if t>=LB-.05:break
        if full:add(low,bass(r+(12 if z in(3,6) else 0),.2),t,.2);add(mel,keys(c[[0,2,4,3,1,4,3,2][z]]+12,1.1,1.3),t,.13,[-.4,.4][z%2])
        elif z%4==0:add(low,bass(r,.45),t,.17)
        add(dr,hat(.02 if z%2==0 else .05),t,.05 if full else .025,.2)
        if full:add(dr,hat(.015),t+.125,.03,-.3)
    for z in range(4):
        t=s0+z*.5
        if t>=LB-.05:break
        if full or z in(0,2):add(dr,kick(),t,.5 if full else .35);kt.append(t)
        if full and z%2:add(dr,clap(),t,.2)
    if s0>=T[5]-.1:
        for z,n in((1.5,c[4]+12),(2.5,c[3]+24),(3.25,c[4]+24)):
            if s0+z*.5<LB:add(mel,bell(n,1.6),s0+z*.5,.045,.4)
def rise(e,d,g):
    t=tt(d);x=rng.normal(size=len(t));y=np.zeros(len(t));B=16
    for i in range(B):
        a,b=i*len(t)//B,(i+1)*len(t)//B;w=np.zeros(len(t));w[a:b]=1;w=fconv(w,np.ones(600)/600,'same');y+=sosfilt(butter(2,[300*1.18**i,min(18000,900*1.2**i)],'band',fs=SR,output='sos'),x)*w
    add(dr,y*(t/d)**2.2,e-d,g)
rise(drop,1.2,.13);rise(q['sup'],1.,.1);rise(LB,1.4,.13)
add(low,np.sin(2*np.pi*(40*tt(2.2)+6*(1-np.exp(-5*tt(2.2)))))*np.exp(-tt(2.2)*2),LB,.55)
for m in(44,56,60,63,68,72):
    p=pad(m,END-LB+.8,2600);i=int(LB*SR);L_=min(len(p),N-i);pds[i:i+L_]+=p[:L_]*.05
for i,m in enumerate((68,70,72,75,80,84,87)):add(mel,bell(m,3),LB+.05+i*.1,.075,-.6+i*.2)
k=0;t=LB+.5
while t<END-1:
    add(dr,kick(),t,.32);kt.append(t);add(mel,keys([68,72,75,80][k%4],1.2),t+.25,.1,[-.3,.3][k%2]);k+=1;t+=.5
rt=tt(1.8);ir=np.stack([flt(rng.normal(size=len(rt)),6500)*np.exp(-rt*3.4) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
rv=lambda x,g:np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)*g
dk=np.ones(N)
for z in kt:i=int(z*SR);w=1-.45*np.exp(-tt(.4)*9);n_=min(len(w),N-i);dk[i:i+n_]=np.minimum(dk[i:i+n_],w[:n_])
m=(pds+low+rv(pds,.3))*dk[:,None]+mel+rv(mel,.35)+dr+rv(dr,.05);m*=np.interp(np.arange(N)/SR,[0,.05,END-1.2,END],[0,1,1,0])[:,None];m=np.tanh(m*1.1);m=m/abs(m).max()*.8
sf.write('music6.wav',m[:int(END*SR)],SR);print('music',END)
