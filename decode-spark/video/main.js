// Every frame is a pure function of time: renderAt(seconds).
const $=(h,p=document.body)=>{const d=document.createElement('div');d.innerHTML=h;const e=d.firstElementChild;p.appendChild(e);return e};
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,k)=>a+(b-a)*k,P=(t,a,d)=>cl((t-a)/d);
const out=x=>1-Math.pow(1-x,4),io=x=>x<.5?8*x**4:1-Math.pow(-2*x+2,4)/2,back=x=>{const c=1.9;return x<=0?0:x>=1?1:1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const spring=x=>x<=0?0:1-Math.exp(-7*x)*Math.cos(11*x);
const css=(e,s)=>Object.assign(e.style,s);
const T=[0,3,7,10.5,15.5,21.5,25,29,32,36,40.5,48.5];           // scene starts, on the beat (120 BPM)
const pend=[];
const clip=(e,name,f)=>{const n=String(1+Math.max(0,Math.min(N[name]-1,Math.floor(f)))).padStart(3,'0');const u=`clips/${name}/${n}.jpg`;if(e._u!==u){e._u=u;const i=new Image();i.src=u;pend.push(i.decode().then(()=>{e._i=i;e.style.backgroundImage=`url(${u})`}))}};
const N={bright:90,type:75,win:170,office:240,talk:120,write:80,worry:70,ask:100,ask2:70,home:60,mock:50,five:60,girl:150,grads:110,campus:75,group:75,study:75,code:65,keys:75,coder:130,desk:170,team:170,resume:60,call:50,shake:50};
const words=(txt,o='')=>txt.split(' ').map(w=>w=='/'?'<br>':`<span class=w><i>${w.replace(/\*(.+?)\*/,'<span class=o>$1</span>')}</i></span>`).join(' ');
const rise=(e,t,a,st=.08)=>e.querySelectorAll('.w>i').forEach((w,i)=>{const k=out(P(t,a+i*st,.55));w.style.opacity=k>0?1:0;w.style.transform=`translateY(${(1-k)*150}%) rotate(${(1-k)*7}deg)`});
const S=[];for(let i=0;i<11;i++)S.push($('<div class=s></div>'));
const cut=(p,t,list)=>{                          // list: [clip,start,zoomFrom,zoomTo]
  list.forEach((c,i)=>{const n=list[i+1]?list[i+1][1]:1e9,on=t>=c[1]&&t<n+.001;c.e||(c.e=$('<div class=f></div>',p),p.insertBefore(c.e,p._top||null));c.e.style.display=on?'':'none';if(!on)return;
  const u=t-c[1],k=i?out(P(u,0,.4)):1;clip(c.e,c[0],u*30);c.e.style.transform=`scale(${lerp(c[2],c[3],P(u,0,3))+(1-k)*.28}) rotate(${(1-k)*(i%2?-3:3)+Math.sin(t*1.7+i)*.18}deg) translate(${(c[6]||0)+Math.sin(t*1.1+i*2)*.35}%,${(c[5]||0)+Math.sin(t*1.5+i)*.3}%)`;c.e.style.filter=`${c[4]||''} blur(${(1-k)*14}px)`})};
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
const wipe=$(`<svg class=a style="inset:0;z-index:50" width=1080 height=1920 viewBox="-540 -960 1080 1920"><path d="${star}" fill="#ff7300"/><path d="${star}" fill="#fff"/></svg>`);
const grain=$('<div class=s style="background:url(grain.jpg);mix-blend-mode:overlay;opacity:.16;z-index:30"></div>');
const flash=$('<div class=s style="background:#fff;z-index:49;pointer-events:none"></div>');
const I={pin:'<path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.500C5 14.800 12 21 12 21Z"/><circle cx=12 cy=9.500 r=2.500 />',cal:'<rect x=4 y=5 width=16 height=15 rx=3 /><path d="M4 10h16M8 3v4M16 3v4"/>',vid:'<rect x=3 y=6 width=12 height=12 rx=3 /><path d="m15 11 6-3v8l-6-3"/>',doc:'<path d="M6 3h8l4 4v14H6zM9 12h6M9 16h6M9 8h2"/>',mic:'<rect x=9 y=3 width=6 height=11 rx=3 /><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',bag:'<rect x=3 y=8 width=18 height=12 rx=3 /><path d="M9 8V5h6v3M3 13h18"/>',code:'<path d="m8 7-5 5 5 5M16 7l5 5-5 5M13.500 5l-3 14"/>',bar:'<path d="M5 20v-7M12 20V5M19 20V9"/>',ai:'<path d="M12 3c.8 5 4 8.200 9 9-5 .8-8.200 4-9 9-.8-5-4-8.200-9-9 5-.8 8.200-4 9-9Z"/>',sh:'<path d="M12 3 5 6v6c0 4.500 3 7.500 7 9 4-1.500 7-4.500 7-9V6z M9 12l2.200 2.200L15.200 10"/>',ph:'<path d="M5 4h4l2 5-2.500 1.500a11 11 0 0 0 5 5L15 13l5 2v4a1.500 1.500 0 0 1-1.500 1.500A15.500 15.500 0 0 1 3.500 5.500 1.500 1.500 0 0 1 5 4Z"/>',ok:'<path d="m5 12.500 4.500 4.500L19 7.500"/>'};
const ic=(n,s='')=>`<div class=ic style="${s}"><svg viewBox="0 0 24 24">${I[n]}</svg></div>`;
const wm=$('<div id=wm class=a style="z-index:40"></div>');logo(wm,'left:0;top:0;width:250px');
const top_=(p,h)=>{const e=$(`<div class=s>${h}</div>`,p);p._top=e;return e};

// 1 hook: the interviewer looks straight at the viewer
S[0].l=[['ask',0,1.28,1.36,'contrast(1.06) saturate(1.05)',4],['ask',1.12,2.0,2.12,'contrast(1.08) saturate(1.05)',15.5]];
const shade='<div class=s style="background:linear-gradient(180deg,rgba(0,8,32,.35),rgba(0,8,32,0) 24%,rgba(0,8,32,0) 48%,rgba(0,8,32,.9) 88%)"></div>';
const h1=top_(S[0],`${shade}<div class=a style="left:64px;top:216px;background:#fff;border-radius:18px;padding:12px 28px 17px;font-size:42px;font-weight:800">POV: aapka interview</div><div class="a h" style="left:64px;top:1290px;font-size:104px">Degree toh<br>theek hai...</div><div class="a h" style="left:64px;top:1240px;font-size:172px">${words('Kaam / *kya* / *aata* *hai?*')}</div>`);
S[1].l=[['worry',0,1.25,1.4,'grayscale(.75) contrast(1.15) brightness(.82)',3],['write',2,1.2,1.32,'grayscale(.75) contrast(1.15) brightness(.82)']];
const h1b=top_(S[1],`${shade}<div class=s id=vig style="background:radial-gradient(circle at 50% 42%,rgba(0,0,0,0) 34%,rgba(0,4,20,.8))"></div><div class="a h" style="left:64px;top:1330px;font-size:150px">${words('Chup ho / *jaate* *ho?*')}</div><div class="a h" style="left:64px;top:1290px;font-size:128px">${words('Ye video / *poora* / *dekhna.*')}</div><div class=a id=en style="left:64px;top:1712px;color:#fff;font-size:42px;font-weight:700">Sahi jawab end mein hai</div>`);
// 2 orbit
S[2].l=[['win',0,1.2,1.26,'brightness(1.3) saturate(.9) blur(9px)']];top_(S[2],'<div class=s style="background:radial-gradient(circle at 50% 42%,rgba(255,255,255,.72),rgba(255,255,255,.42) 60%,rgba(255,255,255,.6))"></div>');
const orb=(p,cy,R,items,ry=.3)=>{const sv=$(`<svg class=a style="inset:0" width=1080 height=1920>${R.map((r,i)=>`<ellipse cx=540 cy=${cy} rx=${r} ry=${r*ry} fill=none stroke="${i%2?'#ff7300':'#00154f'}" stroke-opacity=".28" stroke-width=3 stroke-dasharray="4 16" stroke-linecap=round transform="rotate(${i%2?9:-3} 540 ${cy})"/>`).join('')}</svg>`,p);
  const c=items.map((n,i)=>{const e=$(`<div class=chip>${n[1]?`<em style="mask-image:url(icon/${n[1]}.svg)${i%3==1?';background:#ff7300':''}"></em>`:''}${n[0]}</div>`,p);return e});
  return (t,k)=>{sv.style.opacity=k;c.forEach((e,i)=>{const a=i/items.length*6.283+t*.62,r=R[0]*lerp(.2,1,back(k)),tl=-.05;const x=Math.cos(a)*r,y=Math.sin(a)*r*ry,z=Math.sin(a),X=540+x*Math.cos(tl)-y*Math.sin(tl),Y=cy+x*Math.sin(tl)+y*Math.cos(tl),s=(.68+.28*(z+1)/2)*k;
   css(e,{transform:`translate(${X}px,${Y}px) translate(-50%,-50%) scale(${s})`,zIndex:z>0?30:5,filter:`blur(${z<-.2?(-z)*2.4:0}px)`,opacity:lerp(.5,1,(z+1)/2)*cl(k*1.5)})})}};
const orbit=orb(S[2],800,[418,452],[['Python','python'],['Java','openjdk'],['React','react'],['Docker','docker'],['SQL'],['Git','git'],['Linux','linux'],['AWS'],['Power BI']],1.2);
const L2=logo(S[2],'left:240px;top:592px;width:600px;z-index:20');
const c2=$(`<div class="a c h" style="top:1440px;color:var(--n);font-size:112px;z-index:31">${words('*IT* Coaching')}</div>`,S[2]),c2b=$(`<div class="a c" style="top:1580px;font-size:58px;z-index:31">${words('Mhow & Indore')}</div>`,S[2]);
// 3 glass widgets
S[3].l=[['study',0,1.32,1.24,'brightness(1.12)',5],['bright',1.5,1.3,1.35,'brightness(1.04)',0,6],['talk',3.2,1.3,1.38,'brightness(1.05)',-9]];
const g3=top_(S[3],`<div class=s style="background:linear-gradient(180deg,rgba(0,10,40,0) 30%,rgba(0,10,40,.82) 58%,rgba(0,10,40,.9))"></div><div class="a h" style="left:64px;top:752px;font-size:112px">${words('Seekho *apne* / *tareeke* *se*')}</div>
<div class=g style="left:60px;top:1010px;width:468px;height:330px">${ic('pin')}<b style="margin-top:22px">Classroom</b><small>Mhow &amp; Indore</small></div>
<div class=g style="left:552px;top:1010px;width:468px;height:330px">${ic('vid')}<div class=a id=live style="right:32px;top:46px;background:#e8142c;border-radius:20px;padding:6px 20px 9px;font-size:30px">LIVE</div><b style="margin-top:22px">Online class</b><small>Ghar baithe</small></div>
<div class=g style="left:60px;top:1364px;width:960px;height:270px"><div style="display:flex;gap:26px;align-items:center">${ic('cal')}<div><b>Weekday + Weekend</b><small>Dono batches</small></div></div><div id=days style="display:flex;gap:15px;margin-top:24px">${[...'MTWTFSS'].map(d=>`<span style="flex:1;height:78px;border-radius:24px;display:flex;align-items:center;justify-content:center;font-size:38px;font-weight:800">${d}</span>`).join('')}</div></div>`);
// 4 courses
S[4].l=[['office',0,1.15,1.22,'brightness(1.08)'],['win',2,1.05,1.16,'brightness(1.08)']];
const C4=[['Full Stack','MERN + real web apps','code',.22],['Data Science &amp; AI','Python, ML, NLP','bar',.85],['Generative AI','LLMs, RAG, LangChain','ai',1.85],['Cyber Security','Ethical hacking, SOC','sh',2.95]];
const g4=top_(S[4],`<div class=s style="background:linear-gradient(180deg,rgba(0,10,40,0) 15%,rgba(0,10,40,.66) 32%,rgba(0,10,40,.78))"></div>${C4.map((c,i)=>`<div class="g q" style="left:60px;top:${430+i*262}px;width:960px;height:236px;display:flex;align-items:center;gap:34px">${ic(c[2],'width:132px;height:132px;border-radius:38px;transform:scale(1)')}<div style="flex:1"><b style="font-size:64px">${c[0]}</b><small style="font-size:36px">${c[1]}</small></div><div style="text-align:center;line-height:1"><b style="font-size:76px;color:#ffb067">6</b><small style="font-size:28px">months</small></div></div>`).join('')}
<div class=a id=n18 style="left:0;right:0;top:560px;text-align:center;color:#fff"><div style="font-size:470px;font-weight:800;letter-spacing:-.07em;line-height:.9" class=o>18</div><div class=h style="font-size:130px">Courses</div></div>
<div class=a id=mq style="left:0;top:1270px;width:3000px">${[['Java Full Stack','DevOps','AWS','Azure','Power BI','Snowflake'],['Data Analytics','Agentic AI','UI/UX','MLOps','Oracle DBA','dbt'],['Software Testing','Data Engineering','Full Stack','Generative AI','Cyber Security']].map(r=>`<div style="display:flex;gap:22px;margin-bottom:22px">${r.map(x=>`<span style="border-radius:50px;padding:20px 38px 24px;font-size:44px;background:rgba(255,255,255,.95);color:var(--n);font-weight:800;white-space:nowrap">${x}</span>`).join('')}</div>`).join('')}</div>`);
// 5 white collage
S[5].style.background='#fbfaf6';
$(`<svg class=a width=1080 height=1920 style="inset:0"><filter id=n><feTurbulence type=fractalNoise baseFrequency=".035 .05" numOctaves=5 seed=4 /><feDiffuseLighting lighting-color="#fff" surfaceScale=1.7><feDistantLight azimuth=50 elevation=62 /></feDiffuseLighting></filter><rect width=1080 height=1920 filter="url(#n)" opacity=.75 /></svg>`,S[5]);
$('<div class=s style="background:linear-gradient(115deg,rgba(255,244,225,.5) 0 18%,rgba(40,50,90,.13) 21% 27%,rgba(255,244,225,.45) 30% 46%,rgba(40,50,90,.12) 49% 54%,rgba(255,244,225,.3) 57% 74%,rgba(40,50,90,.16));filter:blur(16px)"></div>',S[5]);
const t5=$(`<div class="a h" style="left:64px;top:330px;color:var(--n);font-size:120px">${words('*Ratta* nahi. / Real kaam.')}</div>`,S[5]);
const strike=$('<svg class=a width=1080 height=300 style="left:0;top:300px;z-index:3"><path d="M58 108C160 90 260 114 384 90" fill=none stroke="#00154f" stroke-width=15 stroke-linecap=round pathLength=1 stroke-dasharray=1 /></svg>',S[5]);
const PH=[['desk',70,640,600,640,-6,.85,'Real projects',56,1180,-4],['coder',500,900,520,640,5,1.6,'Project labs',560,1420,3],['campus',84,1290,470,470,-3,2.2,'Doubt sessions',76,1680,-2]];
const ph=PH.map((p,i)=>{const e=$(`<div class=pho style="left:${p[1]}px;top:${p[2]}px;width:${p[3]}px;height:${p[4]}px"><div style="${i==0?'background-size:150%;background-position:88% 52%':i==2?'background-position:50% 46%':'background-position:50% 40%'}"></div><span class=tape style="left:${p[3]/2-95}px;top:-28px;transform:rotate(${-p[5]*1.4}deg)"></span></div>`,S[5]);return e});
const tg=PH.map((p,i)=>$(`<div class=tag style="left:${p[8]}px;top:${p[9]}px;z-index:6;${i==1?'background:var(--o)':''}">${p[7]}</div>`,S[5]));
// 6 comment box
S[6].l=[['talk',0,1.1,1.2]];
const PR='<svg viewBox="0 0 24 24" width=60 fill="#8a97c0"><circle cx=12 cy=8 r=4.500 /><path d="M3 22c0-5 4-8 9-8s9 3 9 8z"/></svg>';
const cm=(y,q,a,x)=>`<div class=cm style="left:${x}px;top:${y}px"><div class=av ${a?'style="background:#fff;border:4px solid #ff7300"':''}>${a?'<svg viewBox="-110 -110 220 220" width=64><path d="'+star+'" fill="#ff7300"/></svg>':PR}</div><div class=bb ${a?'style="background:#00154f;color:#fff"':''}><small ${a?'style="color:#ffb067"':''}>${a?'Decode Spark':'Sawaal'}</small>${q}</div></div>`;
const g6=top_(S[6],`<div class=a id=sheet style="left:40px;right:40px;top:620px;height:1050px;background:rgba(255,255,255,.96);border-radius:60px;box-shadow:0 40px 90px rgba(0,10,45,.45)"><div class=a style="left:50%;top:22px;width:110px;height:9px;margin-left:-55px;border-radius:9px;background:#cbd3e6"></div><div class="a c" style="top:52px;font-size:44px;font-weight:800">Comments</div><div class=a style="left:44px;right:44px;top:128px;height:3px;background:#e6eaf4"></div>
${cm(170,'Certificate milega? 🤔',0,44)}${cm(360,'Haan! Course completion<br>certificate ✅',1,130)}${cm(610,'Aur experience letter?',0,44)}${cm(800,'Wo bhi! 📄🔥',1,130)}</div><div class="a h" style="left:64px;top:360px;font-size:112px;color:var(--n)">${words('Aapke / *sawaal* ...')}</div>`);
// 7 certificate
S[7].l=[['grads',0,1.0,1.14,'brightness(1.12)']];
const cert=`<div class=paper style="left:130px;top:760px;width:820px;height:600px;padding:26px"><div style="height:100%;border:5px solid #00154f;outline:3px solid #ff7300;outline-offset:-16px;text-align:center;position:relative;padding-top:34px"><div style="position:relative;height:120px"><img src=logo_full.png style="height:122px"></div><div style="font-size:54px;font-weight:800;letter-spacing:.08em;margin-top:8px">CERTIFICATE</div><div style="font-size:24px;font-weight:600;letter-spacing:.16em" class=o>OF COURSE COMPLETION</div><div style="font:700 84px/1.1 C;margin-top:14px">Aapka Naam</div><div style="width:460px;height:3px;background:#00154f;margin:4px auto 12px"></div><div style="font-size:26px;font-weight:600">Full Stack Development</div><div class=a style="right:44px;bottom:36px;width:96px;height:96px;border-radius:50%;background:#ff7300;display:flex;align-items:center;justify-content:center"><svg viewBox="-110 -110 220 220" width=62><path d="${star}" fill="#fff"/></svg></div><div class=a style="left:44px;bottom:40px;font-size:20px;font-weight:600;opacity:.55">Sample design</div></div></div>`;
const letter=`<div class=paper style="left:240px;top:700px;width:600px;height:800px;padding:56px;font-size:26px;font-weight:500;line-height:1.5"><img src=logo_full.png style="height:130px;margin-left:-8px"><div style="height:4px;background:#ff7300;margin:18px 0 30px"></div><div style="font-size:44px;font-weight:800;letter-spacing:-.02em;line-height:1.1;margin-bottom:28px">Experience Letter</div>${[92,100,84,0,96,100,70].map(w=>w?`<div style="height:13px;border-radius:9px;background:#d5dcec;width:${w}%;margin-bottom:21px"></div>`:'<div style="height:16px"></div>').join('')}<div style="font:700 50px/1 C;margin-top:34px">Decode Spark</div><div class=a style="right:50px;bottom:50px;font-size:20px;font-weight:600;opacity:.55">Sample design</div></div>`;
const g7=top_(S[7],`<div class="s grad"></div>`);const lt=$(letter,g7),ct=$(cert,g7),h7=$(`<div class="a h" style="left:64px;top:1500px;font-size:104px">${words('Mehnat ka *saboot,* / haath mein.')}</div>`,g7);
// 8 job
S[8].l=[['resume',0,1.4,1.46,'',5,12.5],['mock',1,1.35,1.42,'',-9],['call',2.05,1.5,1.6,'',-15]];
const J=[['Resume review','doc',.3],['Mock interview','mic',1.0],['Interview call','ph',2.0],['Job tak poora saath','bag',2.75]];
const g8=top_(S[8],`<div class=s style="background:linear-gradient(180deg,rgba(0,10,40,0) 42%,rgba(0,10,40,.9) 82%)"></div>${J.map((j,i)=>`<div class="g j" style="left:60px;top:1230px;width:960px;height:190px;padding:0 44px;display:flex;align-items:center;gap:34px">${ic(j[1],'width:110px;height:110px;border-radius:34px')}<b style="font-size:66px;flex:1">${j[0]}</b><div class=ic style="width:78px;height:78px;border-radius:50%;background:#13a34b"><svg viewBox="0 0 24 24"><path d="m5 12.500 4.500 4.500L19 7.500" pathLength=1 stroke-dasharray=1 class=tick /></svg></div></div>`).join('')}<div class="a h" id=h8 style="left:64px;top:1452px;font-size:136px">${words('Training se / *Job* *tak*')}</div><div class=a style="left:68px;top:1768px;font-size:31px;font-weight:600;color:#fff;opacity:.92">Career guidance &amp; support. Job guarantee nahi.</div>`);
// payoff: same question, now with an answer
S[9].l=[['ask2',0,1.75,1.85,'contrast(1.06)',11],['desk',1.9,1.5,1.6,'saturate(1.08)',-3,-14],['five',3.4,1.0,1.12]];
const h9=top_(S[9],`${shade.replace('.35','0')}<div class="a h" style="left:64px;top:1330px;font-size:150px">${words('Kaam kya / *aata* *hai?*')}</div><div class="a h" style="left:64px;top:1330px;font-size:150px">${words('Ye raha / *mera* *project.*')}</div><div class="a h" style="left:64px;top:1330px;font-size:150px">${words('Ab / *jawab* *hai.*')}</div>`);
// 9 end
S[10].l=[['office',0,1.2,1.3,'brightness(1.25) saturate(.9) blur(9px)']];top_(S[10],'<div class=s style="background:linear-gradient(180deg,rgba(255,255,255,.55),rgba(255,255,255,.62) 50%,rgba(255,255,255,.86))"></div>');
const orbit9=orb(S[10],640,[422,452],[['Python','python'],['Java','openjdk'],['React','react'],['Docker','docker'],['SQL'],['Git','git'],['Linux','linux']],.95);
const L9=logo(S[10],'left:245px;top:437px;width:590px;z-index:20');
const e9=$(`<div class="s" style="z-index:32"><div class="a c h" style="top:1110px;font-size:104px;color:var(--n)">${words('Aaj hi *call* karo')}</div>
<div class=a id=btn style="left:70px;width:940px;top:1262px;height:210px;border-radius:105px;background:var(--o);box-shadow:0 34px 70px rgba(255,115,0,.42);display:flex;align-items:center;justify-content:center;gap:30px;color:#fff;font-size:112px;font-weight:800;letter-spacing:-.02em">${ic('ph','background:#fff;border-radius:50%;width:124px;height:124px;flex:none').replace('<svg','<svg style="stroke:#ff7300;width:66px;height:66px"')}<span id=num style="white-space:nowrap">${[...'77718 67777'].map(d=>d==' '?'<i style="display:inline-block;width:26px"></i>':`<i class=dg style="display:inline-block;font-style:normal">${d}</i>`).join('')}</span></div>
<div class="a c" id=wa style="top:1504px;font-size:46px;font-weight:700">Call ya WhatsApp &nbsp;<span class=o>•</span>&nbsp; Free counselling</div>
<div class="a c" id=ct9 style="top:1590px;font-size:46px;font-weight:700">Mhow <span class=o>•</span> Indore <span class=o>•</span> Live Online</div><div class="a c" id=url style="top:1676px;font-size:58px;font-weight:800">decodespark.in</div></div>`,S[10]);

const pop=(e,t,a,ex='')=>{const k=spring(P(t,a,.9));css(e,{opacity:P(t,a,.16),transform:`translateY(${(1-k)*110}px) scale(${.82+.18*k}) ${ex}`})};
const F=[
t=>{cut(S[0],t,S[0].l);const h=h1.querySelectorAll('.h');h[0].style.display=t<1.12?'':'none';rise(h[1],t,1.12,.09)},
t=>{cut(S[1],t,S[1].l);const h=h1b.querySelectorAll('.h'),e=h1b.querySelector('#en');h[0].style.display=t<2?'':'none';rise(h[0],t,.35,.12);rise(h[1],t,2.0,.1);const z=out(P(t,2.7,.4));css(e,{opacity:z,transform:`translateX(${(1-z)*-60}px)`});
  const q=(t%.86)/.86,beat=Math.exp(-q*7)+.7*Math.exp(-Math.abs(q-.3)*22);h1b.querySelector('#vig').style.opacity=.6+.4*beat},
t=>{cut(S[2],t,S[2].l);orbit(t,out(P(t,.25,1.1)));drawLogo(L2,t-.05);L2.style.transform=`scale(${1+t*.012})`;rise(c2,t,1.9,.1);rise(c2b,t,.95,.1)},
t=>{cut(S[3],t,S[3].l);rise(g3.querySelector('.h'),t,.1,.1);const g=g3.querySelectorAll('.g');pop(g[0],t,.3);pop(g[1],t,1.6);pop(g[2],t,2.65);g3.querySelector('#live').style.opacity=.65+.35*Math.cos(t*8);
  [...g3.querySelector('#days').children].forEach((d,i)=>{const k=back(P(t,i<5?2.8+i*.07:3.3+(i-5)*.1,.3)),b=i<5?'#ff7300':'#00154f';css(d,{background:k>0?b:'rgba(255,255,255,.22)',transform:`scale(${.86+.14*k})`})})},
t=>{cut(S[4],t,S[4].l);const x=io(P(t,3.8,.45));g4.querySelectorAll('.q').forEach((e,i)=>{pop(e,t,C4[i][3],`translateX(${x*(i%2?1300:-1300)}px) rotate(${x*(i%2?14:-14)}deg)`)});
  const k=spring(P(t,4.05,.9)),n=g4.querySelector('#n18');css(n,{opacity:P(t,4.05,.12),transform:`scale(${2.2-1.2*k})`});n.firstElementChild.textContent=Math.round(lerp(1,18,out(P(t,4.05,.6))));
  [...g4.querySelector('#mq').children].forEach((r,i)=>{r.style.transform=`translateX(${(i%2?-520:40)+(i%2?1:-1)*(t-4.2)*95+(1-out(P(t,4.15+i*.1,.6)))*(i%2?-1900:1500)}px)`})},
t=>{rise(t5,t,.1,.12);strike.querySelector('path').style.strokeDashoffset=1-io(P(t,.55,.25));strike.style.opacity=t>.55?1:0;ph.forEach((e,i)=>{const p=PH[i],k=out(P(t,p[6],.38));clip(e.firstElementChild,p[0],(t-p[6])*30);css(e,{opacity:P(t,p[6],.08),transform:`translate(${(1-k)*(i%2?300:-300)}px,${(1-k)*-160}px) rotate(${p[5]+(1-k)*(i%2?26:-26)+Math.sin(t*1.3+i)*.5}deg) scale(${1+(1-k)*.5})`});const b=back(P(t,p[6]+.28,.3));css(tg[i],{opacity:b>0?1:0,transform:`rotate(${p[10]}deg) scale(${b})`})})},
t=>{cut(S[6],t,S[6].l);S[6].l[0].e.style.filter='brightness(1.08) blur(5px)';rise(g6.querySelector('.h'),t,.05,.12);const s=g6.querySelector('#sheet'),k=out(P(t,0,.4));s.style.transform=`translateY(${(1-k)*1400}px)`;const m=s.querySelectorAll('.cm');[.2,1.5,1.95,3.15].forEach((a,i)=>{const q=spring(P(t,a,.8));css(m[i],{opacity:P(t,a,.1),transform:`scale(${.5+.5*q})`,transformOrigin:'0 0'})})},
t=>{cut(S[7],t,S[7].l);const k=out(P(t,.05,.7)),q=out(P(t,.55,.7)),f=Math.sin(t*1.1);
  css(lt,{transform:`perspective(1900px) translate(${q*150}px,${(1-k)*1500-q*170}px) rotateY(${-10-f*5}deg) rotateZ(${lerp(-4,9,q)}deg) scale(.92)`});
  css(ct,{opacity:P(t,.4,.1),transform:`perspective(1900px) translate(${lerp(0,-24,q)}px,${(1-q)*1300+q*70}px) rotateY(${(1-q)*-70+9+f*5}deg) rotateX(${6-f*3}deg) rotateZ(-4deg)`});rise(h7,t,1.05,.1)},
t=>{cut(S[8],t,S[8].l);g8.querySelectorAll('.j').forEach((e,i)=>{const a=J[i][2],n=J.filter((x,q)=>q>i).reduce((s,x)=>s+out(P(t,x[2],.45)),0),k=spring(P(t,a,.9));css(e,{opacity:P(t,a,.15)*cl(1-(n-2.2)*1.2),transform:`translateY(${(1-k)*160-n*206}px) scale(${1-n*.03})`});e.querySelector('.tick').style.strokeDashoffset=1-P(t,a+.35,.3)});rise(g8.querySelector('#h8'),t,.2,.12)},
t=>{cut(S[9],t,S[9].l);const h=h9.querySelectorAll('.h');[0,1.9,3.4].forEach((a,i)=>{const n=[1.9,3.4,9][i];h[i].style.display=t>=a&&t<n?'':'none';rise(h[i],t,a+.08,.09)})},
t=>{cut(S[10],t,S[10].l);orbit9(t+3,out(P(t,.2,1.1)));drawLogo(L9,t-.05);rise(e9.querySelector('.h'),t,1.75,.09);const b=e9.querySelector('#btn'),k=spring(P(t,2.1,.9)),pu=t>6?1+.022*Math.sin((t-6)*Math.PI*2):1;css(b,{opacity:P(t,2.1,.12),transform:`scale(${(.6+.4*k)*pu})`});
  const D=[2.88,3.22,3.54,4,4.24,4.68,4.92,5.22,5.5,5.8];e9.querySelectorAll('.dg').forEach((d,i)=>{const z=back(P(t,D[i]-.05,.28));css(d,{opacity:z>0?1:.0,transform:`translateY(${(1-z)*60}px) scale(${.6+.4*z})`})});
  [['#wa',2.7],['#ct9',2.9],['#url',3.1]].forEach(([s,a])=>{const e=e9.querySelector(s),z=out(P(t,a,.5));css(e,{opacity:z,transform:`translateY(${(1-z)*40}px)`})})}
];
window.renderAt=async t=>{let i=T.findIndex((a,k)=>t<T[k+1]);if(i<0||i>10)i=10;
  S.forEach((s,k)=>s.style.display=k==i?'':'none');F[i](t-T[i]);
  wm.style.display=(i<3||i==10||i==7||(i==3&&t-T[3]<1.5)||(i==9&&t-T[9]>3.35))?'none':'';
  grain.style.display=[2,5,10].includes(i)?'none':'';const gf=Math.floor(t*24);grain.style.backgroundPosition=`${gf*397%1080}px ${gf*811%1920}px`;
  // star wipes into the two logo scenes, soft whips elsewhere
  let w=0,wi=0;for(const c of [T[2],T[10]]){const a=P(t,c-.42,.42),b=P(t,c,.45);if(a>0&&b<1){w=a<1?Math.pow(a,2.4):1;wi=b}}
  const [p,q]=wipe.children;wipe.style.display=w?'':'none';p.setAttribute('transform',`scale(${w*42}) rotate(${w*45})`);wipe.style.opacity=wi?1-out(wi):1;q.setAttribute('transform',`scale(${Math.max(0,w-.35)/.65*42}) rotate(${w*45})`);
  let f=0;for(const c of [T[3],T[4],T[5],T[6],T[7],T[8],T[9]])if(t>=c&&t<c+.3)f=.55*(1-(t-c)/.3)**2;flash.style.opacity=f;flash.style.display=f?'':'none';
  await Promise.all(pend.splice(0));};
Promise.all([document.fonts.ready,...[500,600,700,800].map(w=>document.fonts.load(w+' 40px J')),document.fonts.load('700 40px C'),...[...document.images].map(i=>i.decode())]).then(()=>window.ready=1);
