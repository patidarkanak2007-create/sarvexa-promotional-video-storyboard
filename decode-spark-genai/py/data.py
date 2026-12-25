import json,os
T=dict(a=3.0,b=7.8,c=10.8,d=13.8,e=19.2,f=25.2,g=29.4,h=35.4)
S=json.load(open('vo.json')) if os.path.exists('vo.json') else [dict(s=s,d=d) for s,d in((.8,5.3),(8,3.2),(13.9,4.9),(19.5,5.4),(26.5,4.2))]
M=['सोचिए,|आपकी एक|छोटी सी|Idea से / एक पूरी|नई दुनिया|बन सकती है!','Welcome|to the World|of / Generative AI.','Create|stunning|AI Images, / Videos,|Graphics / और Creative|Content.','Explore|AI Prompt|Engineering, / ChatGPT|और Creative|AI Tools.','Turn Your|Imagination / Into|Creation|with / Decode Spark!']
caps=[]
for n,(v,m) in enumerate(zip(S,M)):
    g=[[w for w in p.strip().split('|')] for p in m.split('/')];fl=[w for p in g for w in p]
    ts=v.get('w')
    if not ts:
        tot=sum(len(w)+2 for w in fl);c=0;ts=[]
        for w in fl:ts.append(round(v['s']+v['d']*c/tot,2));c+=len(w)+2
    k=0
    for j,p in enumerate(g):
        w=[dict(t=x,s=ts[k+i]) for i,x in enumerate(p)];k+=len(p)
        caps.append(dict(s=round(w[0]['s']-.08,2),e=round(ts[k]-.08 if k<len(ts) else v['s']+v['d']+.35,2),w=w))
json.dump(dict(T=T,beat=.6,b2=2.4,b3=4.2,caps=caps),open('www/data.json','w'),ensure_ascii=False)
