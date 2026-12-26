const C=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),P=(t,a,b)=>C((t-a)/(b-a)),L=(a,b,k)=>a+(b-a)*k;
const io=x=>x<.5?8*x**4:1-(-2*x+2)**4/2,out=x=>1-(1-x)**4,exp=x=>x>=1?1:1-2**(-10*x),back=x=>1+2.2*(x-1)**3+1.2*(x-1)**2,sm=x=>x*x*(3-2*x);
const $=(p,tag,cls,css,html)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(css)e.style.cssText=css;if(html!=null)e.innerHTML=html;p.appendChild(e);return e};
const root=document.getElementById('root'),star=(s,c='#ff6f0a',g=1)=>`<svg width=${s} height=${s} viewBox="-100 -100 200 200" style="display:block;overflow:visible;${g?`filter:drop-shadow(0 0 ${s*.1}px rgba(255,170,70,.95)) drop-shadow(0 0 ${s*.35}px rgba(255,111,10,.7))`:''}"><path fill="${c}" d="M0-100C9-32 32-9 100 0C32 9 9 32 0 100C-9 32-32 9-100 0C-32-9-9-32 0-100Z"/></svg>`;
let D,T,seqs=[];
const vis=(e,b)=>{e.style.display=b?'':'none';return b};
const tf=(e,x,y,s=1,r=0,o)=>{e.style.transform=`translate(${x}px,${y}px) rotate(${r}deg) scale(${s})`;if(o!=null)e.style.opacity=o};
// image sequence element
function Seq(par,name,n,css){const e=$(par,'img','',css);e.className='abs';seqs.push(e);e.at=t=>{const f=C(Math.floor(t*30)+1,1,n),u=`seq/${name}/${String(f).padStart(4,'0')}.jpg`;if(e.u!==u){e.u=u;e.src=u;pend.push(e.decode().catch(()=>{}))}};return e}
let pend=[];
const im=(p,n,css,cls)=>{const e=$(p,'img',cls||'fill',css);e.src='img/'+n;return e};
// masked line reveal
function Title(par,lines,css,size){const b=$(par,'div','abs h',css);b.style.fontSize=size+'px';b.ls=lines.map(l=>{const w=$(b,'div','','overflow:hidden;padding:.09em .04em .03em;margin:-.05em 0');return $(w,'div','','will-change:transform',l)});b.at=(t,a,z)=>{const q=vis(b,t>a-.01&&t<z);if(q)b.ls.forEach((l,i)=>{const i1=exp(P(t,a+i*.09,a+i*.09+.75)),o1=P(t,z-.3,z)**3;l.style.transform=`translateY(${(1-i1)*110-o1*112}%)`})};return b}

