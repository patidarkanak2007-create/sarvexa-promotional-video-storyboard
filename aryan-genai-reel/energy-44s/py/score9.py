src=open('py/score6.py').read().split("mel,pds,low,dr=bus()")[0].replace('w6/data.json','w9/data.json').replace("T=D['T'];q=D['q'];","P=D['P'];");exec(src)
B=60/128;mel,pds,low,dr,fxb=bus(),bus(),bus(),bus(),bus();kt=[]
stop=P[1][5];drop=P[2][2];q0=P[4][0];live=P[6][2];card=P[8][4]
CH=[([53,60,65,68,72],29),([49,56,61,65,68],37),([56,63,68,72,75],32),([51,58,63,67,70],39)]
def stab(ms,d,br):
    x=sum(saw(hz(m)*(1+c),d,rng.random()*6) for m in ms for c in(-.004,0,.004));return flt(x,br)*env(int(d*SR),.004,.06)
def rise(t,d,g):n=tt(d);x=flt(rng.normal(size=len(n)),1500,'high')*(n/d)**2.4+.35*np.sin(2*np.pi*np.cumsum(200*2**(3*n/d))/SR)*(n/d)**2;add(fxb,x,t-d,g)
def boom(t,g=.6):n=tt(1.1);add(low,np.sin(2*np.pi*(42*n+5*(1-np.exp(-9*n))))*np.exp(-3.2*n),t,g);add(fxb,flt(rng.normal(size=len(n)),6000)*np.exp(-n*5),t,.12)
quiet=lambda t:stop-.02<=t<drop-.02 and t>stop+.05
for i in range(int(END/(B/4))+1):
    t=i*B/4
    if t>=END-.1:break
    s16=i%16;bar=i//16;c,r=CH[bar%4];hot=t>=drop-.02
    if stop-.02<=t<drop-.02:
        if i%4==0:add(dr,hat(.02),t,.07)
        continue
    if q0-.02<=t<P[4][1]-.02:continue
    if s16%4==0:add(dr,kick(),t,.62);kt.append(t)
    if s16%8==4:add(dr,clap(),t,.3)
    add(dr,hat(.045 if s16%4==2 else .014),t,.09 if s16%4==2 else .04,[-.25,.25][i%2])
    if s16%4!=0:add(low,bass(r+(12 if s16 in(7,14) else 0),B/4*.92),t,.24)
    if s16 in((0,3,6,10,12) if hot else (0,6)):p=stab(c[1:4] if not hot else c[1:],.17,4200 if hot else 1700);add(pds,p,t,.05 if hot else .04,[-.3,.3][i%2])
    if hot:add(mel,keys(c[[1,3,2,4][i%4]]+12,.4,1.8),t,.10,[-.5,.5][i%2])
    if t>=live and s16 in(0,8):add(mel,bell(c[4]+12,1.4),t,.06)
    if bar%4==3 and s16>=12:add(dr,clap(),t,.12+.05*(s16-12))
for t,d in((stop,1.0),(drop,1.3),(P[4][1],.5),(P[5][0],.9),(live,1.1),(card,1.2)):rise(t,d,.13)
for t in(0,P[0][3],stop,drop,P[3][0],P[3][1],P[5][0],live,card):boom(t)
side=np.ones(N)
for t in kt:
    i=int(t*SR);n=int(.2*SR);m=min(n,N-i);side[i:i+m]=np.minimum(side[i:i+m],(.2+.8*np.linspace(0,1,n)**.8)[:m])
ir=rng.normal(size=(int(.9*SR),2))*np.exp(-np.arange(int(.9*SR))/SR*7)[:,None]*.011
wet=np.stack([fftconvolve(mel[:,i]+pds[:,i],ir[:,i])[:N] for i in(0,1)],1)
x=(pds+mel+wet)*side[:,None]+low*(side**.4)[:,None]+dr+fxb;x=np.tanh(x*1.35);k=int((END-.12)*SR);x[k:]*=np.linspace(1,0,N-k)[:,None]**3;sf.write('music9.wav',x/abs(x).max()*.9,SR);print('music',round(N/SR,1))
