// Energy cut: no boxes. Bright full-screen characters, one cut per phrase, giant type on the voice, everything punches on the beat.
const C=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),Q=(t,a,b)=>C((t-a)/(b-a)),L=(a,b,k)=>a+(b-a)*k,exp=x=>x>=1?1:1-2**(-10*x),spring=x=>x<=0?0:1-Math.exp(-8*x)*Math.cos(15*x);
const CY='#19e3ff',RD='#ff3b50',GR='#2dff9b',WH='#fff',YE='#ffd23d';
const root=document.getElementById('root');let pend=[],D,P,LG;
const $=(p,css,html,cls='abs')=>{const e=document.createElement('div');e.className=cls;e.style.cssText=css||'';if(html!=null)e.innerHTML=html;p.appendChild(e);return e};
const at=(x,y,w,h)=>`left:${x}px;top:${y}px;width:${w}px;height:${h}px;`;
// footage: folder, first, last frame, source size, focus point (0-1), base zoom
const F={AS:['9_280_0',2,44,920,1200,.47,.3],SM:['9_280_0',48,93,920,1200,.6,.3],LA:['9_175_0',121,140,960,1440,.3,.25],LO:['9_175_0',141,168,960,1440,.3,.25],HS:['9_175_0',178,239,960,1440,.45,.25],DU:['6_30_20',120,139,1960,1320,.33,.3],TY:['6_30_20',150,188,1960,1320,.55,.4],TM:['6_30_20',195,213,1960,1320,.8,.3],TS:['6_30_20',195,213,1960,1320,.3,.4],LP:['6_80_20',31,56,1960,1320,.42,.5],VD:['6_80_20',60,85,1960,1320,.55,.35],PC:['6_80_20',216,240,1960,1320,.33,.35],G1:['6_225_0',2,28,1244,1440,.55,.3]};
const IC={bot:'<rect x=18 y=32 width=64 height=48 rx=14 /><path d="M50 32V16M36 52v6M64 52v6M8 50v14M92 50v14"/>',doc:'<path d="M22 8h38l20 20v64H22z"/><path d="M60 8v20h20M36 48h30M36 62h30M36 76h18"/>',ok:'<path d="M12 54l26 26 50-58"/>',x:'<path d="M18 18l64 64M82 18L18 82"/>',link:'<path d="M42 58l16-16M36 46L22 60a14 14 0 0 0 20 20l14-14M64 54l14-14a14 14 0 0 0-20-20L44 34"/>',lock:'<rect x=18 y=44 width=64 height=46 rx=10 /><path d="M30 44V30a20 20 0 0 1 40 0v14"/>'};
const ico=(k,s,c,w=10)=>`<svg width=${s} height=${s} viewBox="0 0 100 100" fill=none stroke="${c}" stroke-width=${w} stroke-linecap=round stroke-linejoin=round style="display:block;overflow:visible;filter:drop-shadow(0 0 22px ${c})">${IC[k]}</svg>`;
// one entry per phrase: footage, zoom, flip, key colour, effect, icon
const SH=[
[['AS',1.0,0,YE,'dark'],['AS',1.5,0,CY,'dark'],['AS',1.9,0,RD,'glitch'],['AS',1.25,0,RD,'error']],
[['G1',1.05,0,CY],['DU',1.1,0,CY],['TY',1.15,0,CY,'spam'],['TS',1.05,0,CY],['TY',1.5,0,CY],['AS',1.7,0,RD,'stop','x']],
[['TM',1.05,0,CY],['TM',1.45,0,CY,'','link'],0,['HS',1.32,0,CY,'rays']],
[['SM',1.15,0,YE,'slam'],['HS',1.45,0,CY,'slam'],['AS',1.3,0,CY,'price'],['AS',1.8,0,RD,'price']],
[['AS',1.55,0,YE,'q'],['TY',1.2,0,WH],['HS',1.35,0,CY,'rays']],
[['TS',1.1,0,CY,'slam','bot'],['VD',1.15,0,CY],['TY',1.25,0,CY,'slam','doc'],['DU',1.1,0,CY],['DU',1.5,0,GR,'','ok'],['PC',1.1,0,CY,'slam','ok'],['AS',1.2,0,CY],['AS',1.75,0,RD,'glitch','x']],
[['G1',1.2,0,YE,'rays'],['PC',1.2,0,CY],['HS',1.32,0,GR,'confetti'],['TM',1.15,0,CY],['TM',1.6,0,YE,'shock']],
[['SM',1.1,0,YE],['TY',1.25,0,CY],['SM',1.55,0,GR,'rays']],
[['TY',1.4,0,RD,'strike'],['HS',1.32,0,CY,'rays'],['SM',1.2,0,CY],['SM',1.5,0,CY,'genai'],1,1]];
let BPM=128,BT=60/BPM;
const fit=(e,max,cap)=>{e.style.fontSize='100px';const w=[...e.children].reduce((a,c)=>a+c.offsetWidth+20,0);e.style.fontSize=Math.min(cap,100*max/w)+'px'};
const shots=[];
async function init(){
D=await(await fetch('data.json')).json();P=D.P;LG=await(await fetch('logo.json')).json();
await document.fonts.load('800 100px A','Aa');await document.fonts.ready;
const stage=$(root,'',null,'f'),flat=D.cap;let idx=0;const all=P.flat();
const N=(n,k)=>{const i=P.slice(0,n).reduce((a,p)=>a+p.length,0)+k;return i+1<all.length?all[i+1]:D.end};
const Lg=(p,x,y,s)=>{const w=$(p,at(x,y,870*s,600*s));for(const n in LG){const[a,b,c,d]=LG[n],i=document.createElement('img');i.className='abs';i.src=`img/logo_${n}.png`;i.style.cssText=at(a*s,b*s,c*s,d*s);w.appendChild(i)}return w};
P.forEach((pp,n)=>pp.forEach((s,k)=>{const text=flat[idx++][2],cfg=SH[n][k],a=n+k?s:0,b=N(n,k),e=$(stage,'',null,'f'),sh={a,b,e,n,k,fx:cfg&&cfg[4]||''};shots.push(sh);if(cfg===1){sh.end=1;return}
 const cam=$(e,'',null,'f');sh.cam=cam;
 if(cfg===0){sh.logo=1;cam.style.background='#fff';sh.lg=Lg(cam,110,520,.99);sh.tx=$(cam,'top:1230px;font-size:96px;color:#0E1A2B;text-shadow:none',`<span>GEN AI BATCH</span>`,'w');return}
 const[f,z,fl,col,fx,ic]=cfg,[dir,f0,f1,W,H,fx0,fy0]=F[f],im=document.createElement('img'),sc=Math.max(1920/H,1080/W)*z,w=W*sc,h=H*sc,x=C(540-fx0*w,1080-w,0),y=C(620-fy0*h,1920-h,0);im.className='abs';
 im.style.cssText=at(x,y,w,h)+`filter:${fx=='dark'?'brightness(1.35) contrast(1.15) saturate(.9)':fx=='stop'?'grayscale(1) brightness(.75) contrast(1.25)':'brightness(1.24) contrast(1.14) saturate(1.25)'}`;cam.appendChild(im);sh.im=im;sh.f=[dir,f0,f1];
 $(cam,`inset:0;background:linear-gradient(200deg,${fx=='dark'||fx=='error'?'#5d86d8,#1b3d78':col==RD?'#ff9aa6,#7d2a44':'#e6f4ff,#7fb0ea'});mix-blend-mode:multiply;opacity:${fx=='dark'||fx=='error'?1:.55}`);
 $(cam,'inset:0;background:linear-gradient(rgba(7,10,15,.05),transparent 35%,rgba(7,16,40,.42) 62%,rgba(8,18,46,.8) 92%)');
 if(['rays','slam','confetti','shock'].includes(fx)){sh.ry=$(e,'inset:0;mix-blend-mode:screen',`<svg width=1080 height=1920>${[...Array(44)].map((_,i)=>{const g=i/44*6.283+.07*(i%3),r=760+(i*97)%260,q=.012+.014*((i*7)%5)/4;return `<path fill="${i%3?'#fff':col}" opacity="${.35+.4*((i*13)%7)/7}" d="M${540+Math.cos(g)*r} ${760+Math.sin(g)*r}L${540+Math.cos(g-q)*1900} ${760+Math.sin(g-q)*1900}L${540+Math.cos(g+q)*1900} ${760+Math.sin(g+q)*1900}Z"/>`}).join('')}</svg>`)}
 // giant type: the capitalised word gets its own line
 const ws=text.split(' '),up=x=>/%|^\d+$/.test(x)||/^[A-Z0-9%!?]{2,}[!?.]?$/.test(x)&&x!=x.toLowerCase(),lines=[];ws.forEach(q=>{const u=up(q),l=lines[lines.length-1];if(l&&l.u==u&&!(u&&fx!='q'&&l.w.length>=2))l.w.push(q);else lines.push({u,w:[q]})});
 sh.L=lines.map(l=>{const d=$(e,'',l.w.map(x=>`<span>${x}</span>`).join(''),'w');d.style.color=l.u?col:WH;d.style.fontStretch=l.u?'125%':'112%';fit(d,l.u?850:780,l.u?330:124);d.u=l.u;d.fs=parseFloat(d.style.fontSize);if(l.u)d.style.textShadow=`0 0 60px ${col}88,0 10px 40px rgba(0,8,24,.8)`;return d});
 let hh=sh.L.reduce((a,d)=>a+d.fs*.98,0),yy=1330-hh/2;sh.L.forEach(d=>{d.style.top=yy+'px';yy+=d.fs*.98});let c=0;const tot=ws.length;sh.L.forEach(d=>[...d.children].forEach(q=>q.t=(c++)/tot));
 if(ic)sh.ic=$(e,at(430,1330-hh/2-250,220,220),ico(ic,220,col));
 if(fx=='error')sh.g=$(e,'inset:0;background:radial-gradient(circle at 50% 60%,transparent 30%,rgba(255,30,60,.55))');
 if(fx=='price'){sh.pr=$(e,'top:250px;font-size:230px;color:#fff;letter-spacing:.02em','<span>₹</span><span>_</span><span>_</span><span>_</span><span>_</span>','w')}
 if(fx=='strike'){sh.st=$(e,`left:60px;top:1330px;width:960px;height:26px;background:${WH};transform-origin:0 50%`)}
 if(fx=='confetti')sh.cf=[...Array(70)].map((_,i)=>$(e,`left:540px;top:900px;width:${16+i%3*9}px;height:${30-i%4*5}px;border-radius:4px;background:${[CY,GR,YE,'#fff','#4d7bff'][i%5]}`));
 if(fx=='confetti')$(e,'left:0;top:1560px;width:1080px;text-align:center;font-size:42px;font-weight:600;opacity:.9','Illustrative story');
 if(fx=='spam')sh.sp=[...Array(10)].map((_,i)=>$(e,`left:${60+(i*137)%620}px;top:${120+i*92}px;font-size:${56+(i*23)%40}px;font-weight:800;color:${i%2?CY:WH};white-space:nowrap;text-shadow:0 4px 18px rgba(0,8,24,.8)`,'Ctrl+C  Ctrl+V'));
}));
// end card: full white screen, no boxes
const ea=P[8][4],en=$(root,'background:#fff',null,'f'),eb=$(en,'inset:0;background:radial-gradient(900px 900px at 50% 34%,#fff,#dff4ff 75%,#bfe6ff)'),el=Lg(en,105,250,1),e1=$(en,'top:960px;font-size:128px;color:#0E1A2B;text-shadow:none;font-stretch:112%','<span>decodespark.in</span>','w'),e2=$(en,'top:1130px;font-size:166px;color:#ff5a00;text-shadow:none;font-stretch:112%','<span>7415525567</span>','w'),e3=$(en,'top:1310px;font-size:66px;color:#0E1A2B;text-shadow:none;letter-spacing:0;font-weight:700','<span>decodespark77@gmail.com</span>','w'),e4=$(en,'top:1420px;font-size:104px;color:#0b6bff;text-shadow:none;font-stretch:112%','<span>Comment GENAI</span>','w');fit(e1,900,140);fit(e2,960,190);
const wh=$(root,'inset:0;background:#fff'),st=$(root,'inset:0;opacity:0',`<svg width=1080 height=1920>${[...Array(26)].map((_,i)=>`<rect x=${(i*173)%1080} y=${(i*389)%1920} width=${3+i%4*2} height=${260+(i*71)%420} fill="#fff" opacity="${.25+.1*(i%5)}"/>`).join('')}</svg>`);
const HIT=new Set(['slam','confetti','shock','error','rays']);
window.renderAt=async t=>{pend=[];const beat=(t%BT)/BT,pu=Math.exp(-7*beat);let fl=0,sk=0;
shots.forEach((s,i)=>{const on=!s.end&&t>=s.a-1e-6&&t<s.b-1e-6;s.e.style.display=on?'':'none';if(!on)return;const u=t-s.a,d=s.b-s.a,k=1-exp(Q(u,0,.26)),dir=i%4;
 const hit=HIT.has(s.fx);fl=Math.max(fl,(hit?.75:.28)*(1-Q(u,0,.13)));const am=(hit?26:s.fx=='glitch'?20:9)*Math.exp(-7*u)+3*pu;
 const sx=Math.sin(t*91+i)*am,sy=Math.cos(t*77+i)*am,ix=dir==0?k*420:dir==1?-k*420:0,iy=dir==2?k*620:dir==3?-k*620:0;sk=Math.max(sk,k);
 if(s.logo){s.cam.style.transform=`scale(${1+.05*u+.03*pu})`;s.lg.style.scale=L(.4,1,spring(u));s.tx.style.scale=spring(u-.18);return}
 s.cam.style.transform=`translate(${sx+ix}px,${sy+iy}px) scale(${1.05+(s.fx=='stop'?0:.14*u)+.45*k+.045*pu}) rotate(${(i%2?1:-1)*(1.2+k*5)}deg)`;s.cam.style.filter=k>.05?`blur(${k*16}px)`:'';
 {const[dn,f0,f1]=s.f,n=f1-f0,x=s.fx=='stop'?0:u*30,m=x%(2*n),f=Math.round(f0+(m<n?m:2*n-m)),src=`clip/${dn}/${f}.jpg`;if(s.im.u!==src){s.im.u=src;s.im.src=src;pend.push(s.im.decode().catch(()=>console.error(src)))}}
 s.L.forEach((l,j)=>{l.style.transform=`translate(${sx*.6}px,${sy*.6}px) scale(${1+(l.u?.055:.02)*pu+.05*u}) rotate(${l.u?-2.5:-1.5}deg)`;[...l.children].forEach(q=>{const a=q.t*Math.min(d*.62,.8),v=spring((u-a)*1.15);q.style.opacity=Q(u,a,a+.035);q.style.transform=`translateY(${(1-v)*70}px) scale(${L(l.u?2:1.35,1,v)})`});
  if(l.u&&(s.fx=='glitch'||s.fx=='error')){const g=(Math.sin(t*61)>.1?1:.3)*(10+16*pu);l.style.textShadow=`${g}px 0 0 rgba(0,229,255,.85),${-g}px 0 0 rgba(255,255,255,.55),0 10px 40px rgba(0,8,24,.8)`}});
 if(s.ic){s.ic.style.transform=`scale(${spring(u-.06)*(1+.12*pu)}) rotate(${Math.sin(t*9)*6}deg)`}
 if(s.ry){s.ry.style.transform=`rotate(${Math.floor(t*15)*17%360}deg)`;s.ry.style.transformOrigin='540px 760px';s.ry.style.opacity=.35+.55*Math.exp(-3*u)+.25*pu}
 if(s.g)s.g.style.opacity=.45+.55*pu;
 if(s.pr){s.pr.style.transform=`scale(${1+.06*pu})`;[...s.pr.children].forEach((q,j)=>q.style.opacity=j&&(Math.floor(t*12)+j)%5==0?.25:1)}
 if(s.st)s.st.style.transform=`rotate(-7deg) scaleX(${exp(Q(u,.3,.5))})`;
 if(s.cf)s.cf.forEach((e,j)=>{const an=j*2.399,sp=900+((j*53)%9)*130,m=(1-Math.exp(-2.8*u))/2.8;e.style.translate=`${Math.cos(an)*sp*m*1.3}px ${(Math.sin(an)*sp*1.7-500)*m+700*u*u*.6}px`;e.style.rotate=u*(300+j*37)+'deg'});
 if(s.sp)s.sp.forEach((e,j)=>{const v=spring(u-j*.05);e.style.opacity=u>j*.05?.95:0;e.style.transform=`scale(${v}) rotate(${(j*7)%11-5}deg)`})});
const v=t-ea,on=v>=0;en.style.display=on?'':'none';if(on){const cl=P[8][5]-ea,z=D.end-t;fl=Math.max(fl,.8*(1-Q(v,0,.15)));el.style.scale=L(.3,1,spring(v))*(1+.02*pu);e1.style.scale=spring(v-.12);e2.style.scale=spring(v-.4)*(1+.045*pu+.18*Math.exp(-5*Math.max(0,v-cl))*(v>cl));e2.style.rotate=Math.sin(t*30)*1.6*Math.exp(-2.5*Math.max(0,v-cl))+'deg';e3.style.scale=spring(v-cl-.25);e4.style.scale=spring(v-cl-.45)*(1+.04*pu);if(z<.14)en.style.filter=`brightness(${L(.1,1,z/.14)})`;else en.style.filter=''}
wh.style.opacity=fl;st.style.opacity=sk>.05&&!on?.8*sk:0;st.style.transform=`translateY(${(t*4200)%900-450}px)`;
await Promise.all(pend)};
await Promise.all([...document.images].filter(i=>i.src).map(i=>i.decode().catch(()=>{})));await renderAt(0);window.ready=1}
init().catch(e=>console.error(e.stack));
