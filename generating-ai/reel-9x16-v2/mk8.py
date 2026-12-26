import json,re
s=open('w5/main.js').read()
def R(a,b,n=1):
    global s;assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
i=s.index("const RG={");j=s.index(";",i);s=s[:i]+"const RG="+open('w8/rg.json').read()+s[j:]
R("Math.round(t*30),RG","Math.floor(t*24+.01),RG")
F=lambda x:f"left:{-round((x-101.25)*5.3333)}px;top:0;width:3413px;height:1920px"
R("'left:-100px;top:0;width:1280px;height:1920px');shade(A","'"+F(312)+"');shade(A")
R("'left:-190px;top:0;width:1493px;height:1920px'","'"+F(287)+"'")
R("GX='left:0;top:0;width:1080px;height:1594px'","GX='left:-877px;top:0;width:2834px;height:1594px'")
# no photo cards: the collage and certificate boards go away
a=s.index("/* C: one line");b=s.index("/* G: orbit */");s=s[:a]+s[b:]
a=s.index("/* H: projects */");b=s.index("/* M: six months");s=s[:a]+"""/* H: students at work, full screen */
const Hh=S(NV),hv=[0,1,2].map(i=>Clip(Hh,'h',i?`left:${[0,-700,-1750][i]}px;top:0;width:2851px;height:1920px`:'left:-290px;top:0;width:1659px;height:1920px'));shade(Hh,900,1920);
const hT=glass(Hh,50,1090,980,400,90);hT.innerHTML=`<div class="abs h" style="left:0;top:64px;width:980px;text-align:center;font-size:108px;line-height:1.2;letter-spacing:0;white-space:nowrap"><span style="color:${GD}">असली</span> PROJECTS</div><div class=abs id=hsub style="left:0;top:232px;width:980px;text-align:center;font-weight:800;font-size:84px;line-height:1.2">Practical अनुभव</div>`;
"""+s[b:]
a=s.index("/* M: six months");b=s.index("/* K: certificate */");s=s[:a]+"""/* M: six months, live online */
const M=S(NV),mj=Clip(M,'j','"""+F(320)+"""');shade(M,900,1420);$(M,'div','abs',`left:0;top:1325px;width:1080px;height:595px;background:linear-gradient(#0d1258,#0a0a34);${rad}60px 60px 0 0`);
const mg=[0,1].map(i=>{const e=glass(M,i?560:60,1010,460,390,84);e.innerHTML=i?`<div style="display:grid;justify-items:center;padding-top:58px;gap:26px">${ico('live',180,'#ffb27a')}<div style="font-weight:800;font-size:72px;line-height:1;white-space:nowrap">Live Online</div></div>`:`<div class="abs h" id=mnum style="left:0;top:46px;width:460px;text-align:center;font-size:270px;line-height:.86">6</div><div class=abs style="left:0;top:272px;width:460px;text-align:center;font-weight:800;font-size:84px;line-height:1.1">महीने</div>`;return e});
"""+s[b:]
a=s.index("/* K: certificate */");b=s.index("/* J: support */");s=s[:a]+s[b:]
R("/* I: end card */","""const jc=$(J,'div','abs h',`left:110px;top:1408px;width:860px;padding:26px 0 8px;text-align:center;${rad}50px;background:${OR};font-size:62px;line-height:1.1;letter-spacing:0;white-space:nowrap;box-shadow:0 20px 50px rgba(2,3,40,.5)`,'+ Completion Certificate');
/* Q: he looks up and smiles while the presenter speaks */
const Qq=S(NV),Qv=Clip(Qq,'k','left:-170px;top:0;width:1472px;height:1920px');shade(Qq,900,1920);
/* I: end card */""")
R("'left:-32px;top:0;width:1144px;height:1943px'","'left:-100px;top:-40px;width:1280px;height:1920px'")
R("line-height:1.15;white-space:nowrap','अभी Call करें'","line-height:1.15;white-space:nowrap','आज ही Call करें'");R("font-size:150px;letter-spacing:0;line-height:1.15","font-size:124px;letter-spacing:0;line-height:1.3")
R("typ(k1.tx,'क्या AI मेरी job ले लेगा?',L(.3,1,P(t,0,.95)))","typ(k1.tx,'क्या AI मेरी job ले लेगा?',L(.3,1,P(t,.2,2.2)))")
R("Bv.style.transform=`scale(${1+.1*(1-out(P(u,0,.5)))+.01*u})`;","");R("Av.style.transform=`scale(${1.02+.012*t})`;","")
a=s.index("if(vis(Cc,N==3");b=s.index("if(vis(Gg,N==5");s=s[:a]+s[b:]
a=s.index("if(vis(Hh,N==5");b=s.index("if(vis(J,N==7");s=s[:a]+"""if(vis(Hh,N==5&&t>=q.proj)){const v=t-q.proj,k=v<22/24-.005?0:v<41/24-.005?1:2;hv.forEach((e,i)=>{if(vis(e,i==k)){e.at(t);e.style.transform=`scale(${1.02+.03*v})`;e.style.transformOrigin=['620px','1240px','2290px'][i]+' 800px'}});const p=pop(v,.12);hT.style.transform=`translateY(${(1-p)*500}px)`;slam(hT.lastChild,v,1.15,1.4)}
if(vis(M,N==6)){mj.at(t);const p=pop(t,q.cls-.1);vis(mg[0],t>=q.cls-.1);mg[0].style.transform=`translateY(${Math.sin(t*2)*7}px) scale(${.5+.5*p})`;mnum.textContent=Math.min(6,1+Math.floor(P(t,q.cls-.1,q.cls+.4)*5.01));vis(mg[1],t>=q.onl);const r=pop(t,q.onl);mg[1].style.transform=`translate(${(1-r)*500}px,${Math.sin(t*2+1)*7}px)`}
"""+s[b:]
R("jb.style.transform=`translateY(0)`}","slam(jc,v,1.5,1.4)}\nif(vis(Qq,N==8&&t<q.card)){Qv.at(t);Qv.style.transform=`scale(${1.02+.012*u})`}")
R("if(vis(I,N==8)){Iv.at(t);","if(vis(I,N==8&&t>=q.card)){const u=t-q.card+.15;Iv.at(t);")
R("const b=16*P(u,.75,1.3);Iv.style.filter=b?`blur(${b}px) brightness(${1-.015*b})`:''","Iv.style.filter='blur(14px) brightness(.42) saturate(.8)';Iv.style.transform='scale(1.08)'")
R("[3,5,7].forEach(i=>{const p=P(t,T[i]-.18,T[i]+.24)","[T[3],q.card].forEach(x=>{const p=P(t,x-.18,x+.24)")
R("[T[2],T[6],q.sup]","[T[2],q.proj,T[6],q.sup,T[8]]")
R("lt=N==3||N==4||(N==5&&t>=q.proj)||(N==7&&t<q.sup)","lt=false");R("!!g&&N<8","!!g")
R("const {bst,ptx,mnum,arc,jn}=window,PT='Majestic mountain landscape at sunrise',drift=(a,t)=>a.forEach((e,i)=>e.style.transform=`translate(${Math.sin(t*.9+i*2)*10}px,${Math.cos(t*.8+i)*12}px) rotate(${e.r+Math.sin(t*.7+i)*1.2}deg)`);","const {bst,mnum,arc,jn}=window;")
R("Jv=Clip(J,'n','left:-100px;","Jv=Clip(J,'n','left:-60px;")
R("il=$(I,'div','abs',`left:90px","Id=$(I,'div','abs','left:0;top:1450px;width:1080px;height:470px;background:linear-gradient(transparent,#030a2e 35%)'),il=$(I,'div','abs',`left:90px")
open('w8/main.js','w').write(s)
