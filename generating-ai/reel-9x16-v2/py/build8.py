import json,os,glob
T=[0,3.0,5.25,10.5,10.5,10.5,17.5,21.75,24.75];end=33.5
q=dict(grab=1.5,ready=4.75,sw=7.8,on=8.85,course=11.72,proj=15.0,cls=18.1,onl=19.45,sup=21.75,sup2=22.7,call=28.23,card=27.95)
o=json.load(open('w6/data.json'))['caps'];caps=[]
for c in o:
    d=0 if c['s']<10.5 else -8 if c['s']<23 else -10
    caps.append(dict(s=round(c['s']+d,2),e=round(min(c['e']+d,99),2),w=[dict(t=w['t'],s=round(w['s']+d,2)) for w in c['w']]))
E=[[('तो AI के इस',24.95),('नए दौर में',26.06)],[('पीछे',26.8),('मत रहिए',27.16)]]
for i,g in enumerate(E):caps.append(dict(s=g[0][1],e=(E[i+1][0][1] if i+1<len(E) else q['card']),w=[dict(t=t,s=s) for t,s in g]))
json.dump(dict(T=T,q=q,end=end,caps=caps),open('w8/data.json','w'),ensure_ascii=False)
V=json.load(open('vo6.json'));S=[0,0,0,-8,-10,-14.5];json.dump([dict(v,s=v['s']+d) for v,d in zip(V[:6],S)],open('vo8.json','w'))
P=dict(a=[('1_full',24,126)],b=[('2_full',42,126)],g=[('5_full',12,108)],h=[('6_225_0',2,22),('6_30_20',120,19),('6_30_20',195,19)],j=[('7_full',12,102)],n=[('9_175_0',166,72)],k=[('9_280_0',2,86)],o=[('9_175_0',237,-72),('9_175_0',166,72)])
F0=dict(a=0,b=126,g=252,h=360,j=420,n=522,k=594,o=660);RG={}
for n,Z in P.items():
    os.makedirs(f'w8/clip/{n}',exist_ok=True);f=F0[n]
    for r,s,m in Z:
        for i in range(abs(m)):
            k=s+(i if m>0 else -i);p=f'ct/up/{r}_{k}.jpg';assert os.path.exists(p),p
            d=f'w8/clip/{n}/{f}.jpg';os.path.lexists(d) and os.remove(d);os.symlink(os.path.abspath(p),d);f+=1
    RG[n]=[F0[n],f-1]
for f in range(108):
    d=f'w8/clip/g/{252+f}.webp';os.path.lexists(d) and os.remove(d);os.symlink(os.path.abspath(f'w6/clip/g/{444+f}.webp'),d)
json.dump(RG,open('w8/rg.json','w'));print(RG,[ (c['s'],c['e']) for c in caps])
# native-speed proof: a and b must use the same source frames as the 16:9 cut
for n in 'ab':
    for f in range(*RG[n]):assert os.path.realpath(f'w8/clip/{n}/{f}.jpg')==os.path.realpath(f'w6/clip/{n}/{f}.jpg'),(n,f)
