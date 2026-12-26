import json,numpy as np
R=json.load(open('al.json'))+json.load(open('al2.json'))
G=lambda i,c,lo=0,hi=99:next(r[7] for r in R if r[0]==i and r[1]==c and lo<=r[4]<=hi)
lead=lambda p,n,s=.8:[p[0]-round((n-k)*s) for k in range(n)]+p
tail=lambda p,n,s=.8:p+[p[-1]+round((k+1)*s) for k in range(n)]
# name: clip, path (source frame for each 30 fps output frame), silent lead frames
S={'c0':('10149181',tail(G(0,'10149181'),4),0),'e2':('10515023',tail(lead(G(2,'10515023'),5),4),5),'c3':('11194551',G(3,'11194551',4,5),0),
'cp':('11194551',list(range(int(16.2*24),int(16.2*24)+15)),0),'e5':('10515020',lead(G(5,'10515020'),14),14),'t6':('10271743',tail(G(6,'10271743'),4),0),
'e7':('10515026',tail(G(7,'10515026'),4),0),'t8':('10271743',tail(G(8,'10271743'),4),0),'e9':('10515022',tail(G(9,'10515022'),4),0),'t10':('10271743',tail(json.load(open('al3.json'))[0][7],11),0)}
for k,(c,p,l) in S.items():print(k,c,p[0],p[-1],len(p))
