# find frames where the two neighbouring keyframes disagree (fast hands) and matte those directly
import sys;sys.argv=['x']
import comp13 as c,numpy as np,json
o={}
for n in 'agjb':
    K=c.keys(n);r=[]
    for i in range(c.N[n]):
        if i in K:continue
        a=max(k for k in K if k<i);b=min(k for k in K if k>i);d=abs(c.warp(n,i,a)-c.warp(n,i,b));lo,hi=(0,655) if n=='a' and i<71 else (0,478) if n=='j' else (40,520) if n=='g' else (0,718)
        r.append((float((d[lo:hi]>90).sum()),i))
    r.sort(reverse=True);o[n]=sorted(i for v,i in r if v>500)[:200];print(n,len(o[n]),[(int(v),i) for v,i in r[:6]],flush=True)
json.dump(o,open('k2.json','w'))
