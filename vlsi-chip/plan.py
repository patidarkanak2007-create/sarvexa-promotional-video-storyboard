# High-energy cut: new timeline, beat grid and shot list -> work/plan.json. "old" times are the ones web/ad.html is written in.
import json,bisect,subprocess,numpy as np
F=30;R=1.2;P=json.load(open('tts/hf_alpha/phrases.json'));ORD=[0,1,2,3,4,5,9,6,7,8,10,11];S=[1.3,10.1,17.2,24.4,31.3,40.3,50.0,54.4,67.2,78,90.15,96.3]
GAP=[.45,.22,.25,.22,.22,.25,.45,.35,.25,.2,.85,.35];K=[(0,0)];VO=[];n=0
for q,(i,s) in enumerate(zip(ORD,S)):
    for j,(a,b) in enumerate(P[i]):
        n+=GAP[q] if j==0 else min(.13,(a-P[i][j-1][1])/R);K.append((n,s+a));VO.append((i,j,n));n+=(b-a)/R;K.append((n,s+b))
K.append((n+1.9,106));DUR=round((n+1.9)*F)/F
xn,xo=np.array(K).T;old=lambda t:float(np.interp(t,xn,xo));new=lambda t:float(np.interp(t,xo,xn))
# beat grid of the track (140 BPM), phase from its own onsets
x=np.frombuffer(subprocess.run('ffmpeg -v quiet -i aud/m126.mp3 -ac 1 -ar 22050 -f f32le -'.split(),capture_output=True).stdout,'f4')
from scipy.signal import stft
_,_,Z=stft(x,22050,nperseg=1024,noverlap=1024-220);A=np.log1p(50*abs(Z));o=np.maximum(0,np.diff(A,axis=1)).sum(0);lo=np.maximum(0,np.diff(abs(Z[1:7]).sum(0)));fr=22050/220;best=(0,)
for bpm in np.arange(136,143,.05):
    b=60/bpm*fr
    for p in np.linspace(0,b,24,endpoint=False):
        v=o[np.arange(p,len(o)-1,b).astype(int)].sum()/((len(o)-p)/b)
        if v>best[0]: best=(v,bpm,p/fr)
_,bpm,ph=best;B=60/bpm;e=np.array([np.sqrt((x[int(t*22050):int((t+B*4)*22050)]**2).mean()) for t in ph+B*np.arange(0,60)]);bar=int(np.argmax(e[8:44]-e[4:40]))+8;drop=ph+B*bar
hit=new(7.2);OFF=drop-hit # the drop lands on "ek chhota sa Chip"
if OFF<0: OFF+=0
beats=[t for t in ph+B*np.arange(0,400)-OFF if 0<=t<DUR];snap=lambda t:min(beats,key=lambda b:abs(b-t))
strong=[b for k,b in enumerate(beats) if round((b-hit)/B)%4==0]
# sections in old time; clips: file, second, zoom, centre x, y, mirrored. Cuts fall on beats.
C=lambda f,s,z=1.0,x=.5,y=.5,m=0:(f,s,z,x,y,m)
SEC=[(0,4.7,[C('u4332771',1.2),C('u9198446' if 0 else '9198446',2,1.1,.55,.4),C('u4333090',5,1.15,.45,.4)]),(4.7,9.4,[C('u6754834',14),C('u6754834',37,1.2),C('35977437',2),C('35977437',9,1.5)]),
(9.4,16.4,[C('u10271738',1.0,1.0,-1),C('u10271738',2.7,1.35,-1),C('u4333472',9,1.1),C('9198259',18.6,1.15,.36,.45)]),
(16.4,23.6,[C('9198446',.5),C('31003345',4,1.42,.64,.52),C('u10220594',9,1.2,.45,.45),C('31003345',10,1.5,.66,.5)]),
(23.6,30.8,[C('31155915',1.9),C('u4333090',7,1.1),C('u10220594',2,1.3,.40,.45),C('31155915',2.8,1.15,.6)]),(30.8,34.0,['3d']),
(34.0,39.9,[C('u6754834',37),C('u4333472',5,1.1),C('u4333090',5)]),(39.9,46.6,[C('9198259',4.6,1.12,.40,.45),C('9198259',18.6,1.3,.36,.45)]),
(53.35,57.0,['ct']),(57.0,60.2,[C('9198259',19.6,1.12,.45,.45),C('u4333472',9.5)]),(60.2,67.0,['ct']),
(67.0,71.3,[C('u10271738',9.2,1.0,-2,.5,1),C('u10271738',10.6,1.3,-2,.5,1)]),(71.3,77.7,[C('u8061455',12.8,1,.6,.5,1),C('u4333472',7,1.25,.45,.4),C('u8061455',17,1,.6,.5,1)]),
(77.7,82.2,[C('7581162',.3),C('u4333472',5.2,1.1),C('7581162',5,1.15,.5,.45)]),(82.2,87.5,[C('u4333472',8.5),C('u4332771',3.5),C('9198259',20.5,1.2,.4,.45)]),(87.5,89.9,['ce']),(89.9,95.6,[C('35977437',8,1.1)])]
SH=[];WIPE=[]
for a,b,c in SEC:
    s,e=new(a),new(b);s=snap(s) if a>0 and a!=53.35 else s;e=snap(e) if b!=46.6 else e
    if a==89.9: e=new(96.2)
    m=max(1,min(len(c),int((e-s)/.8)));ed=[s]+[snap(s+(e-s)*k/m) for k in range(1,m)]+[e]
    for k in range(m): SH.append((ed[k],ed[k+1],*( (c[k],) if isinstance(c[k],str) else c[k])))
    if a in(4.7,9.4,16.4,23.6,30.8,34.0,39.9,60.2,67.0,71.3,77.7,87.5): WIPE.append(s)
if __name__=='__main__':
    json.dump(dict(dur=DUR,vo=VO,wipe=WIPE,beats=beats,strong=strong,off=OFF,hit=hit,knots=K,sh=SH,cuts=[s[0] for s in SH],R=R),open('work/plan.json','w'))
    print('dur',DUR,'bpm',round(bpm,2),'drop',round(drop,2),'music offset',round(OFF,2),'hit',round(hit,2),'shots',len(SH));[print(round(s[0],2),round(s[1]-s[0],2),s[2:]) for s in SH]
