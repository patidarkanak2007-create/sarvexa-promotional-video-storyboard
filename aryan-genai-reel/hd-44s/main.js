// Energy cut: no boxes. Bright full-screen characters, one cut per phrase, giant type on the voice, everything punches on the beat.
const C=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),Q=(t,a,b)=>C((t-a)/(b-a)),L=(a,b,k)=>a+(b-a)*k,exp=x=>x>=1?1:1-2**(-10*x),spring=x=>x<=0?0:1-Math.exp(-8*x)*Math.cos(15*x);
const CY='#19e3ff',RD='#ff3b50',GR='#2dff9b',WH='#fff',YE='#ffd23d';
const root=document.getElementById('root');let pend=[],D,P,LG;
const $=(p,css,html,cls='abs')=>{const e=document.createElement('div');e.className=cls;e.style.cssText=css||'';if(html!=null)e.innerHTML=html;p.appendChild(e);return e};
const at=(x,y,w,h)=>`left:${x}px;top:${y}px;width:${w}px;height:${h}px;`;
// footage: folder, first, last frame, source size, focus point (0-1), base zoom
const IC={bot:'<rect x=18 y=32 width=64 height=48 rx=14 /><path d="M50 32V16M36 52v6M64 52v6M8 50v14M92 50v14"/>',doc:'<path d="M22 8h38l20 20v64H22z"/><path d="M60 8v20h20M36 48h30M36 62h30M36 76h18"/>',ok:'<path d="M12 54l26 26 50-58"/>',x:'<path d="M18 18l64 64M82 18L18 82"/>',link:'<path d="M42 58l16-16M36 46L22 60a14 14 0 0 0 20 20l14-14M64 54l14-14a14 14 0 0 0-20-20L44 34"/>',lock:'<rect x=18 y=44 width=64 height=46 rx=10 /><path d="M30 44V30a20 20 0 0 1 40 0v14"/>'};
const ico=(k,s,c,w=10)=>`<svg width=${s} height=${s} viewBox="0 0 100 100" fill=none stroke="${c}" stroke-width=${w} stroke-linecap=round stroke-linejoin=round style="display:block;overflow:visible;filter:drop-shadow(0 0 22px ${c})">${IC[k]}</svg>`;
// one entry per phrase: footage, zoom, flip, key colour, effect, icon
const SH=[
[[1.02,YE],[1.02,CY],[1.05,RD,'glitch'],[1.12,RD,'error']],
[[1.02,CY],[1.02,CY],[1.02,CY,'spam'],[1.02,CY],[1.02,CY],[1.08,RD,'','x']],
[[1.02,CY],[1.02,CY],0,[1.02,CY,'hot']],
[[1.04,YE,'hot'],[1.02,CY,'hot'],[1.02,CY,'price'],[1.15,RD,'price']],
[[1.02,YE,'q'],[1.02,WH],[1.06,CY,'hot']],
[[1.02,CY,'hot','bot'],[1.02,CY],[1.02,CY,'hot','doc'],[1.1,CY],[1.02,GR,'','ok'],[1.02,CY,'hot','ok'],[1.02,CY],[1.05,RD,'glitch','x']],
[[1.02,YE,'hot'],[1.02,CY],[1.02,GR,'confetti'],[1.02,CY],[1.1,YE,'hot']],
[[1.02,YE],[1.02,CY],[1.02,GR]],
[[1.02,RD,'strike'],[1.02,CY],[1.02,CY],[1.02,CY,'genai'],1,1]];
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
 const[z,col,fx,ic]=cfg,im=document.createElement('img'),h=1920*z,w=h*1215/2160;im.className='abs';
 im.style.cssText=at((1080-w)/2,(1920-h)/2,w,h);cam.appendChild(im);sh.im=im;sh.f=`${n}_${k}`;
 if(col==RD)$(cam,'inset:0;background:#ff3b50;mix-blend-mode:soft-light;opacity:.55');
 $(cam,'inset:0;background:linear-gradient(transparent 45%,rgba(4,8,18,.38) 64%,rgba(4,8,18,.72) 100%)');
 if(0){sh.ry=$(e,'inset:0;mix-blend-mode:screen',`<svg width=1080 height=1920>${[...Array(44)].map((_,i)=>{const g=i/44*6.283+.07*(i%3),r=760+(i*97)%260,q=.012+.014*((i*7)%5)/4;return `<path fill="${i%3?'#fff':col}" opacity="${.35+.4*((i*13)%7)/7}" d="M${540+Math.cos(g)*r} ${760+Math.sin(g)*r}L${540+Math.cos(g-q)*1900} ${760+Math.sin(g-q)*1900}L${540+Math.cos(g+q)*1900} ${760+Math.sin(g+q)*1900}Z"/>`}).join('')}</svg>`)}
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
const HIT=new Set(['hot','confetti','error']);
window.renderAt=async t=>{pend=[];const beat=(t%BT)/BT,pu=Math.exp(-7*beat);let fl=0,sk=0;
shots.forEach((s,i)=>{const on=!s.end&&t>=s.a-1e-6&&t<s.b-1e-6;s.e.style.display=on?'':'none';if(!on)return;const u=t-s.a,d=s.b-s.a,k=1-exp(Q(u,0,.26)),dir=i%4;
 const hit=HIT.has(s.fx);fl=Math.max(fl,(hit?.32:0)*(1-Q(u,0,.09)));const am=(hit?12:s.fx=='glitch'?14:3)*Math.exp(-9*u);
 const sx=Math.sin(t*91+i)*am,sy=Math.cos(t*77+i)*am,ix=0,iy=0;
 if(s.logo){s.cam.style.transform=`scale(${1+.05*u+.03*pu})`;s.lg.style.scale=L(.4,1,spring(u));s.tx.style.scale=spring(u-.18);return}
 s.cam.style.transform=`translate(${sx}px,${sy}px) scale(${1.03+.05*u+.1*(1-exp(Q(u,0,.3)))+.018*pu})`;
 {const f=Math.min(D.nf[s.f]-1,Math.max(0,Math.round(u*30))),src=`clip/${s.f}/${f+1}.jpg`;if(s.im.u!==src){s.im.u=src;s.im.src=src;pend.push(s.im.decode().catch(()=>console.error(src)))}}
 s.L.forEach((l,j)=>{l.style.transform=`translate(${sx*.6}px,${sy*.6}px) scale(${1+(l.u?.055:.02)*pu+.05*u}) rotate(${l.u?-2.5:-1.5}deg)`;[...l.children].forEach(q=>{const a=q.t*Math.min(d*.62,.8),v=spring((u-a)*1.15);q.style.opacity=Q(u,a,a+.035);q.style.transform=`translateY(${(1-v)*70}px) scale(${L(l.u?2:1.35,1,v)})`});
  if(l.u&&(s.fx=='glitch'||s.fx=='error')){const g=(Math.sin(t*61)>.1?1:.3)*(10+16*pu);l.style.textShadow=`${g}px 0 0 rgba(0,229,255,.85),${-g}px 0 0 rgba(255,255,255,.55),0 10px 40px rgba(0,8,24,.8)`}});
 if(s.ic){s.ic.style.transform=`scale(${spring(u-.06)*(1+.12*pu)}) rotate(${Math.sin(t*9)*6}deg)`}
 if(s.ry){s.ry.style.transform=`rotate(${Math.floor(t*15)*17%360}deg)`;s.ry.style.transformOrigin='540px 760px';s.ry.style.opacity=.35+.55*Math.exp(-3*u)+.25*pu}
 if(s.g)s.g.style.opacity=.45+.55*pu;
 if(s.pr){s.pr.style.transform=`scale(${1+.06*pu})`;[...s.pr.children].forEach((q,j)=>q.style.opacity=j&&(Math.floor(t*12)+j)%5==0?.25:1)}
 if(s.st)s.st.style.transform=`rotate(-7deg) scaleX(${exp(Q(u,.3,.5))})`;
 if(s.cf)s.cf.forEach((e,j)=>{const an=j*2.399,sp=900+((j*53)%9)*130,m=(1-Math.exp(-2.8*u))/2.8;e.style.translate=`${Math.cos(an)*sp*m*1.3}px ${(Math.sin(an)*sp*1.7-500)*m+700*u*u*.6}px`;e.style.rotate=u*(300+j*37)+'deg'});
 if(s.sp)s.sp.forEach((e,j)=>{const v=spring(u-j*.05);e.style.opacity=u>j*.05?.95:0;e.style.transform=`scale(${v}) rotate(${(j*7)%11-5}deg)`})});
const v=t-ea,on=v>=0;en.style.display=on?'':'none';if(on){const cl=P[8][5]-ea,z=D.end-t;fl=0;el.style.scale=L(.3,1,spring(v))*(1+.02*pu);e1.style.scale=spring(v-.12);e2.style.scale=spring(v-.4)*(1+.045*pu+.18*Math.exp(-5*Math.max(0,v-cl))*(v>cl));e2.style.rotate=Math.sin(t*30)*1.6*Math.exp(-2.5*Math.max(0,v-cl))+'deg';e3.style.scale=spring(v-cl-.25);e4.style.scale=spring(v-cl-.45)*(1+.04*pu);if(z<.14)en.style.filter=`brightness(${L(.1,1,z/.14)})`;else en.style.filter=''}
wh.style.opacity=fl;st.style.opacity=sk>.05&&!on?.8*sk:0;st.style.transform=`translateY(${(t*4200)%900-450}px)`;
await Promise.all(pend)};
await Promise.all([...document.images].filter(i=>i.src).map(i=>i.decode().catch(()=>{})));await renderAt(0);window.ready=1}
init().catch(e=>console.error(e.stack));
