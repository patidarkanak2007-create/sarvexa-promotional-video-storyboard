const T=gsap.timeline({paused:true,defaults:{ease:'expo.out',duration:.7}}),H=[],stage=document.getElementById('stage');
// GSAP would tween transformPerspective toward 0 (extreme distortion near the end), so set it statically.
const _from=T.from.bind(T);T.from=(tg,v,p)=>{if(v.transformPerspective){gsap.set(tg,{transformPerspective:v.transformPerspective});v={...v};delete v.transformPerspective}return _from(tg,v,p)};
const S=[0,3.2,8,15.2,24,33,38.6,47.7,54.3,62,69.6,77,81.4];
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,t)=>a+(b-a)*t,pr=(t,a,d)=>cl((t-a)/d),eo=x=>1-Math.pow(1-x,4),eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,back=x=>1+2.2*Math.pow(x-1,3)+1.2*Math.pow(x-1,2);
const MP='M301 191H953V806H480V640H301ZM381 270V562H480V364H633A145 138 0 0 1 633 640H562V730H873V270ZM562 443V562H633A64 59.5 0 0 0 633 443Z';
const CP='M521 768V403H633A104 99 0 0 1 633 601H341V231H913V768H480';
const mark=(st='',id='')=>`<svg ${id?`id="${id}"`:''} viewBox="301 191 652 615" style="${st}"><path fill="currentColor" fill-rule="evenodd" d="${MP}"/></svg>`;
const markDraw=id=>`<svg viewBox="301 191 652 615" style="width:100%"><mask id="${id}m"><path id="${id}" d="${CP}" pathLength="1" stroke-dasharray="1 1" stroke="#fff" stroke-width="92" fill="none" stroke-miterlimit="9"/></mask><g mask="url(#${id}m)"><path fill="currentColor" fill-rule="evenodd" d="${MP}"/></g></svg>`;
const tick='<svg viewBox="0 0 20 20"><path d="M4 10.5l4 4 8-9" stroke="currentColor" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>',ck=(s='')=>`<span class="ck" style="${s}">${tick}</span>`;
const box=(x,y,w,h)=>`left:${x}px;top:${y}px;${w?`width:${w}px;`:''}${h?`height:${h}px;`:''}`;
// words -> chars;  *word* becomes a cut-paper highlight
const words=(s,cls='')=>s.split(' ').map(w=>w=='|'?'<br>':/^\*/.test(w)?`<span class="w hl ${cls}"><i></i><b>${w.replace(/\*/g,'')}</b></span>`:`<span class="w ${cls}">${[...w].map(c=>`<span class="c">${c}</span>`).join('')}</span>`).join(' ');
function headIn(sel,t,fx='flip'){ // text effects
  const c=$$(sel+' .c'),h=$$(sel+' .hl');
  if(fx=='flip')T.from(c,{yPercent:70,rotationX:-100,opacity:0,transformOrigin:'50% 100% -30px',transformPerspective:700,duration:.7,stagger:.018,ease:'back.out(1.6)'},t);
  if(fx=='cut')T.from(c,{y:i=>[-90,70,-50,90][i%4],rotation:i=>[-28,20,34,-16][i%4],opacity:0,scale:1.5,duration:.55,stagger:.02,ease:'back.out(1.4)'},t);
  if(fx=='wide')T.from(c,{x:i=>(i-c.length/2)*26,opacity:0,filter:'blur(14px)',duration:.8,stagger:.01,ease:'expo.out'},t);
  h.forEach((e,i)=>{const d=t+.3+i*.12;T.from($('i',e),{scaleX:0,duration:.45,ease:'expo.inOut'},d);T.from($('b',e),{opacity:0,duration:.01},d+.2);T.from(e,{rotation:-5,duration:.7,ease:'elastic.out(1,.5)'},d+.2)});
}
const pop=(s,t,o={})=>T.from(s,{scale:.55,opacity:0,y:40,duration:.65,ease:'back.out(1.7)',...o},t);
const slap=(s,t,o={})=>T.from(s,{scale:1.6,opacity:0,rotation:'+=14',duration:.45,ease:'back.out(1.5)',...o},t);
const show=(s,t)=>T.fromTo(s,{opacity:0},{opacity:1,duration:.02,ease:'none'},t),hide=(s,t)=>T.to(s,{opacity:0,duration:.02,ease:'none'},t);
function draw(s,t,d=.8,e='power2.inOut'){$$(s).forEach(p=>{p.setAttribute('pathLength',1);p.setAttribute('stroke-dasharray','1 1.01')});T.fromTo(s,{strokeDashoffset:1.005},{strokeDashoffset:0,duration:d,ease:e},t)}
function type(sel,txt,t0,d,caretEnd=99){const e=$(sel);H.push(t=>{const n=Math.floor(pr(t,t0,d)*txt.length),on=t<caretEnd&&(n<txt.length&&n>0||Math.floor(t*2.5)%2==0);e.innerHTML=txt.slice(0,n)+`<span style="display:inline-block;width:0"><span style="display:block;position:absolute;width:.09em;height:1.1em;margin-top:-.92em;background:currentColor;opacity:${on?1:0}"></span></span>`})}
let seed=1;const R=()=>(seed=(seed*16807)%2147483647)/2147483647;
function torn(n=26,k=3){const p=[];for(let i=0;i<n;i++)p.push([i/n*100,R()*k]);for(let i=0;i<n;i++)p.push([100-R()*k*.6,i/n*100]);for(let i=n;i>0;i--)p.push([i/n*100,100-R()*k]);for(let i=n;i>0;i--)p.push([R()*k*.6,i/n*100]);return 'polygon('+p.map(q=>q.map(v=>v.toFixed(2)+'%').join(' ')).join()+')'}
// white-collage backdrop pieces: [kind,x,y,w,h,rot]
function collage(n,t,P){return P.map(([k,x,y,w,h,r],i)=>{const id=`co${n}_${i}`;let inn='';
 if(k=='blue')inn=`<div style="position:absolute;inset:0;background:#fff;clip-path:${torn()}"></div><div style="position:absolute;inset:9px;background:linear-gradient(135deg,#1a24ff,#0109b4);clip-path:${torn()}"></div>`;
 if(k=='navy')inn=`<div style="position:absolute;inset:0;background:#070a3c;clip-path:${torn(20,4)}"></div>`;
 if(k=='amber')inn=`<div style="position:absolute;inset:0;background:#ffc23d;clip-path:${torn(20,4)}"></div>`;
 if(k=='sky')inn=`<div style="position:absolute;inset:0;background:#b9ccff;clip-path:${torn(22,3)}"></div>`;
 if(k=='half')inn=`<div style="position:absolute;inset:0;border-radius:50%;background:radial-gradient(#0a12f2 34%,transparent 37%) 0 0/20px 20px;-webkit-mask:linear-gradient(120deg,#000 20%,transparent 85%)"></div>`;
 if(k=='rule')inn=`<div style="position:absolute;inset:0;background:repeating-linear-gradient(#fff 0 34px,#0a12f22e 34px 36px);clip-path:${torn()}"></div>`;
 if(k=='mark')inn=`<div style="color:#0a12f2">${mark('width:100%')}</div>`;
 Q.push(()=>T.from('#'+id,{x:(x+w/2-960)*.7,y:(y+h/2-540)*.9,rotation:r+(i%2?40:-40),scale:1.3,duration:.8,ease:'back.out(1.1)'},t+i*.045));
 H.push(q=>{const e=$('#'+id+' >div');e.style.transform=`translate(${Math.sin(q*.5+i*2)*(8+i*2)}px,${Math.cos(q*.42+i)*(7+i)}px) rotate(${Math.sin(q*.35+i)*1.4}deg)`});
 return `<div id="${id}" class="a" style="${box(x,y,w,h)}transform:rotate(${r}deg)"><div style="position:absolute;inset:0;${k=='half'||k=='mark'?'':'filter:drop-shadow(0 12px 16px #070a3c33)'}">${inn}</div></div>`}).join('')}