async function init(){
D=await (await fetch('data.json')).json();const LG=await (await fetch('logo.json')).json();
const Logo=(p,css,s)=>{const w=$(p,'div','abs',css+`;width:${870*s}px;height:${600*s}px`),o={};for(const n in LG){const[x,y,a,b]=LG[n],e=$(w,'img','abs',`left:${x*s}px;top:${y*s}px;width:${a*s}px;height:${b*s}px`);e.src=`img/logo_${n}.png`;o[n]=e}w.p=o;return w};


const S=bg=>$(root,'div','sc','background:'+bg),NV='#070d45',OR='#ff6f0a',GD='#ffd27a',PU='#5b2bd0',T=D.T,q=D.q,rad='border-radius:';
const spring=x=>x<=0?0:1-Math.exp(-6.5*x)*Math.cos(11*x),pop=(u,s)=>spring(u-s),slam=(e,u,s,k=1.6)=>{const p=exp(P(u,s,s+.45));e.style.opacity=P(u,s,s+.08);e.style.scale=L(k,1,p)};
// video frame element: file name = timeline frame number
const RG={"a": [0, 125], "b": [126, 251], "g": [252, 359], "h": [360, 419], "j": [420, 521], "n": [522, 593], "k": [594, 679], "o": [660, 803]};
const Clip=(p,n,css,ext='jpg')=>{const e=$(p,'img','abs',css);e.at=t=>{const f=C(Math.floor(t*24+.01),RG[n][0],RG[n][1]),u=`clip/${n}/${f}.${ext}`;if(e.u!==u){e.u=u;e.src=u;pend.push(e.decode().catch(()=>console.error('clip',u)))}};return e};
const person=(s,c)=>`<svg width=${s} height=${s} viewBox="0 0 100 100"><circle cx=50 cy=36 r=19 fill="${c}"/><path d="M14 100c0-25 16-38 36-38s36 13 36 38z" fill="${c}"/></svg>`;
const ico=(k,s,c,w=6)=>`<svg width=${s} height=${s} viewBox="0 0 100 100" fill=none stroke="${c}" stroke-width=${w} stroke-linecap=round stroke-linejoin=round>${{img:'<rect x=10 y=16 width=80 height=68 rx=12 /><circle cx=34 cy=40 r=8 /><path d="M12 76l26-22 16 14 14-12 20 18"/>',vid:'<rect x=8 y=20 width=84 height=60 rx=14 /><path d="M42 37l22 13-22 13z"/>',post:'<rect x=20 y=8 width=60 height=84 rx=8 /><path d="M34 28h32M34 44h32M34 70h18"/>',cls:'<rect x=8 y=12 width=84 height=52 rx=7 /><path d="M28 90l10-26M72 90L62 64M26 30h32M26 44h20"/>',live:'<rect x=12 y=16 width=76 height=52 rx=8 /><path d="M4 84h92M44 31l18 11-18 11z"/>',chat:'<path d="M14 18h72v50H46L28 84V68H14z"/><path d="M32 36h36M32 50h22"/>',pen:'<path d="M18 82l6-24 42-42 18 18-42 42z M58 24l18 18"/>',heart:'<path d="M50 84C10 56 12 22 34 20c10 0 14 8 16 12 2-4 6-12 16-12 22 2 24 36-16 64z"/>'}[k]}</svg>`;
const glass=(p,x,y,w,h,r=56)=>$(p,'div','abs gl',`left:${x}px;top:${y}px;width:${w}px;height:${h}px;${rad}${r}px`);
const shade=(p,a,b)=>$(p,'div','abs',`left:0;top:${a}px;width:1080px;height:${b-a}px;background:linear-gradient(transparent,rgba(4,6,40,.82) 60%)`);

/* A: presenter + comment boxes */
const A=S(NV),Av=Clip(A,'a','left:-1124px;top:0;width:3413px;height:1920px');shade(A,1000,1920);
const cbox=(x,y,w,bg,av,nm)=>{const e=$(A,'div','abs',`left:${x}px;top:${y}px;width:${w}px;padding:34px 38px 26px 174px;${rad}52px;background:#fff;color:#0b1030;box-shadow:0 34px 80px rgba(2,3,40,.5);transform-origin:${x<80?'8%':'92%'} 100%`,
 `<div class=abs style="left:34px;top:34px;width:112px;height:112px;${rad}56px;background:${bg};overflow:hidden;display:grid;place-items:end center">${av}</div><div style="font-weight:600;font-size:40px;line-height:1.1;color:#6a6f92">${nm}</div>`);
 e.tx=$(e,'div','',`font-weight:800;font-size:70px;line-height:1.12;min-height:${w>800?82:160}px;padding-top:6px`);e.ft=$(e,'div','','display:flex;gap:22px;align-items:center;margin-top:4px;font-weight:700;font-size:38px;color:#6a6f92;line-height:1',`<span class=hh style="display:block;width:52px;height:52px">${ico('heart',52,'#8a8fb0',7)}</span><span style="padding-top:8px">Reply</span>`);e.h=e.ft.querySelector('.hh');return e};
const k1=cbox(50,880,940,'#e5dfff',person(104,PU),'आपका सवाल'),k2=cbox(120,1130,910,OR,`<div style="position:absolute;inset:14px">${star(84,'#fff',0)}</div>`,'दूसरा सवाल');
const rdy=$(A,'div','abs h',`right:30px;top:1318px;padding:26px 40px 10px;${rad}30px;background:${NV};color:${GD};font-size:84px;line-height:1;white-space:nowrap;box-shadow:0 20px 50px rgba(2,3,40,.5),inset 0 0 0 5px ${GD}`,'AI READY');
const hearts=[...Array(9)].map((_,i)=>$(A,'div','abs','left:0;top:0',ico('heart',90,'#ff3d6e',8).replace('fill=none','fill="#ff3d6e"')));
const typ=(e,s,p)=>{const n=Math.round(C(p,0,1)*s.length);e.innerHTML=s.slice(0,n)+(p<1?`<span style="color:${OR}">|</span>`:'')};

/* B: glass widgets */
const B=S(NV),Bv=Clip(B,'b','left:-991px;top:0;width:3413px;height:1920px');shade(B,1000,1920);
const b1=glass(B,290,840,500,540,90);b1.innerHTML=`<div class="abs h" style="left:0;top:56px;width:500px;text-align:center;font-size:400px;line-height:.86">1</div><div class=abs style="left:0;top:414px;width:500px;text-align:center;font-weight:700;font-size:66px">चीज़ का फर्क</div>`;
const b2=glass(B,60,800,960,280,84);b2.innerHTML=`<div class="abs h" style="left:60px;top:66px;font-size:112px;line-height:1.1;letter-spacing:0">AI चलाना</div><div class=abs id=bst style="left:62px;top:186px;font-weight:600;font-size:50px;opacity:.85"></div>`;
const bw=$(b2,'div','abs',`right:46px;top:62px;width:300px;height:156px;${rad}78px;box-shadow:inset 0 6px 18px rgba(0,0,0,.35)`),bk=$(bw,'div','abs',`left:12px;top:12px;width:132px;height:132px;${rad}66px;background:#fff;box-shadow:0 10px 24px rgba(0,0,0,.35)`);
const b3=[['img','Image'],['vid','Video'],['post','Poster']].map(([k,l],i)=>{const e=glass(B,60+i*330,1110,300,290,72);e.innerHTML=`<div style="display:grid;justify-items:center;padding-top:42px;gap:16px">${ico(k,140,i==0?GD:i==1?'#fff':'#ffb27a')}<div style="font-weight:800;font-size:56px;line-height:1">${l}</div></div>`;return e});

/* collage tools */
const rnd=s=>{let a=s*7919+13;return()=>(a=(a*16807)%2147483647)/2147483647};
const torn=(w,h,s,j=9,st=26)=>{const r=rnd(s),p=[];for(let x=0;x<w;x+=st)p.push([x,r()*j]);for(let y=0;y<h;y+=st)p.push([w-r()*j,y]);for(let x=w;x>0;x-=st)p.push([x,h-r()*j]);for(let y=h;y>0;y-=st)p.push([r()*j,y]);return `clip-path:polygon(${p.map(a=>a[0].toFixed(1)+'px '+a[1].toFixed(1)+'px').join(',')})`};
const scrap=(p,x,y,w,h,bg,s,rot,inner='',j)=>{const o=$(p,'div','abs',`left:${x}px;top:${y}px;width:${w}px;height:${h}px;filter:drop-shadow(0 5px 5px rgba(30,20,60,.2)) drop-shadow(0 24px 30px rgba(30,20,60,.2))`);o.i=$(o,'div','abs',`inset:0;background:${bg};${torn(w,h,s,j)}`,inner);o.r=rot;return o};
const tape=(p,x,y,r,c='rgba(255,210,122,.82)')=>$(p,'div','abs',`left:${x}px;top:${y}px;width:220px;height:62px;background:${c};transform:rotate(${r}deg);${torn(220,62,x+3,7,9)}`);
const board=()=>{const b=S('#f6f4ef url(img/paper.jpg) 0 0/1080px 1920px');return b};
const photo=(p,n,x,y,w,h,s,rot,m=22)=>{const o=scrap(p,x-m,y-m,w+2*m,h+2*m,'#fff',s,rot,'',8);const f=$(o.i,'div','abs',`left:${m}px;top:${m}px;width:${w}px;height:${h}px;overflow:hidden`);o.v=(Array.isArray(n)?n:[n]).map(k=>Clip(f,k,`left:0;top:0;width:${w}px;height:${h}px;object-fit:cover`));tape(o,(w+2*m)/2-110,-26,-3+s%5);return o};
const strip=(p,x,y,w,h,bg,c,txt,sz,s,rot)=>scrap(p,x,y,w,h,bg,s,rot,`<div class="abs h" style="inset:0;display:grid;place-items:center;text-align:center;font-size:${sz}px;color:${c};line-height:1;padding-top:${sz*.17}px;white-space:nowrap">${txt}</div>`,12);
const fly=(e,u,s,dx,dy,dr=18)=>{const p=pop(u,s);vis(e,u>=s);e.style.transform=`translate(${(1-p)*dx}px,${(1-p)*dy}px) rotate(${e.r+(1-p)*dr}deg)`};

/* G: orbit */
const Gg=S('#fff'),gv=$(Gg,'div','abs',`left:0;top:330px;width:1080px;height:1594px;overflow:hidden;${rad}70px 70px 0 0`),GX='left:-877px;top:0;width:2834px;height:1594px';
const gb=Clip(gv,'g',GX),o0=$(gv,'div','abs','inset:0;isolation:isolate'),gf=Clip(gv,'g',GX,'webp'),o1=$(gv,'div','abs','inset:0;isolation:isolate;z-index:10');shade(gv,900,1594).style.zIndex=9;
const OC=[540,830,500,175],ring=(p,b)=>$(p,'div','abs','left:0;top:0',`<svg width=1080 height=1594 style="display:block"><g transform="rotate(-7 ${OC[0]} ${OC[1]})"><path d="M${OC[0]-OC[2]} ${OC[1]}A${OC[2]} ${OC[3]} 0 0 ${b?1:0} ${OC[0]+OC[2]} ${OC[1]}" fill=none stroke="${b?'rgba(255,255,255,.55)':'#fff'}" stroke-width=5 stroke-dasharray="4 18" stroke-linecap=round /></g></svg>`);const r0=ring(o0,1),r1=ring(o1,0);
const TP=[['pen','Prompts','#fff',NV],['img','AI Images',OR,'#fff'],['chat','ChatGPT',NV,'#fff'],['vid','AI Video',GD,NV],['post','Graphic Design',PU,'#fff'],['pen','Content','#fff',NV]];
const ch=TP.map(([k,l,b,c])=>[o0,o1].map(p=>$(p,'div','abs',`left:0;top:0;width:0;height:0`,`<div style="position:absolute;transform:translate(-50%,-50%);display:flex;align-items:center;gap:14px;white-space:nowrap;padding:16px 30px 16px 22px;${rad}50px;background:${b};color:${c};font-weight:700;font-size:48px;line-height:1;box-shadow:0 16px 36px rgba(2,3,40,.45)">${ico(k,54,c,8)}<span style="padding-top:9px">${l}</span></div>`)));
const gl=Logo(Gg,'left:70px;top:44px',.44),gt=$(Gg,'div','abs h',`left:500px;top:96px;width:560px;font-size:86px;line-height:.98;color:${NV}`,`GENERATIVE<br>AI <span style="color:${OR}">COURSE</span>`);

/* H: students at work, full screen */
const Hh=S(NV),hv=[0,1,2].map(i=>Clip(Hh,'h',i?`left:${[0,-700,-1750][i]}px;top:0;width:2851px;height:1920px`:'left:-290px;top:0;width:1659px;height:1920px'));shade(Hh,900,1920);
const hT=glass(Hh,50,1090,980,400,90);hT.innerHTML=`<div class="abs h" style="left:0;top:64px;width:980px;text-align:center;font-size:108px;line-height:1.2;letter-spacing:0;white-space:nowrap"><span style="color:${GD}">असली</span> PROJECTS</div><div class=abs id=hsub style="left:0;top:232px;width:980px;text-align:center;font-weight:800;font-size:84px;line-height:1.2">Practical अनुभव</div>`;
/* M: six months, live online */
const M=S(NV),mj=Clip(M,'j','left:-1167px;top:0;width:3413px;height:1920px');shade(M,900,1420);$(M,'div','abs',`left:0;top:1325px;width:1080px;height:595px;background:linear-gradient(#0d1258,#0a0a34);${rad}60px 60px 0 0`);
const mg=[0,1].map(i=>{const e=glass(M,i?560:60,1010,460,390,84);e.innerHTML=i?`<div style="display:grid;justify-items:center;padding-top:58px;gap:26px">${ico('live',180,'#ffb27a')}<div style="font-weight:800;font-size:72px;line-height:1;white-space:nowrap">Live Online</div></div>`:`<div class="abs h" id=mnum style="left:0;top:46px;width:460px;text-align:center;font-size:270px;line-height:.86">6</div><div class=abs style="left:0;top:272px;width:460px;text-align:center;font-weight:800;font-size:84px;line-height:1.1">महीने</div>`;return e});
/* J: support */
const J=S(NV),Jv=Clip(J,'n','left:-60px;top:0;width:1280px;height:1920px');shade(J,900,1600);const jb=$(J,'div','abs',`left:0;top:1590px;width:1080px;height:330px;background:linear-gradient(${NV},#0a0a34);${rad}60px 60px 0 0`,`<div style="font-weight:600;font-size:42px;line-height:1.3;text-align:center;padding-top:52px;color:#dfe2ff">Career guidance and support.<br>Not a job guarantee.</div>`);
const jg=glass(J,50,930,980,440,96);jg.innerHTML=`<svg class=abs style="left:40px;top:40px" width=360 height=360 viewBox="0 0 360 360"><circle cx=180 cy=180 r=156 fill=none stroke="rgba(255,255,255,.22)" stroke-width=30 /><circle id=arc cx=180 cy=180 r=156 fill=none stroke="${OR}" stroke-width=30 stroke-linecap=round pathLength=1 stroke-dasharray="0 2" transform="rotate(-90 180 180)"/></svg><div class="abs h" id=jn style="left:40px;top:182px;width:360px;text-align:center;font-size:100px;line-height:1;color:${GD}">100%</div>`;const jt=$(jg,'div','abs h','left:440px;top:130px;font-size:103px;line-height:.98;white-space:nowrap','JOB<br>SUPPORT');

const jc=$(J,'div','abs h',`left:110px;top:1408px;width:860px;padding:26px 0 8px;text-align:center;${rad}50px;background:${OR};font-size:62px;line-height:1.1;letter-spacing:0;white-space:nowrap;box-shadow:0 20px 50px rgba(2,3,40,.5)`,'+ Completion Certificate');
/* Q: he looks up and smiles while the presenter speaks */
const Qq=S(NV),Qv=Clip(Qq,'k','left:-170px;top:0;width:1472px;height:1920px');shade(Qq,900,1920);
/* I: end card */
const I=S('#030a2e'),Iv=Clip(I,'o','left:-100px;top:-40px;width:1280px;height:1920px'),Id=$(I,'div','abs','left:0;top:1450px;width:1080px;height:470px;background:linear-gradient(transparent,#030a2e 35%)'),il=$(I,'div','abs',`left:90px;top:210px;width:900px;height:640px;${rad}80px;background:#fff;box-shadow:0 40px 110px rgba(0,0,0,.5)`),iL=Logo(il,'left:58px;top:50px',.9),ic=$(I,'div','abs',`left:50px;top:826px;width:980px;height:700px;${rad}80px;background:linear-gradient(165deg,#1a2a86,#141052 60%,#0a0d3c);box-shadow:0 40px 110px rgba(0,0,0,.5),inset 0 2px 0 rgba(255,255,255,.4),inset 0 0 0 2px rgba(255,255,255,.16)`);
const i1=$(ic,'div','abs h','left:0;top:62px;width:980px;text-align:center;font-size:124px;letter-spacing:0;line-height:1.3;white-space:nowrap','आज ही Call करें'),bn=$(ic,'div','abs',`left:40px;top:252px;width:900px;height:190px;${rad}95px;background:${OR};overflow:hidden;box-shadow:0 20px 60px rgba(255,111,10,.45)`),dg=[...'7415525567'].map((x,i)=>$(bn,'div','abs h',`left:${38+i*82.4}px;top:46px;width:82px;text-align:center;font-size:136px;line-height:1;letter-spacing:0`,x)),bsn=$(bn,'div','abs','top:-40px;width:110px;height:280px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.5),transparent);transform:rotate(16deg)');
const in2=[['decodespark.in',478,76],['decodespark77@gmail.com',578,62]].map(([x,y,s])=>$(ic,'div','abs',`left:0;top:${y}px;width:980px;text-align:center;font-weight:700;font-size:${s}px;line-height:1.2;color:${y<500?GD:'#fff'}`,x));

const wipe=$(root,'div','abs','left:0;top:0;width:2600px;height:2600px;z-index:44',star(2600,OR,0)),fl=$(root,'div','abs','inset:0;background:#fff;z-index:43'),cap=$(root,'div');cap.id='cap';
await document.fonts.load('800 50px A','Aआ');await document.fonts.load('600 50px A','Aआ');await document.fonts.ready;await Promise.all([...document.images].filter(i=>i.src).map(i=>i.decode().catch(()=>console.error('img',i.src))));await new Promise(r=>{const i=new Image;i.onload=r;i.src='img/paper.jpg'});
const {bst,mnum,arc,jn}=window;
window.renderAt=async t=>{pend=[];const N=Math.max(0,T.findIndex((x,i)=>t>=x&&(i==T.length-1||t<T[i+1]))),u=t-T[N];
if(vis(A,N<2)){Av.at(t);typ(k1.tx,'क्या AI मेरी job ले लेगा?',L(.3,1,P(t,.2,2.2)));
 const g=P(t,q.grab,q.grab+.4);k1.style.transform=`translate(${Math.sin(g*22)*14*(1-g)}px,${N==1?-40*exp(P(u,0,.4)):0}px) scale(${(t<.02?1:.9+.1*pop(t,0))*(N==1?1-.08*exp(P(u,0,.4)):1)}) rotate(-1.5deg)`;
 if(vis(k2,N==1)){const p=pop(u,.02);typ(k2.tx,'या मुझे job के लिए तैयार करेगा?',P(u,.15,1.95));k2.style.transform=`translateY(${(1-p)*400}px) scale(${.6+.4*p}) rotate(1.5deg)`}
 const r=q.ready;vis(rdy,t>=r);slam(rdy,t,r,2);rdy.style.transform='rotate(4deg)';hearts.forEach((e,i)=>{const p=P(t,r+i*.05,r+.95+i*.05);if(vis(e,p>0&&p<1))tf(e,840+i%3*62+Math.sin(p*7+i)*22,1300-p*(420+i%3*90),.5+.7*Math.sin(p*3.1),Math.sin(p*6+i)*18,1-p**3)})}
if(vis(B,N==2)){Bv.at(t);const c=q.sw,o=q.on;
 vis(b1,t<c+.2);{const p=pop(u,.12),z=P(t,c,c+.2);b1.style.transform=`scale(${(.5+.5*p)*(1-.4*z)}) translateY(${Math.sin(t*2)*8}px)`;b1.style.opacity=P(u,.12,.25)*(1-z)}
 vis(b2,t>=c);{const p=pop(t,c);b2.style.transform=`translateY(${(1-p)*300+Math.sin(t*2)*6}px) scale(${.8+.2*p})`;const n=io(P(t,o,o+.26));bk.style.left=L(12,156,n)+'px';bw.style.background=n>.5?OR:'rgba(255,255,255,.28)';bst.textContent=n>.5?'ON: अब आप तैयार हैं':'OFF';}
 b3.forEach((e,i)=>{const s=o+.18+i*.12;vis(e,t>=s);const p=pop(t,s);e.style.transform=`translateY(${(1-p)*260+Math.sin(t*2+i)*7}px) scale(${.6+.4*p})`})}
if(vis(Gg,N==5&&t<q.proj)){gb.at(t);gf.at(t);[gb,gf].forEach(e=>e.style.transform=`scale(${1+.008*u})`);gl.style.transform=`scale(${.6+.4*pop(u,.1)})`;slam(gt,t,q.course,1.4);
 const e0=exp(P(u,.15,1.1));[r0,r1].forEach(e=>e.style.opacity=e0);ch.forEach((pr,i)=>{const a=i/6*6.2832+u*1.15+(1-e0)*-3,c=Math.cos(a),s=Math.sin(a),R=L(.25,1,e0),th=-7*Math.PI/180,x0=c*OC[2]*R*.86,y0=s*OC[3]*R,x=OC[0]+x0*Math.cos(th)-y0*Math.sin(th),y=OC[1]+x0*Math.sin(th)+y0*Math.cos(th),d=(s+1)/2;pr.forEach((e,z)=>{if(vis(e,(s>=0)==(z==1))){tf(e,x,y,L(.58,1,d)*e0,0,P(u,.15,.35));e.style.zIndex=Math.round(d*100);e.style.filter=`brightness(${L(.62,1,d)})`}})})}
if(vis(Hh,N==5&&t>=q.proj)){const v=t-q.proj,k=v<22/24-.005?0:v<41/24-.005?1:2;hv.forEach((e,i)=>{if(vis(e,i==k)){e.at(t);e.style.transform=`scale(${1.02+.03*v})`;e.style.transformOrigin=['620px','1240px','2290px'][i]+' 800px'}});const p=pop(v,.12);hT.style.transform=`translateY(${(1-p)*500}px)`;slam(hT.lastChild,v,1.15,1.4)}
if(vis(M,N==6)){mj.at(t);const p=pop(t,q.cls-.1);vis(mg[0],t>=q.cls-.1);mg[0].style.transform=`translateY(${Math.sin(t*2)*7}px) scale(${.5+.5*p})`;mnum.textContent=Math.min(6,1+Math.floor(P(t,q.cls-.1,q.cls+.4)*5.01));vis(mg[1],t>=q.onl);const r=pop(t,q.onl);mg[1].style.transform=`translate(${(1-r)*500}px,${Math.sin(t*2+1)*7}px)`}
if(vis(J,N==7&&t>=q.sup)){const v=t-q.sup;Jv.at(t);Jv.style.transform=`scale(${1.01+.08*(1-out(P(v,0,.45)))+.012*v})`;const p=pop(v,.03);jg.style.transform=`translateY(${(1-p)*400}px) scale(${.7+.3*p})`;arc.setAttribute('stroke-dasharray',`${out(P(v,.05,.95))} 2`);slam(jn,v,.08,1.6);slam(jt,t,q.sup2,1.5);slam(jc,v,1.5,1.4)}
if(vis(Qq,N==8&&t<q.card)){Qv.at(t);Qv.style.transform=`scale(${1.02+.012*u})`}
if(vis(I,N==8&&t>=q.card)){const u=t-q.card+.15;Iv.at(t);{Iv.style.filter='blur(14px) brightness(.42) saturate(.8)';Iv.style.transform='scale(1.08)'}const p=pop(u,.3);il.style.transform=`translateY(${(1-p)*-900}px) scale(${.8+.2*p})`;const r=pop(u,.62);ic.style.transform=`translateY(${(1-r)*1300}px)`;slam(i1,u,.95,1.4);dg.forEach((e,i)=>{const s=1.25+i*.06;e.style.opacity=P(u,s,s+.06);e.style.transform=`translateY(${(1-pop(u,s))*-160}px)`});bn.style.transform=`scale(${1+.02*Math.sin(Math.max(0,u-2.4)*5)})`;bsn.style.left=L(-200,1000,sm(P((u-2.2+9)%2,0,.8)))+'px';in2.forEach((e,i)=>{const s=[2.1,2.35][i];e.style.opacity=P(u,s,s+.25);e.style.translate=`0 ${(1-out(P(u,s,s+.4)))*40}px`})}
let wo=0;[T[3],q.card].forEach(x=>{const p=P(t,x-.18,x+.24);if(p>0&&p<1){wo=1;const s=p<.43?exp(p/.43)*1.9:1.9*(1-exp((p-.43)/.57));tf(wipe,-760,-340,s,p*70)}});vis(wipe,wo);
let fo=0;[T[2],q.proj,T[6],q.sup,T[8]].forEach(s=>{if(t>=s&&t<s+.2)fo=.7*(1-P(t,s,s+.2))});vis(fl,fo>0);fl.style.opacity=fo;
const g=D.caps.find(c=>t>=c.s&&t<c.e),lt=false;if(vis(cap,!!g)){if(cap.k!==g.s){cap.k=g.s;cap.innerHTML='<div class=in>'+g.w.map(w=>`<span>${w.t}</span>`).join(' ')+'</div>'}[...cap.firstChild.children].forEach((e,z)=>{const w=g.w[z],on=t>=w.s,now=on&&(z==g.w.length-1||t<g.w[z+1].s);e.style.background=now?OR:lt?'#fff':'transparent';e.style.color=now||!lt?'#fff':NV;e.style.textShadow=lt||now?'none':'0 4px 18px rgba(2,3,40,.8)';e.style.opacity=on?1:lt?.8:.6;e.style.transform=`scale(${!on||w.s==0?1:.7+.3*Math.min(1.12,pop(t,w.s))}) rotate(${now?-1.5:0}deg)`})}
await Promise.all(pend)};
window.ready=1}
init().catch(e=>console.error(e.stack));
