src=open('py/score6.py').read().split("mel,pds,low,dr=bus()")[0].replace('w6/data.json','w7/data.json').replace("T=D['T'];q=D['q'];","P=D['P'];");exec(src)
mel,pds,low,dr,ri=bus(),bus(),bus(),bus(),bus();kt=[]
CH=[([53,56,60,63,67],29),([49,56,60,63,65],37),([51,55,58,63,65],39),([48,55,58,60,63],36)]
UP=[([56,60,63,67,70],32),([51,58,62,67,70],39),([53,56,60,63,67],29),([49,56,60,65,68],37)]
stop1=P[2][2];res1=P[3][0]-.2;q1=P[5][1];drop=P[6][5];stop2=P[9][0]-.12;back2=P[9][2];live=P[11][2];OUT=END-.36
# bar grid starts so that the main drop falls on a downbeat
off=drop%2.0-2.0
for j in range(int((END-off)/2)+1):
    s0=off+j*2.0;up=s0>=live-.6;c,r=(UP if up else CH)[j%4];full=s0>=drop-.1
    p=sum(pad(m,2.4,1800 if up else 1300 if full else 650) for m in c[:4])*.045;i=int(s0*SR);k=max(0,-i);p=p[k:];i=max(0,i);p=p[:N-i];pds[i:i+len(p)]+=p
    for z in range(8):
        t=s0+z*.25
        if t<0 or t>=OUT or stop1<=t<res1 or stop2<=t<back2 or q1-.1<=t<P[6][0]-.2:continue
        if full:
            add(low,bass(r+(12 if z in(3,6) else 0),.2),t,.22);add(mel,keys(c[[0,2,4,3,1,4,3,2][z]]+12,1.1,1.3),t,.11,[-.4,.4][z%2]);add(dr,hat(.015),t+.125,.03,-.3)
        elif z%2==0:add(low,bass(r,.35),t,.17)
        add(dr,hat(.02 if z%2==0 else .05),t,.05 if full else .028,.2)
        if z%2==0 and (full or z%4==0):add(dr,kick(),t,.5 if full else .4);kt.append(t)
        if full and z%4==2:add(dr,clap(),t,.2)
        if up and z in(6,7):add(mel,bell(c[4]+12),t,.05,.3)
def rise(t,d,g=.12):
    n=tt(d);x=rng.normal(size=len(n))*(n/d)**2.5;add(ri,flt(x,3000,'high'),t-d,g)
for t,d in((P[4][2],.8),(drop,1.2),(back2,1.1),(live,1.0),(P[13][0],.6)):rise(t,d)
# tick through the frozen moments, like a hung process
for a,b in((stop1,res1),(q1,P[6][0]-.2),(stop2,back2)):
    for t in np.arange(a+.3,b,.5):add(dr,hat(.01),t,.12)
side=np.ones(N)
for t in kt:
    i=int(t*SR);n=int(.24*SR);m=min(n,N-i);side[i:i+m]=np.minimum(side[i:i+m],(.35+.65*np.linspace(0,1,n)**.7)[:m])
ir=rng.normal(size=(int(1.6*SR),2))*np.exp(-np.arange(int(1.6*SR))/SR*4)[:,None]*.012
wet=np.stack([fftconvolve(mel[:,i]+.4*pds[:,i],ir[:,i])[:N] for i in(0,1)],1)
x=(pds+mel*.9+wet)*side[:,None]+low*(side**.5)[:,None]+dr+ri;k=int(OUT*SR);x[k:]*=np.exp(-np.arange(N-k)/SR*14)[:,None];x=np.tanh(x*.9);sf.write('music7.wav',x/abs(x).max()*.9,SR);print('music',round(N/SR,1))