const paperBg=(n,t,P)=>`<div class="dots"></div>${collage(n,t,P)}<div class="grain"></div>`;
function inkBg(n,mx=1150,my=-120,ms=1100){const id='ib'+n;
 H.push(t=>{const e=$('#'+id);e.children[0].style.transform=`translate(${Math.sin(t*.22+n)*60}px,${Math.cos(t*.2+n)*40}px) rotate(${t*14+n*50}deg)`;
  [1,2,3].forEach(k=>{const a=t*(.34+.07*k)+k*2.1+n;e.children[k].style.transform=`translate(${960+Math.cos(a)*(820-k*90)}px,${540+Math.sin(a)*(400-k*50)}px)`})});
 const ball=(s,c)=>`<div class="a" style="left:${-s/2}px;top:${-s/2}px;width:${s}px;height:${s}px;border-radius:50%;background:radial-gradient(circle at 34% 28%,${c});box-shadow:0 30px 60px #00023e66"></div>`;
 return `<div id="${id}" class="a" style="inset:0"><div class="a" style="left:${mx}px;top:${my}px;width:${ms}px;opacity:.5"><svg viewBox="0 0 100 100"><g fill="none" stroke-linecap="round"><circle cx="50" cy="50" r="44" stroke="#3a4dff" stroke-width="9" pathLength="100" stroke-dasharray="62 38"/><circle cx="50" cy="50" r="30" stroke="#4a5cff" stroke-width="7" pathLength="100" stroke-dasharray="40 14 26 20"/><circle cx="50" cy="50" r="18" stroke="#3a4dff" stroke-width="5" pathLength="100" stroke-dasharray="70 30"/></g></svg></div>${ball(150,'#a9b8ff,#5468ff 45%,#1722ff')}${ball(90,n==1?'#fff3cf,#ffc23d 45%,#e58a00':'#8fa0ff,#3c4eff 50%,#0f18d8')}${ball(210,'#7f92ff,#1c28ff 50%,#0106a0')}</div><div class="grain"></div>`}
