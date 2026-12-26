# Sales cut: timeline, beat-snapped shot list and captions -> work/plansell.json
import json
import plan as P0
from sell_lines import L
F=30;B=P0.B;D=json.load(open('tts/sell/dur.json'));n=0;S={};E={}
for i,_,_,_,g in L: n+=g;S[i]=n;n+=D[i];E[i]=n
DUR=round((n+2.6)*F)/F;hit=S['b2'];OFF=P0.drop-hit
beats=[t for t in P0.ph+B*P0.np.arange(0,400)-OFF if 0<=t<DUR];snap=lambda t:min(beats,key=lambda b:abs(b-t))
C=P0.C;W=['b1','b2','c0','d1','e1','f1','g1','g3','o1','x1','x2'];lead=.12
# section start phrase -> shots
SEC=[('h1',[C('9198259',4.6,1.12,.40,.45),C('9198446',2,1.1,.55,.4)]),('h2',[C('9198259',18.6,1.15,.36,.45)]),('b1',[C('u10271738',1.0,1.0,-1)]),('b2',['none']),
('c0',[C('u4333472',9,1.1)]),('c1',[C('9198446',.5),C('31003345',4,1.42,.64,.52)]),('c3',[C('u10220594',9,1.2,.45,.45)]),('d1',[C('31155915',1.9)]),('d2',[C('u4333090',7,1.1)]),('d3',[C('u10220594',2,1.3,.40,.45)]),
('e1',['3d']),('e2',[C('u6754834',37)]),('f1',['ct']),('g1',[C('u10271738',9.2,1.0,-2,.5,1)]),('g2',[C('u8061455',4.0,1,.5,.3,1)]),('g3',[C('7581162',.3),C('u4333472',5.2,1.1),C('7581162',5,1.15,.5,.45)]),
('o1',[C('35977437',2,1.1)]),('o3',[C('35977437',9,1.35)]),('o4',[C('u4332771',3.5)]),('x1',[C('u4333472',8.5),C('9198259',20.5,1.2,.4,.45)]),('x2',['none'])]
st=[0]+[snap(S[i]-lead) for i,_ in SEC[1:]]+[DUR];SH=[];sec={i:t for (i,_),t in zip(SEC,st)}
for (i,c),a,b in zip(SEC,st,st[1:]):
    m=max(1,min(len(c),int((b-a)/.8)));ed=[a]+[snap(a+(b-a)*k/m) for k in range(1,m)]+[b]
    for k in range(m):
        if c[k]!='none': SH.append((ed[k],ed[k+1],*((c[k],) if isinstance(c[k],str) else c[k])))
# old-time map: ad.html scenes run on the original clock; 0.5 is an empty frame used under sales scenes
seg=[]
for q,(i,_,_,o,_) in enumerate(L):
    a=sec.get(i,S[i]);b=(lambda j:sec.get(j,S[j]))(L[q+1][0]) if q+1<len(L) else DUR
    if o and i in sec and i in('d1','f1','x2','b2','c1','e1','g3'): pass
    seg.append((a if q else 0,b,*(o or (.5,.5))))
wipe=[sec[i] for i in W];strong=[b for b in beats if round((b-hit)/B)%4==0]
json.dump(dict(dur=DUR,seg=seg,sh=SH,wipe=wipe,beats=beats,strong=strong,off=OFF,hit=snap(hit),cuts=[s[0] for s in SH],S=S,E=E,sec=sec,R=1,lines=[(c,S[i],E[i]) for i,_,c,_,_ in L]),open('work/plansell.json','w'))
if __name__=='__main__': print('dur',DUR,'offset',round(OFF,2),'hit',round(hit,2),'shots',len(SH));print({k:round(v,2) for k,v in S.items()});print([round(b-a,2) for a,b,*_ in SH])
