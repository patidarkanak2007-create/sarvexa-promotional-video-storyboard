# 9:16 creator-style reel: timeline + footage slots -> work/planreel.json
import json
import plan as P0
from sell_lines import L,R
F=30;B=P0.B;D=json.load(open('tts/sell/dur.json'));T={i:c for i,_,c,_,_ in L}
T.update(r1='रुकिए! Scroll मत कीजिए।',r2='VLSI सीखना है, पर समझ नहीं आ रहा शुरू कहाँ से करें?',r3='तो Decode Spark का VLSI Developer और Chip Design Course देखिए!',r4='और सिर्फ Theory नहीं, Practical Learning भी!')
O=[('r1',.12),('r2',.2),('r3',.25),('c0',.3),('c1',.06),('c2',.05),('c3',.05),('d1',.15),('d2',.05),('d3',.05),('e1',.15),('e2',.05),('r4',.2),('f1',.25),('f2',.06),('g1',.22),('g2',.08),('g3',.15),('o1',.35),('o2',.15),('o3',.12),('o4',.3),('x1',.25),('x2',.25),('x3',.15)]
n=0;S={};E={}
for i,g in O: n+=g;S[i]=n;n+=D[i];E[i]=n
DUR=round((n+1.8)*F)/F;OFF=P0.drop-S['r3']
beats=[float(t) for t in P0.ph+B*P0.np.arange(0,400)-OFF if 0<=t<DUR];snap=lambda t:min(beats,key=lambda b:abs(b-t))
# slot: T top half, B bottom half, F full, C circle | clip, second, zoom, cx, cy, mirrored, speed
c=lambda s,f,t,z=1.0,x=.5,y=.5,m=0,v=1.0:(s,f,t,z,x,y,m,v)
G='u10271738'
SC=[('r1',0,'stop',[c('B',G,1.9,1,.52,.5)]),('r2',0,'q',[c('F','9198259',4.6,1,.52)]),('r2',2.1,'q2',[c('F','9198446',2,1,.60)]),('r3',0,'logo',[c('B',G,.2,1,.52)]),('r3',2.0,'course',[c('C',G,9.4,1.25,.50,.35)]),
('c0',0,'kit',[]),('d1',0,'code',[c('F','31155915',1.6,1,.83)]),('d3',0,'wave',[c('B','u10220594',9,1.1,.45,.45)]),('e1',0,'chip',[c('T','3d',0),c('B','u6754834',14)]),('e2',0,'phys',[c('T','3d',2.0),c('B','u6754834',37)]),
('r4',0,'prac',[c('T','31003345',4,1.35,.64,.52),c('B','9198446',8,1,.6)]),('f1',0,'cert',[c('T','ct',4.0,1,.36),c('B',G,10.0,1,.52)]),('g1',0,'job',[c('B','u8061455',5.0,1,.5,.3)]),('g3',0,'three',[c('T','7581162',.3,1,.55)]),
('o1',0,'offer',[]),('o4',0,'call',[c('B','u4332771',1.4,1,.45)]),('x1',0,'enroll',[c('F',G,.7,1,.52)]),('x2',0,'end',[c('M',G,10.6,1,.42,.5,0,.36)])]
st=[0]+[snap(S[i]+o-.12) for i,o,_,_ in SC[1:]]+[DUR];SH=[(a,b,name,sl) for (_,_,name,sl),a,b in zip(SC,st,st[1:])];Z={s[2]:s[0] for s in SH}
json.dump(dict(dur=DUR,S=S,E=E,Z=Z,sh=SH,beats=beats,off=float(OFF),lines=[(T[i],S[i],E[i],i) for i,_ in O]),open('work/planreel.json','w'))
if __name__=='__main__': print(DUR,OFF);print({s[2]:(round(s[0],2),round(s[1]-s[0],2)) for s in SH})