const bez=(a,b,v)=>v?`M${a[0]} ${a[1]}C${a[0]} ${mix(a[1],b[1],.55)} ${b[0]} ${mix(a[1],b[1],.45)} ${b[0]} ${b[1]}`:`M${a[0]} ${a[1]}C${mix(a[0],b[0],.5)} ${a[1]} ${mix(a[0],b[0],.5)} ${b[1]} ${b[0]} ${b[1]}`;
const Q=[];function add(n,cls,html){const d=document.createElement('div');d.id='s'+n;d.className='sc '+cls;d.innerHTML=html;stage.appendChild(d);Q.splice(0).forEach(f=>f())}
// scene-local hook
const HK=(n,f)=>H.push(t=>{if(t>=S[n-1]-.05&&t<=S[n]+.6)f(t)});

// small lockup: mark + wordmark, h = mark height
const lockup=(h,col,id='')=>`<div ${id?`id="${id}"`:''} style="display:flex;align-items:center;gap:${h*.32}px;color:${col}">${mark(`height:${h}px;width:${h*1.06}px`)}<div class="wm" style="position:static;width:${h*3}px"></div></div>`;

// PO product logo (panda), always on white
const po=w=>`<img src="lib/po-icon.png" style="width:${w};display:block">`,poTile=s=>`<span style="display:grid;place-items:center;overflow:hidden;width:${s}px;height:${s}px;border-radius:${s*.28}px;background:#fff;box-shadow:0 10px 26px #00023e40">${po('92%')}</span>`;
