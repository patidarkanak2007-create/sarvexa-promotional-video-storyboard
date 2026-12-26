// Every frame is a pure function of time: renderAt(seconds).
const $=(h,p=document.body)=>{const d=document.createElement('div');d.innerHTML=h;const e=d.firstElementChild;p.appendChild(e);return e};
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,k)=>a+(b-a)*k,P=(t,a,d)=>cl((t-a)/d);
const out=x=>1-Math.pow(1-x,4),io=x=>x<.5?8*x**4:1-Math.pow(-2*x+2,4)/2,back=x=>{const c=1.9;return x<=0?0:x>=1?1:1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const spring=x=>x<=0?0:1-Math.exp(-7*x)*Math.cos(11*x);
const css=(e,s)=>Object.assign(e.style,s);
const {T,Q}=SYNC;                                  // scene starts on the beat (120 BPM) and word times, from sync.js
const W=location.search.includes('wide');         // 16:9 layout: words on a navy-purple panel, footage beside it
if(W)document.documentElement.classList.add('wide');
const NS=T.length-1,VW=W?1920:1080,VH=W?1080:1920;
const K4=new Set(location.search.includes('k4')?['resume','call','write','worry','ask','ask2','desk','bright','office']:[]);
const pend=[];
const clip=(e,name,f)=>{const n=String(1+Math.max(0,Math.min(N[name]-1,Math.floor(f)))).padStart(3,'0');const u=`${K4.has(name)?'clips4k':'clips'}/${name}/${n}.jpg`;if(e._u!==u){e._u=u;const i=new Image();i.src=u;pend.push(i.decode().then(()=>{e._i=i;e.style.backgroundImage=`url(${u})`}))}};
const WY={ask:30,ask2:30,write:32,worry:42,study:28,bright:42,talk:24,resume:42,mock:24,call:12,desk:34,five:30,grads:30};
const N={bright:90,type:75,win:170,office:240,talk:120,write:80,worry:70,ask:100,ask2:65,home:60,mock:50,five:60,girl:150,grads:110,campus:75,group:75,study:75,code:65,keys:75,coder:130,desk:170,team:170,resume:60,call:50,shake:50};
const words=(txt,o='')=>txt.split(' ').map(w=>w=='/'?'<br>':`<span class=w><i>${w.replace(/\*(.+?)\*/,'<span class=o>$1</span>')}</i></span>`).join(' ');
const rise=(e,t,a,st=.08)=>e.querySelectorAll('.w>i').forEach((w,i)=>{const k=out(P(t,a+i*st,.55));w.style.opacity=k>0?1:0;w.style.transform=`translateY(${(1-k)*150}%) rotate(${(1-k)*7}deg)`});
const S=[];for(let i=0;i<NS;i++)S.push($('<div class="s sc"></div>'));
// 16:9: [x, y, scale] of the words of each scene; scenes not listed here are drawn full width
const WL={0:[40,-560,.84],1:[40,-560,.84],3:[56,-466,.86],4:[56,-282,.8],6:[60,-226,.74],8:[56,-640,.86],9:[56,-640,.86],10:[40,-560,.84]};
if(W)S.forEach((s,i)=>{if(WL[i]){s.classList.add('split')}});
const cut=(p,t,list)=>{                          // list: [clip,start,zoomFrom,zoomTo]
  list.forEach((c,i)=>{const n=list[i+1]?list[i+1][1]:1e9,on=t>=c[1]&&t<n+.001;c.e||(c.e=$('<div class=f></div>',p),p.insertBefore(c.e,p._top||p.firstChild));c.e.style.display=on?'':'none';if(!on)return;
  const u=t-c[1],k=i?out(P(u,0,.4)):1;clip(c.e,c[0],u*30);const z=W?[1.05,1.12]:[c[2],c[3]];if(W)c.e.style.backgroundPosition=`50% ${WY[c[0]]??30}%`;c.e.style.transform=`scale(${lerp(z[0],z[1],P(u,0,4))+(1-k)*.1}) rotate(${Math.sin(t*1.7+i)*.15}deg) translate(${(W?0:c[6]||0)+Math.sin(t*1.1+i*2)*.3}%,${(W?0:c[5]||0)+Math.sin(t*1.5+i)*.25}%)`;c.e.style.filter=`${c[4]||''} blur(${(1-k)*8}px)`})};
const logo=(p,s)=>$(`<div class=logo style="${s}">${['arc','D','tri','ecode','spark','star'].map(x=>`<img src=logo_${x}.png>`).join('')}</div>`,p);
const drawLogo=(l,t)=>{const [arc,D,tri,ec,sp,st]=l.children;
  let k=back(P(t,0,.5));css(D,{transform:`translateX(${(1-k)*-14}%)`,opacity:P(t,0,.15)});
  k=back(P(t,.2,.45));css(tri,{transform:`scale(${k})`,transformOrigin:'8% 48%'});
  k=out(P(t,.3,.6));ec.style.clipPath=`inset(0 ${(1-k)*73}% 0 27%)`;ec.style.transform=`translateX(${(1-k)*-5}%)`;
  k=io(P(t,.55,.6));arc.style.clipPath=`inset(0 ${(1-k)*80}% 0 0)`;
  // the star rides the arc to its place
  const q=k,x=lerp(-57,0,q),y=lerp(16,0,q)-Math.sin(q*Math.PI)*7;css(st,{opacity:P(t,.5,.1),transform:`translate(${x}%,${y}%) scale(${.4+.6*q+.45*Math.max(0,Math.sin(P(t,1.12,.45)*Math.PI))}) rotate(${(1-q)*-220}deg)`,transformOrigin:'85% 18.5%'});
  k=back(P(t,.85,.5));css(sp,{transform:`translateY(${(1-k)*22}%)`,opacity:P(t,.85,.2)})};
const star='M0-100C10-32 32-10 100 0 32 10 10 32 0 100-10 32-32 10-100 0-32-10-10-32 0-100Z';
const wipe=$(`<svg class=a style="inset:0;z-index:50" width=${VW} height=${VH} viewBox="${-VW/2} ${-VH/2} ${VW} ${VH}"><path d="${star}" fill="#ffc94d"/><path d="${star}" fill="#fff"/></svg>`);
const grain=$('<div class=s style="background:url(grain.jpg);mix-blend-mode:overlay;opacity:.16;z-index:30"></div>');
const flash=$('<div class=s style="background:#fff;z-index:49;pointer-events:none"></div>');
const I={web:'<circle cx=12 cy=12 r=9 /><path d="M3 12h18M12 3c5 5 5 13 0 18M12 3c-5 5-5 13 0 18"/>',mail:'<rect x=3 y=5 width=18 height=14 rx=3 /><path d="m4 7 8 6 8-6"/>',pin:'<path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.500C5 14.800 12 21 12 21Z"/><circle cx=12 cy=9.500 r=2.500 />',cal:'<rect x=4 y=5 width=16 height=15 rx=3 /><path d="M4 10h16M8 3v4M16 3v4"/>',vid:'<rect x=3 y=6 width=12 height=12 rx=3 /><path d="m15 11 6-3v8l-6-3"/>',doc:'<path d="M6 3h8l4 4v14H6zM9 12h6M9 16h6M9 8h2"/>',mic:'<rect x=9 y=3 width=6 height=11 rx=3 /><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',bag:'<rect x=3 y=8 width=18 height=12 rx=3 /><path d="M9 8V5h6v3M3 13h18"/>',code:'<path d="m8 7-5 5 5 5M16 7l5 5-5 5M13.500 5l-3 14"/>',bar:'<path d="M5 20v-7M12 20V5M19 20V9"/>',ai:'<path d="M12 3c.8 5 4 8.200 9 9-5 .8-8.200 4-9 9-.8-5-4-8.200-9-9 5-.8 8.200-4 9-9Z"/>',sh:'<path d="M12 3 5 6v6c0 4.500 3 7.500 7 9 4-1.500 7-4.500 7-9V6z M9 12l2.200 2.200L15.200 10"/>',ph:'<path d="M5 4h4l2 5-2.500 1.500a11 11 0 0 0 5 5L15 13l5 2v4a1.500 1.500 0 0 1-1.500 1.500A15.500 15.500 0 0 1 3.500 5.500 1.500 1.500 0 0 1 5 4Z"/>',ok:'<path d="m5 12.500 4.500 4.500L19 7.500"/>'};
const ic=(n,s='')=>`<div class=ic style="${s}"><svg viewBox="0 0 24 24">${I[n]}</svg></div>`;
const wm=$('<div id=wm class=a style="z-index:40"></div>');logo(wm,'left:0;top:0;width:250px');
const top_=(p,h)=>{const e=$(`<div class="s ct">${h}</div>`,p);p._top=e;const w=WL[S.indexOf(p)];if(W&&w){e.style.transform=`translate(${w[0]}px,${w[1]}px) scale(${w[2]})`;p.insertBefore($('<div class=panel></div>'),e);p._top=p.querySelector('.panel')}return e};

// 1 hook: the interviewer looks straight at the viewer
S[0].l=[['ask',0,1.28,1.36,'contrast(1.06) saturate(1.05)',4],['ask',Q.h1,2.0,2.12,'contrast(1.08) saturate(1.05)',15.5]];
const shade='<div class="s scr" style="background:linear-gradient(180deg,rgba(16,8,52,.35),rgba(16,8,52,0) 24%,rgba(16,8,52,0) 48%,rgba(16,8,52,.9) 88%)"></div>';
const h1=top_(S[0],`${shade}<div class="a pov" style="left:64px;top:216px;background:#fff;border-radius:18px;padding:12px 28px 17px;font-size:42px;font-weight:800">POV: aapka interview</div><div class="a h" style="left:64px;top:1290px;font-size:104px">Degree toh<br>theek hai...</div><div class="a h" style="left:64px;top:1240px;font-size:172px">${words('Kaam / *kya* / *aata* *hai?*')}</div>`);
S[1].l=[['worry',0,1.25,1.4,'grayscale(.6) contrast(1.1) brightness(.88)',3],['write',Q.v,1.2,1.32,'grayscale(.6) contrast(1.1) brightness(.88)']];
const h1b=top_(S[1],`${shade}<div class="s scr" id=vig style="background:radial-gradient(circle at 50% 42%,rgba(0,0,0,0) 34%,rgba(0,4,20,.8))"></div><div class="a h" style="left:64px;top:1330px;font-size:150px">${words('Chup ho / *jaate* *ho?*')}</div><div class="a h" style="left:64px;top:1290px;font-size:128px">${words('Ye video / *poora* / *dekhna.*')}</div><div class=a id=en style="left:64px;top:1712px;color:#fff;font-size:42px;font-weight:700">Sahi jawab end mein hai</div>`);
// 2 orbit
S[2].classList.add('lt');S[2].l=[['win',0,1.2,1.26,'brightness(1.3) saturate(.9) blur(9px)']];$('<div class=s style="background:radial-gradient(circle at 50% 42%,rgba(255,255,255,.72),rgba(255,255,255,.42) 60%,rgba(255,255,255,.6))"></div>',S[2]);
const orb=(p,cy,R,items,ry=.3)=>{const sv=$(`<svg class=a style="inset:0" width=1080 height=1920>${R.map((r,i)=>`<ellipse cx=540 cy=${cy} rx=${r} ry=${r*ry} fill=none stroke="${i%2?'#ff7300':'#00154f'}" stroke-opacity=".28" stroke-width=3 stroke-dasharray="4 16" stroke-linecap=round transform="rotate(${i%2?9:-3} 540 ${cy})"/>`).join('')}</svg>`,p);
  const c=items.map((n,i)=>{const e=$(`<div class=chip>${n[1]?`<em style="mask-image:url(icon/${n[1]}.svg)${i%3==1?';background:#ff7300':''}"></em>`:''}${n[0]}</div>`,p);return e});
  return (t,k)=>{sv.style.opacity=k;c.forEach((e,i)=>{const a=i/items.length*6.283+t*.62,r=R[0]*lerp(.2,1,back(k)),tl=-.05;const x=Math.cos(a)*r,y=Math.sin(a)*r*ry,z=Math.sin(a),X=540+x*Math.cos(tl)-y*Math.sin(tl),Y=cy+x*Math.sin(tl)+y*Math.cos(tl),s=(.68+.28*(z+1)/2)*k;
   css(e,{transform:`translate(${X}px,${Y}px) translate(-50%,-50%) scale(${s})`,zIndex:z>0?30:5,filter:`blur(${z<-.2?(-z)*2.4:0}px)`,opacity:lerp(.5,1,(z+1)/2)*cl(k*1.5)})})}};
const s2=$('<div class="s s2"></div>',S[2]);const orbit=orb(s2,800,[418,452],[['Python','python'],['Java','openjdk'],['React','react'],['Docker','docker'],['SQL'],['Git','git'],['Linux','linux'],['AWS'],['Power BI']],1.2);
const L2=logo(s2,'left:240px;top:592px;width:600px;z-index:20');
const c2=$(`<div class="a c h" style="top:1440px;color:var(--n);font-size:112px;z-index:31">${words('*IT* Coaching')}</div>`,s2),c2b=$(`<div class="a c" style="top:1580px;font-size:58px;z-index:31">${words('Mhow & Indore')}</div>`,s2);
// 3 glass widgets
S[3].l=[['study',0,1.32,1.24,'brightness(1.12)',5],['bright',Q.on-.1,1.3,1.35,'brightness(1.04)',0,6],['talk',Q.wk,1.3,1.38,'brightness(1.05)',-9]];
const g3=top_(S[3],`<div class="s scr" style="background:linear-gradient(180deg,rgba(16,8,58,0) 30%,rgba(16,8,58,.82) 58%,rgba(16,8,58,.9))"></div><div class="a h" style="left:64px;top:752px;font-size:112px">${words('Seekho *apne* / *tareeke* *se*')}</div>
<div class=g style="left:60px;top:1010px;width:468px;height:330px">${ic('pin')}<b style="margin-top:22px">Classroom</b><small>Mhow &amp; Indore</small></div>
<div class=g style="left:552px;top:1010px;width:468px;height:330px">${ic('vid')}<div class=a id=live style="right:32px;top:46px;background:#e8142c;border-radius:20px;padding:6px 20px 9px;font-size:30px">LIVE</div><b style="margin-top:22px">Online class</b><small>Ghar baithe</small></div>
<div class=g style="left:60px;top:1364px;width:960px;height:270px"><div style="display:flex;gap:26px;align-items:center">${ic('cal')}<div><b>Weekday + Weekend</b><small>Dono batches</small></div></div><div id=days style="display:flex;gap:15px;margin-top:24px">${[...'MTWTFSS'].map(d=>`<span style="flex:1;height:78px;border-radius:24px;display:flex;align-items:center;justify-content:center;font-size:38px;font-weight:800">${d}</span>`).join('')}</div></div>`);
// 4 courses
S[4].l=[['office',0,1.15,1.22,'brightness(1.08)'],['win',Q.k[2]-.1,1.05,1.16,'brightness(1.08)']];
const C4=[['Full Stack','MERN + real web apps','code',Q.k[0]],['Data Science &amp; AI','Python, ML, NLP','bar',Q.k[1]],['Generative AI','LLMs, RAG, LangChain','ai',Q.k[2]],['Cyber Security','Ethical hacking, SOC','sh',Q.k[3]]];
const g4=top_(S[4],`<div class="s scr" style="background:linear-gradient(180deg,rgba(16,8,58,0) 15%,rgba(16,8,58,.66) 32%,rgba(16,8,58,.78))"></div>${C4.map((c,i)=>`<div class="g q" style="left:60px;top:${430+i*262}px;width:960px;height:236px;display:flex;align-items:center;gap:34px">${ic(c[2],'width:132px;height:132px;border-radius:38px;transform:scale(1)')}<div style="flex:1"><b style="font-size:64px">${c[0]}</b><small style="font-size:36px">${c[1]}</small></div><div style="text-align:center;line-height:1"><b style="font-size:76px;color:#ffc94d">6</b><small style="font-size:28px">months</small></div></div>`).join('')}
<div class=a id=n18 style="left:0;right:0;top:560px;text-align:center;color:#fff"><div style="font-size:470px;font-weight:800;letter-spacing:-.07em;line-height:.9" class=o>18</div><div class=h style="font-size:96px">Professional Courses</div></div>
<div class=a id=mq style="left:0;top:1270px;width:3000px">${[['Java Full Stack','DevOps','AWS','Azure','Power BI','Snowflake'],['Data Analytics','Agentic AI','UI/UX','MLOps','Oracle DBA','dbt'],['Software Testing','Data Engineering','Full Stack','Generative AI','Cyber Security']].map(r=>`<div style="display:flex;gap:22px;margin-bottom:22px">${r.map(x=>`<span style="border-radius:50px;padding:20px 38px 24px;font-size:44px;background:rgba(255,255,255,.95);color:var(--n);font-weight:800;white-space:nowrap">${x}</span>`).join('')}</div>`).join('')}</div>`);
// 5 white collage
S[5].classList.add('lt');S[5].style.background='#fbfaf6';
$(`<svg class=a width=${VW} height=${VH} style="inset:0"><filter id=n><feTurbulence type=fractalNoise baseFrequency=".035 .05" numOctaves=5 seed=4 /><feDiffuseLighting lighting-color="#fff" surfaceScale=1.7><feDistantLight azimuth=50 elevation=62 /></feDiffuseLighting></filter><rect width=${VW} height=${VH} filter="url(#n)" opacity=.75 /></svg>`,S[5]);
$('<div class=s style="background:linear-gradient(115deg,rgba(255,244,225,.5) 0 18%,rgba(40,50,90,.13) 21% 27%,rgba(255,244,225,.45) 30% 46%,rgba(40,50,90,.12) 49% 54%,rgba(255,244,225,.3) 57% 74%,rgba(40,50,90,.16));filter:blur(16px)"></div>',S[5]);
const s5=$('<div class=s></div>',S[5]);const t5=$(`<div class="a h" style="left:${W?90:64}px;top:${W?400:330}px;color:var(--n);font-size:120px">${words('*Ratta* nahi. / Real kaam.')}</div>`,S[5]);
const strike=$('<svg class=a width=1080 height=300 style="left:'+(W?26:0)+'px;top:'+(W?370:300)+'px;z-index:3"><path d="M58 108C160 90 260 114 384 90" fill=none stroke="#00154f" stroke-width=15 stroke-linecap=round pathLength=1 stroke-dasharray=1 /></svg>',S[5]);
const PH=W?[['desk',800,130,470,520,-5,.85,'Real projects',790,590,-4],['coder',1330,90,470,560,4,1.6,'Project labs',1400,610,3],['campus',1040,560,470,440,-2,2.2,'Doubt sessions',1080,950,-2]]:[['desk',70,640,600,640,-6,.85,'Real projects',56,1180,-4],['coder',500,900,520,640,5,1.6,'Project labs',560,1420,3],['campus',84,1290,470,470,-3,2.2,'Doubt sessions',76,1680,-2]];
const ph=PH.map((p,i)=>{const e=$(`<div class=pho style="left:${p[1]}px;top:${p[2]}px;width:${p[3]}px;height:${p[4]}px"><div style="${i==0?'background-size:150%;background-position:88% 52%':i==2?'background-position:50% 46%':'background-position:50% 40%'}"></div><span class=tape style="left:${p[3]/2-95}px;top:-28px;transform:rotate(${-p[5]*1.4}deg)"></span></div>`,S[5]);return e});
const tg=PH.map((p,i)=>$(`<div class=tag style="left:${p[8]}px;top:${p[9]}px;z-index:6;${i==1?'background:var(--o)':''}">${p[7]}</div>`,S[5]));
// 6 comment box
if(!W)S[6].classList.add('lt');S[6].l=[['talk',0,1.1,1.2]];
const PR='<svg viewBox="0 0 24 24" width=60 fill="#8a97c0"><circle cx=12 cy=8 r=4.500 /><path d="M3 22c0-5 4-8 9-8s9 3 9 8z"/></svg>';
const cm=(y,q,a,x)=>`<div class=cm style="left:${x}px;top:${y}px"><div class=av ${a?'style="background:#fff;border:4px solid #ff7300"':''}>${a?'<svg viewBox="-110 -110 220 220" width=64><path d="'+star+'" fill="#ff7300"/></svg>':PR}</div><div class=bb ${a?'style="background:#00154f;color:#fff"':''}><small ${a?'style="color:#ffb067"':''}>${a?'Decode Spark':'Sawaal'}</small>${q}</div></div>`;
const g6=top_(S[6],`<div class=a id=sheet style="left:40px;right:40px;top:620px;height:1050px;background:rgba(255,255,255,.96);border-radius:60px;box-shadow:0 40px 90px rgba(0,10,45,.45)"><div class=a style="left:50%;top:22px;width:110px;height:9px;margin-left:-55px;border-radius:9px;background:#cbd3e6"></div><div class="a c" style="top:52px;font-size:44px;font-weight:800">Comments</div><div class=a style="left:44px;right:44px;top:128px;height:3px;background:#e6eaf4"></div>
${cm(170,'Certificate milega? 🤔',0,44)}${cm(360,'Haan! Course Completion<br>Certificate ✅',1,130)}${cm(610,'Aur experience letter?',0,44)}${cm(800,'Wo bhi! 📄🔥',1,130)}</div><div class="a h" style="left:64px;top:360px;font-size:112px;color:${W?'#fff':'var(--n)'}">${words('Aapke / *sawaal* ...')}</div>`);
// 7 course completion certificate: ivory paper, navy corners, golden borders
S[7].l=[['bright',0,1.15,1.2,'brightness(.62) saturate(.8) blur(11px)']];
const orn='<svg class=orn viewBox="0 0 200 200"><path d="M0 0H200L0 200Z" fill="url(#nv)"/><path d="M222 0 0 222" stroke="url(#gd)" stroke-width=11 /><path d="M176 0 0 176" stroke="url(#gd)" stroke-width=3 /></svg>';
document.body.insertAdjacentHTML('beforeend','<svg width=0 height=0 style="position:absolute"><defs><linearGradient id=nv x1=0 y1=0 x2=1 y2=1><stop offset=0 stop-color="#0a1246"/><stop offset=1 stop-color="#3a1f86"/></linearGradient><linearGradient id=gd x1=0 y1=0 x2=1 y2=1><stop offset=0 stop-color="#a8741a"/><stop offset=.35 stop-color="#f7dc8b"/><stop offset=.6 stop-color="#c8922b"/><stop offset=1 stop-color="#8a5a10"/></linearGradient></defs></svg>');
const seal=`<svg viewBox="-110 -120 220 290" style="position:absolute;left:50%;bottom:40px;width:128px;margin-left:-64px;filter:drop-shadow(0 6px 9px rgba(40,20,0,.35))"><path d="M-46 60-66 158-34 140-14 164 0 70ZM46 60 66 158 34 140 14 164 0 70Z" fill="url(#nv)"/><path d="${Array.from({length:48},(_,i)=>{const a=i/48*6.2832,q=i%2?88:100;return (i?'L':'M')+(Math.cos(a)*q).toFixed(1)+' '+(Math.sin(a)*q).toFixed(1)}).join('')}Z" fill="url(#gd)"/><circle r=74 fill=none stroke="#fff3c9" stroke-width=2.500 /><circle r=66 fill="url(#nv)"/><path d="${star}" transform="scale(.46)" fill="url(#gd)"/></svg>`;
const certHTML=`<div class=cert>${orn}${orn.replace('class=orn','class="orn r"')}<div class=b1></div><div class=b2></div>
<img src=logo_full.png class=cl><div class=t1>CERTIFICATE</div><div class=t2><i></i>OF COURSE COMPLETION<i></i></div><div class=t3>This certificate is presented to</div><div class=t4>Student Name</div><div class=ln></div><div class=t3 style="margin-top:9px">for successfully completing the course</div><div class=t5>Full Stack Development</div>
<div class=sg style="left:150px"><i></i>Date</div><div class=sg style="right:150px"><i></i>Authorised Signatory</div>${seal}<div class=smp>Sample design</div><div class=shine></div></div>`;
const s7=$('<div class=s></div>',S[7]);$('<div class=s style="background:radial-gradient(circle at 50% 46%,rgba(70,38,150,.38),rgba(10,8,48,.86) 80%)"></div>',s7);
const h7=$(`<div class="a h" style="left:${W?90:64}px;top:${W?330:300}px;font-size:${W?92:102}px">${words(W?'Course / Completion / *Certificate*':'Course Completion / *Certificate*')}</div>`,s7),h7b=$(`<div class="a h" style="left:${W?90:64}px;top:${W?700:1500}px;font-size:${W?56:92}px">${words('Aapki *Skills* / ka saboot.')}</div>`,s7);
const cw=$(`<div class=a style="left:${W?760:40}px;top:${W?165:640}px;width:1000px;height:750px">${certHTML}</div>`,s7),ct=cw.firstElementChild;s7.appendChild(h7);s7.appendChild(h7b);
// 8 100% job support
S[8].l=[['resume',0,1.3,1.38,'',5,8],['mock',Q.j1,1.3,1.38,'',-7],['call',Q.j2,1.4,1.5,'',-9]];
const J=[['Resume review','doc',Q.c1],['Mock interview','mic',Q.c2],['Interview support','ph',Q.c3]];
const js=(z)=>`<div class=js style="font-size:${z}px"><div class=pc>100%</div><div class=jt>JOB SUPPORT</div></div>`;
const scr2='<div class="s scr" style="background:linear-gradient(180deg,rgba(16,8,58,0) 34%,rgba(16,8,58,.9) 66%,rgba(16,8,58,.96))"></div>',note='<div class="a nt" style="left:68px;top:1772px;font-size:31px;font-weight:600;color:#fff;opacity:.92">Yeh job support hai, job guarantee nahi.</div>';
const g8=top_(S[8],`${scr2}<div class="a h" id=si style="left:64px;top:1330px;font-size:128px">${words('Sirf itna / *hi* *nahi...*')}</div><div class=a id=big style="left:60px;top:880px;width:960px">${js(300)}</div>${J.map((j,i)=>`<div class="g j" style="left:60px;top:${1392+i*122}px;width:960px;height:108px;padding:0 30px;display:flex;align-items:center;gap:28px;border-radius:32px">${ic(j[1],'width:72px;height:72px;border-radius:22px')}<b style="font-size:48px;flex:1">${j[0]}</b><div class=ic style="width:56px;height:56px;border-radius:50%;background:#13a34b"><svg viewBox="0 0 24 24" style="width:34px;height:34px"><path d="m5 12.500 4.500 4.500L19 7.500" pathLength=1 stroke-dasharray=1 class=tick /></svg></div></div>`).join('')}${note}`);
// 9 our aim
S[9].l=[['desk',0,1.3,1.4,'',-3,-9],['talk',Q.a1,1.2,1.3,'',-6],['five',Q.a2,1.0,1.1]];
const g9=top_(S[9],`${scr2}<div class="a h" style="left:64px;top:1330px;font-size:128px">${words('Sirf course / sikhana *nahi.*')}</div><div class="a h" style="left:64px;top:1330px;font-size:128px">${words('Aapke behtar / *bhavishya* mein / *aapka* *saath.*')}</div>`);
// 10 payoff: same question, now with an answer
S[10].l=[['ask2',0,1.75,1.85,'contrast(1.06)',11],['desk',Q.p1,1.5,1.6,'saturate(1.08)',-3,-14]];
const h9=top_(S[10],`${shade.replace('.35','0')}<div class="a h" style="left:64px;top:1330px;font-size:150px">${words('Kaam kya / *aata* *hai?*')}</div><div class="a h" style="left:64px;top:1330px;font-size:150px">${words('Ye raha / *mera* *project.*')}</div>`);
// 11 ending, part one: certificate, then the promise
S[11].l=[['office',0,1.15,1.2,'brightness(.6) saturate(.8) blur(11px)']];
const s11=$('<div class=s></div>',S[11]);$('<div class=s style="background:radial-gradient(circle at 50% 46%,rgba(70,38,150,.42),rgba(10,8,48,.88) 80%)"></div>',s11);
const c11=$(`<div class=a style="left:${VW/2-500}px;top:${VH/2-375}px;width:1000px;height:750px">${certHTML}</div>`,s11);
const b11=$(`<div class="a c" style="${W?'left:1010px;right:60px;top:250px':'top:985px'}">${js(W?250:300)}</div>`,s11);
const l11=$(`<div class="a c h" style="${W?'left:1010px;right:60px;top:660px':'top:1492px'};font-size:${W?56:82}px;line-height:1.22">${words('YOUR SKILLS. / YOUR CERTIFICATE. / *YOUR* *CAREER* *SUPPORT.*')}</div>`,s11);
// 12 ending, part two: brand and contact
const bg12=$(`<div class=s style="background:radial-gradient(circle at ${W?'26% 46%':'50% 20%'},#fff 0,#f7f5fd 45%,#e6e0f6)"></div>`,S[12]);
// navy-purple sheet with a gold edge, holding the contact details
const sh=$(`<svg class=a style="inset:0" width=${VW} height=${VH} viewBox="0 0 ${VW} ${VH}"><path d="${W?'M960 0Q850 540 960 1080H1920V0Z':'M0 720Q540 600 1080 720V1920H0Z'}" fill="url(#nv)"/><path d="${W?'M960 0Q850 540 960 1080':'M0 720Q540 600 1080 720'}" fill=none stroke="url(#gd)" stroke-width=10 /></svg>`,S[12]);
const L9=logo(S[12],W?'left:90px;top:256px;width:760px;z-index:20':'left:190px;top:120px;width:700px;z-index:20');
const row=(id,i,a,b)=>`<div class=rw id=${id}>${ic(i,'width:92px;height:92px;border-radius:28px;flex:none')}<div><small>${a}</small><b>${b}</b></div></div>`;
const e9=$(`<div class="s" style="z-index:32"><div class=a style="${W?'left:1010px;width:850px;top:120px':'left:60px;width:960px;top:762px'}"><div class="h" style="font-size:${W?92:124}px;text-align:center">${words('Aaj hi *call* karo')}</div>
<div id=btn style="margin-top:${W?30:34}px;height:${W?160:208}px;border-radius:52px;background:linear-gradient(100deg,#e9ab2f,#ffe08a 45%,#f2b93f);box-shadow:0 26px 60px rgba(0,0,0,.4),inset 0 3px 0 rgba(255,255,255,.7);display:flex;align-items:center;justify-content:center;gap:28px;color:#0a1246;font-size:${W?96:122}px;font-weight:800;letter-spacing:-.02em;white-space:nowrap">${ic('ph',`background:#0a1246;box-shadow:none;border-radius:50%;width:${W?96:116}px;height:${W?96:116}px;flex:none`).replace('<svg','<svg style="stroke:#ffc94d;width:60px;height:60px"')}<span>74155 25567</span></div>
${row('url','web','Website','decodespark.in')}${row('ml','mail','Email','decodespark77@gmail.com')}${row('ct9','pin','Classes','Mhow, Indore aur Live Online')}<div id=pr style="margin-top:${W?30:44}px;text-align:center;font-size:${W?32:38}px;color:#ffd988">Course Completion Certificate &nbsp;•&nbsp; 100% Job Support</div></div></div>`,S[12]);

const pop=(e,t,a,ex='')=>{const k=spring(P(t,a,.9));css(e,{opacity:P(t,a,.16),transform:`translateY(${(1-k)*110}px) scale(${.82+.18*k}) ${ex}`})};
if(W)S[11].querySelectorAll('.js').forEach(e=>e.style.textAlign='center');
const D7=T[8]-T[7];
const shine=(c,t,a,k)=>{const e=c.querySelector('.shine'),x=P(t,a,1.3);if(k&&x==0)return;e.style.display=x>0&&x<1?'':'none';e.style.transform=`translateX(${lerp(-70,190,x)}%) skewX(-18deg)`};
const jsup=(e,t,a,b)=>{const p=e.querySelector('.pc'),j=e.querySelector('.jt'),k=out(P(t,a,.7)),q=out(P(t,b,.7));css(p,{opacity:P(t,a,.2),transform:`scale(${1.25-.25*k})`,backgroundPosition:`${lerp(100,0,P(t,a+.7,1.6))}% 0`});css(j,{opacity:q,transform:`translateY(${(1-q)*50}px)`})};
const F=[
t=>{cut(S[0],t,S[0].l);const h=h1.querySelectorAll('.h');h[0].style.display=t<Q.h1?'':'none';rise(h[1],t,Q.h1,.1)},
t=>{cut(S[1],t,S[1].l);const h=h1b.querySelectorAll('.h'),e=h1b.querySelector('#en');h[0].style.display=t<Q.v?'':'none';rise(h[0],t,Q.u,.12);rise(h[1],t,Q.v,.1);const z=out(P(t,Q.v+.7,.4));css(e,{opacity:z,transform:`translateX(${(1-z)*-60}px)`});
  const q=(t%.86)/.86,beat=Math.exp(-q*7)+.7*Math.exp(-Math.abs(q-.3)*22);h1b.querySelector('#vig').style.opacity=.6+.4*beat},
t=>{cut(S[2],t,S[2].l);orbit(t,out(P(t,.25,1.1)));drawLogo(L2,t-.05);L2.style.transform=`scale(${1+t*.012})`;rise(c2,t,Q.it,.1);rise(c2b,t,Q.mh,.1)},
t=>{cut(S[3],t,S[3].l);rise(g3.querySelector('.h'),t,.1,.1);const g=g3.querySelectorAll('.g');pop(g[0],t,.3);pop(g[1],t,Q.on);pop(g[2],t,Q.wk);g3.querySelector('#live').style.opacity=.65+.35*Math.cos(t*8);
  [...g3.querySelector('#days').children].forEach((d,i)=>{const k=back(P(t,i<5?Q.wk+.15+i*.07:Q.we+(i-5)*.1,.3)),b=i<5?'#6a3fd0':'#e2a72e';css(d,{background:k>0?b:'rgba(255,255,255,.22)',transform:`scale(${.86+.14*k})`})})},
t=>{cut(S[4],t,S[4].l);const x=io(P(t,Q.n-.3,.45));g4.querySelectorAll('.q').forEach((e,i)=>{pop(e,t,C4[i][3],`translateX(${x*(!W&&i%2?1300:-1300)}px) rotate(${x*(i%2?14:-14)}deg)`)});
  const k=spring(P(t,Q.n,.9)),n=g4.querySelector('#n18');css(n,{opacity:P(t,Q.n,.12),transform:`scale(${1.3-.3*k})`});n.firstElementChild.textContent=Math.round(lerp(1,18,out(P(t,Q.n,.6))));
  g4.querySelector('#mq').style.opacity=P(t,Q.n+.05,.3);[...g4.querySelector('#mq').children].forEach((r,i)=>{r.style.transform=`translateX(${(i%2?-520:40)+(i%2?1:-1)*(t-Q.n-.1)*95+(1-out(P(t,Q.n+.1+i*.1,.6)))*(i%2?-1900:1500)}px)`})},
t=>{rise(t5,t,.1,.12);strike.querySelector('path').style.strokeDashoffset=1-io(P(t,Q.ra,.3));strike.style.opacity=t>Q.ra?1:0;ph.forEach((e,i)=>{const p=PH[i],k=out(P(t,p[6],.38));clip(e.firstElementChild,p[0],(t-p[6])*30);css(e,{opacity:P(t,p[6],.08),transform:`translate(${(1-k)*(i%2?300:-300)}px,${(1-k)*-160}px) rotate(${p[5]+(1-k)*(i%2?26:-26)+Math.sin(t*1.3+i)*.5}deg) scale(${1+(1-k)*.5})`});const b=back(P(t,p[6]+.28,.3));css(tg[i],{opacity:b>0?1:0,transform:`rotate(${p[10]}deg) scale(${b})`})})},
t=>{cut(S[6],t,S[6].l);S[6].l[0].e.style.filter='brightness(1.08) blur(5px)';rise(g6.querySelector('.h'),t,.05,.12);const s=g6.querySelector('#sheet'),k=out(P(t,0,.4));s.style.transform=`translateY(${(1-k)*1400}px)`;const m=s.querySelectorAll('.cm');Q.m.forEach((a,i)=>{const q=spring(P(t,a,.8));css(m[i],{opacity:P(t,a,.1),transform:`scale(${.5+.5*q})`,transformOrigin:'0 0'})})},
t=>{cut(S[7],t,S[7].l);const k=out(P(t,Q.ct,1.2)),z=io(P(t,Q.ct+1.6,D7-Q.ct-1.6)),f=Math.sin(t*.7);
  css(cw,{opacity:P(t,Q.ct,.3),transform:`perspective(2200px) translateY(${(1-k)*420}px) scale(${lerp(.86,1,k)+z*.06}) rotateX(${(1-k)*38+2-f}deg) rotateY(${(W?-9:-5)+f*4}deg) rotateZ(${(1-k)*-5-.6}deg)`});
  shine(ct,t,Q.ct+1.1);shine(ct,t,Q.ct+4.6,1);rise(h7,t,Q.ch,.12);rise(h7b,t,Q.sk,.12)},
t=>{cut(S[8],t,S[8].l);const si=g8.querySelector('#si');si.style.display=t<Q.hp-.05?'':'none';rise(si,t,.35,.12);jsup(g8.querySelector('#big'),t,Q.hp,Q.js);g8.querySelector('.nt').style.opacity=.92*P(t,Q.js,.4);g8.querySelectorAll('.j').forEach((e,i)=>{const a=J[i][2],k=out(P(t,a,.6));css(e,{opacity:k,transform:`translateX(${(1-k)*-90}px)`});e.querySelector('.tick').style.strokeDashoffset=1-P(t,a+.3,.3)})},
t=>{cut(S[9],t,S[9].l);const h=g9.querySelectorAll('.h');h[0].style.display=t<Q.a2?'':'none';h[1].style.display=t<Q.a2?'none':'';rise(h[0],t,Q.a0,.12);rise(h[1],t,Q.a2+.05,.12)},
t=>{cut(S[10],t,S[10].l);const h=h9.querySelectorAll('.h');[0,Q.p1].forEach((a,i)=>{const n=[Q.p1,99][i];h[i].style.display=t>=a&&t<n?'':'none';rise(h[i],t,a+.08,.09)})},
t=>{cut(S[11],t,S[11].l);const k=out(P(t,0,.8)),x=io(P(t,1.35,.8));css(c11,{transform:`translate(${W?-400*x:0}px,${W?0:-375*x}px) perspective(2200px) scale(${(.95+.05*k)*(W?1-.14*x:1-.04*x)}) rotateY(${Math.sin(t)*3}deg)`});shine(c11.firstElementChild,t,.4);
  jsup(b11,t,1.85,2.15);rise(l11,t,2.7,.1)},
t=>{const k=out(P(t,0,.8));sh.style.transform=W?`translateX(${(1-k)*1100}px)`:`translateY(${(1-k)*1350}px)`;drawLogo(L9,t-.15);rise(e9.querySelector('.h'),t,.65,.08);
  [['#btn',1.0],['#url',1.35],['#ml',1.5],['#ct9',1.65],['#pr',1.9]].forEach(([s,a])=>{const e=e9.querySelector(s),z=out(P(t,a,.6)),p=s=='#btn'&&t>Q.D[0]&&t<Q.D[9]+.4?1+.018*Math.sin((t-Q.D[0])*Math.PI*2)**2:1;css(e,{opacity:z,transform:`translateY(${(1-z)*50}px) scale(${p})`})})}
];
window.renderAt=async t=>{let i=T.findIndex((a,k)=>t<T[k+1]);if(i<0||i>=NS)i=NS-1;
  S.forEach((s,k)=>s.style.display=k==i?'':'none');F[i](t-T[i]);
  if(W)css(wm,i==5?{left:'90px',right:'auto',top:'150px'}:{left:'auto',right:'64px',top:'54px'});
  wm.style.display=(W&&i==3&&t-T[3]<Q.wk||i<3||i==7||i>10||(i==3&&t-T[3]<Q.on-.1)||(i==9&&t-T[9]>Q.a2-.05))?'none':'';
  grain.style.display=[2,5,7,11,12].includes(i)?'none':'';const gf=Math.floor(t*24);grain.style.backgroundPosition=`${gf*397%1080}px ${gf*811%1920}px`;
  // star wipes into the two logo scenes, soft whips elsewhere
  let w=0,wi=0;for(const c of [T[2]]){const a=P(t,c-.42,.42),b=P(t,c,.45);if(a>0&&b<1){w=a<1?Math.pow(a,2.4):1;wi=b}}
  const [p,q]=wipe.children;wipe.style.display=w?'':'none';p.setAttribute('transform',`scale(${w*42}) rotate(${w*45})`);wipe.style.opacity=wi?1-out(wi):1;q.setAttribute('transform',`scale(${Math.max(0,w-.35)/.65*42}) rotate(${w*45})`);
  let f=0;for(const c of T.slice(3,13))if(t>=c&&t<c+.35)f=.32*(1-(t-c)/.35)**2;flash.style.opacity=f;flash.style.display=f?'':'none';
  await Promise.all(pend.splice(0));};
Promise.all([document.fonts.ready,...[500,600,700,800].map(w=>document.fonts.load(w+' 40px J')),document.fonts.load('700 40px C'),document.fonts.load('700 40px PF'),document.fonts.load('40px GV'),...[...document.images].map(i=>i.decode())]).then(()=>{if(typeof SPK=="undefined")window.ready=1});
