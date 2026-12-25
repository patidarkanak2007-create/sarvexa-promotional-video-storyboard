# picks takes, builds timeline from the real voice lengths and word times
import json,glob,numpy as np,soundfile as sf
A=json.load(open('asr_f.json'));P=json.load(open('pick.json'))  # line -> file
def trim(f):
    x,s=sf.read(f);x=x[:int(1.62*s)] if 'fc_04' in f else x;r=np.sqrt(np.convolve(x*x,np.ones(480)/480,'same'));i=np.where(r>.012*max(1,r.max()/.2)**0)[0];a=max(0,i[0]-int(.03*s));b=min(len(x),i[-1]+int(.12*s));y=x[a:b].copy();n=int(.02*s);y[:n]*=np.linspace(0,1,n);y[-n:]*=np.linspace(1,0,n);return y,s,a/s
M=['सोचिए,|आपकी एक|छोटी सी|Idea से / एक पूरी|नई दुनिया|बन सकती है!','Welcome|to the World|of / Generative AI.','Create|stunning|AI Images, / Videos,|Graphics / और Creative|Content.','Explore|AI Prompt|Engineering, / ChatGPT|और Creative|AI Tools.','और सबसे|खास बात!','Decode Spark|में कोर्स|पूरा करने के बाद / आपको मिलता है / आपका Course|Completion|Certificate,','जो आपके|सीखे हुए Skills|को दर्शाता है।','सिर्फ इतना ही नहीं, / Decode Spark|आपको देता है / 100%|Job Support,','ताकि आप|अपने Career की / अगली मंजिल तक|पहुँच सकें।','क्योंकि हमारा उद्देश्य / सिर्फ आपको|कोर्स सिखाना नहीं, / बल्कि आपके|बेहतर भविष्य / की दिशा में|आपका साथ|देना है!']
K=json.load(open('anchors.json')) # per line: spoken start (s, in file) for each caption word group; null = interpolate
V=[];C=[];U=.6;cl=lambda x:np.ceil(round(x/U,4))*U
clip=[trim(P[str(n)]) for n in range(11)];dur=[len(y)/s for y,s,_ in clip]

T=dict(a=3.0,b=7.8);st=[.7]
if .7+dur[0]>7.7:T['b']=cl(.7+dur[0]+.1)
T['c']=round(T['b']+3.0,2);st.append(T['b']+.2);s2=max(T['c']+.1,st[1]+dur[1]+.25);st.append(s2)
E=cl(max(T['c']+7.2,s2+dur[2]+.3));T['d']=round(T['c']+cl((E-T['c'])*.46),2);T['e']=E
st.append(E+.25);T['f']=cl(max(E+6,st[3]+dur[3]+.2));T['f2']=T['f']+2.4;T['i']=T['f2']+3.0
s=T['i']+.45;st.append(s);s+=dur[4]+.35;st.append(s);s+=dur[5]+.12;st.append(s);T['j']=cl(s+dur[6]+.5)
s=T['j']+.25;st.append(s);T['k']=cl(s+dur[7]+.25);s=T['k']+.05;st.append(s);T['l']=cl(s+dur[8]+.35);s=T['l']+.1;st.append(s);T['m']=cl(s+dur[9]+.5)
T['n']=T['m']+2.4;T['g']=T['n']+3.6;st.append(T['g']+.75);T['h']=T['g']+8.4
T={k:round(float(v),2) for k,v in T.items()}
for n in range(11):
    y,sr,off=clip[n];sf.write(f'tts/final_{n}.wav',y,sr);V.append(dict(f=f'tts/final_{n}.wav',s=round(st[n],3),d=round(dur[n],3)))
    if n>9:continue
    g=[[w for w in p.strip().split('|')] for p in M[n].split('/')];fl=[w for p in g for w in p];a=K[str(n)];assert len(a)==len(fl),(n,len(fl),len(a))
    ts=[round(st[n]+max(0,x-off),2) for x in a];k=0
    for p in g:
        w=[dict(t=x,s=ts[k+i]) for i,x in enumerate(p)];k+=len(p);C.append(dict(s=round(w[0]['s']-.08,2),e=round(ts[k]-.08 if k<len(ts) else st[n]+dur[n]+.3,2),w=w))
for a,b in zip(C,C[1:]):a['e']=min(a['e'],b['s'])
wd=T['f']-T['e'];b2=2.4;b3=round(cl(wd*.68-.01),2)
cap=lambda n,t:[w['s'] for c in C for w in c['w'] if w['t']==t][n]
json.dump(dict(T=T,beat=.6,b2=b2,b3=b3,sp=json.load(open('sp.json')),cw=cap(0,'आपका Course'),jw=cap(0,'100%'),caps=C),open('w2/data.json','w'),ensure_ascii=False);json.dump(V,open('vo2.json','w'))
print(T,'b3',b3);print([(round(x,2),round(x+d,2)) for x,d in zip(st,dur)])
