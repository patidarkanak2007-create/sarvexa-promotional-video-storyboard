// Coaching-ad style: presenter talks to camera, proof screens take over, one yellow keyword at a time, a pill that never leaves.
const C=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),Q=(t,a,b)=>C((t-a)/(b-a)),L=(a,b,k)=>a+(b-a)*k,exp=x=>x>=1?1:1-2**(-10*C(x)),spring=x=>x<=0?0:1-Math.exp(-9*x)*Math.cos(13*x);
const YE='#ffe500',OR='#ff5a00',NV='#0E1A2B';const root=document.getElementById('root');let pend=[];
const $=(p,css,html,cls='abs')=>{const e=document.createElement('div');e.className=cls;e.style.cssText=css||'';if(html!=null)e.innerHTML=html;p.appendChild(e);return e};
const at=(x,y,w,h)=>`left:${x}px;top:${y}px;width:${w}px;height:${h}px;`;
const NF={a:126,b:126,g:108,j:102,x1:80,x2:130,x3:80,x4:110,x5:70,x6:70,x7:70};
const vid=(p,n,css)=>{const i=document.createElement('img');i.className='abs';i.style.cssText=css;p.appendChild(i);i.go=u=>{const z=n[0]=='x'?1:0,s=`clip/${n}/${C(Math.round(u*24),0,NF[n]-1)+z}.jpg`;if(i.u!==s){i.u=s;i.src=s;pend.push(i.decode().catch(()=>console.error(s)))}};return i};
async function init(){const D=await(await fetch('data.json')).json(),LG=await(await fetch('logo.json')).json();
await document.fonts.load('800 90px A','Aaक₹');await document.fonts.ready;
const Lg=(p,x,y,s)=>{const w=$(p,at(x,y,870*s,600*s));for(const n in LG){const[a,b,c,d]=LG[n],i=document.createElement('img');i.className='abs';i.src=`img/logo_${n}.png`;i.style.cssText=at(a*s,b*s,c*s,d*s);w.appendChild(i)}return w};
const paper='background:radial-gradient(1100px 900px at 30% 20%,#fff,#eef2f7 70%,#dfe6ef)',shade='background:linear-gradient(transparent 52%,rgba(0,0,0,.62) 82%)';
const S={},mk=(n,a,b)=>{const e=$(root,'',null,'f');S[n]={e,a,b};return e};
// A hook
let e=mk('A',D.A,D.B);const A=vid(e,'a',at(0,0,1080,1920));$(e,'inset:0;'+shade);
const hk=$(e,'top:150px;font-size:150px;color:#fff;text-shadow:0 6px 0 #000,0 0 40px rgba(0,0,0,.55);font-stretch:110%',`<div style="color:${YE}">AI vs JOB</div>`,'t');
// B
e=mk('B',D.B,D.C);const B=vid(e,'b',at(0,0,1080,1920));$(e,'inset:0;'+shade);
const b1=$(e,'top:150px;font-size:104px;color:#fff;text-shadow:0 6px 0 #000,0 0 40px rgba(0,0,0,.55)','AI चलाना<br>आता है?','t');
// C website + N1: one continuous page, presenter in a circle for C
e=mk('W',D.C,D.n1[1]);e.style.background='#07070c';const wb=$(e,at(0,0,1080,2803)+'transform-origin:0 0');const im=document.createElement('img');im.src='img/site.png';im.style.cssText='width:1080px;height:2803px';wb.appendChild(im);
// highlighter strokes behind the three real bullet lines (page coordinates, 1080 wide)
const hl=[[84,928,390],[84,998,690],[84,1068,430]].map(([x,y,w])=>$(wb,at(x,y,w,52)+`background:${YE};mix-blend-mode:difference;opacity:.0;transform-origin:0 50%`));
const hr=[[84,928,390],[84,998,690],[84,1068,430]].map(([x,y,w])=>$(wb,at(x-10,y+50,w+16,7)+`background:${YE};border-radius:4px;transform-origin:0 50%`));
const wsh=$(e,'inset:0;background:linear-gradient(transparent 58%,rgba(0,0,0,.85) 80%)');
const url=$(e,'top:96px;font-size:44px;color:#fff;font-weight:700',`<span style="background:#1c2230;border-radius:40px;padding:12px 34px">decodespark.in</span>`,'t');
const cr=$(e,at(250,900,580,580)+'border-radius:50%;overflow:hidden;border:12px solid #fff;box-shadow:0 24px 60px rgba(0,0,0,.6)'),G=vid(cr,'g',at(-12,-12,580,580));
const mk2=(n,a,b,c)=>{const e=mk(n,a,b),v=vid(e,c,at(0,0,1080,1920));$(e,'inset:0;'+shade);return v};
const FT=mk2('F1',D.n1[1],D.n1[2],'x5'),PJ=mk2('F2',D.n1[2],D.N2,'x6');
// N2 toolkit
e=mk('T',D.N2,D.D);const tv=vid(e,'x4',at(0,0,1080,1920)+'filter:brightness(.42)');
$(e,`top:250px;font-size:66px;color:#fff;font-weight:700`,'क्या सीखोगे?','t');
const tk=D.tx[1].map((w,i)=>$(e,`top:${400+i*196}px;font-size:${w.length>9?122:150}px;font-stretch:112%;color:#fff;text-shadow:0 6px 0 #000`,w,'t'));
// D duration: split
e=mk('D',D.D,D.N3);$(e,'inset:0;'+paper);const J=vid(e,'j',at(0,920,1080,1000));$(e,at(0,912,1080,12)+'background:#fff');$(e,at(0,920,1080,1000)+'background:linear-gradient(transparent 45%,rgba(0,0,0,.6) 80%)');
const d1=$(e,`top:140px;font-size:400px;color:${OR};line-height:.8;font-stretch:112%`,'6','t'),d2=$(e,'top:470px;font-size:130px;font-stretch:112%','MONTHS','t'),d3=$(e,`top:640px;font-size:112px;color:#0b6bff;font-stretch:112%`,'LIVE ONLINE','t');
// N3 places
e=mk('P',D.N3,D.N4);$(e,'inset:0;'+paper);const pin=(c)=>`<svg width=210 height=260 viewBox="0 0 84 104"><path d="M42 2a40 40 0 0 0-40 40c0 28 40 60 40 60s40-32 40-60A40 40 0 0 0 42 2z" fill="${c}"/><circle cx=42 cy=42 r=16 fill="#fff"/></svg>`;
$(e,`top:86px;font-size:92px;color:${OR};font-stretch:106%`,'CLASSROOM','t');const pn=[[OR,'MHOW',270],['#0b6bff','INDORE',800]].map(([c,w,y])=>{const g=$(e,`left:0;top:${y}px;width:1080px;height:560px`);const p=$(g,at(435,0,210,260),pin(c));const l=$(g,`top:275px;font-size:190px;font-stretch:115%;color:${NV}`,w,'t');return[p,l]});
// N4 support
e=mk('U',D.N4,D.N5);const U0=vid(e,'x7',at(0,0,1080,1920)),U=vid(e,'x2',at(0,0,1080,1920));$(e,'inset:0;background:linear-gradient(rgba(0,0,0,.1) 30%,rgba(0,0,0,.72) 70%)');
const uw=D.tx[3].slice(0,2).map((w,i)=>$(e,`top:${1080}px;font-size:128px;color:${YE};text-shadow:0 6px 0 #000,0 0 40px #000;font-stretch:104%`,w.replace(' ','<br>'),'t'));
const u3=$(e,`top:960px;font-size:300px;color:${YE};text-shadow:0 8px 0 #000;line-height:.9;font-stretch:112%`,'100%','t'),u4=$(e,'top:1240px;font-size:136px;color:#fff;text-shadow:0 6px 0 #000;font-stretch:104%','JOB SUPPORT','t'),u5=$(e,'top:1408px;font-size:42px;color:#fff;font-weight:600;text-shadow:0 2px 8px #000','Career support, not a job guarantee','t');
// certificate: slow camera push over the desk, light sweep on the gold
e=mk('K',D.N5,D.E);e.style.background='linear-gradient(#1c1310,#0c1a26 60%,#0a141d)';
const kc=$(e,at(-150,470,1450,810)+'overflow:hidden;-webkit-mask-image:linear-gradient(transparent,#000 14%,#000 86%,transparent)'),ki=document.createElement('img');ki.className='abs';ki.src='img/cert.png';ki.style.cssText=at(0,0,1450,810);kc.appendChild(ki);
const kl=$(kc,at(0,-100,260,1010)+'background:linear-gradient(90deg,transparent,rgba(255,240,190,.38),transparent);mix-blend-mode:screen'),k1=$(e,`top:190px;font-size:136px;color:${YE};text-shadow:0 6px 0 #000;font-stretch:106%`,'CERTIFICATE','t');
// E her closing line over the coder, then the card
e=mk('E',D.E,D.card);const E1=vid(e,'x1',at(0,0,1080,1920)),E2=vid(e,'x3',at(0,0,1080,1920));$(e,'inset:0;'+shade);
e=mk('Z',D.card,D.end+1);$(e,'inset:0;'+paper);const zl=Lg(e,170,210,.85),z1=$(e,`top:800px;font-size:112px;color:${NV}`,'आज ही Call करें','t'),z2=$(e,`top:950px;font-size:166px;color:${OR};font-stretch:106%`,'7415525567','t'),z3=$(e,`top:1180px;font-size:92px;color:#0b6bff`,'Comment “GENAI”','t'),z4=$(e,'top:1320px;font-size:58px;font-weight:700;line-height:1.35','decodespark.in<br>decodespark77@gmail.com','t');
// pill on every scene
const pl=$(root,'left:0;width:1080px;top:1640px;text-align:center',`<span style="display:inline-flex;align-items:center;gap:20px;background:#fff;border-radius:60px;padding:16px 40px;font-size:46px;font-weight:800;color:${NV};box-shadow:0 10px 36px rgba(0,0,0,.35)"><svg width=52 height=52 viewBox="0 0 52 52"><path d="M8 6h36a6 6 0 0 1 6 6v22a6 6 0 0 1-6 6H24L12 50V40H8a6 6 0 0 1-6-6V12a6 6 0 0 1 6-6z" fill="${OR}"/><path d="M14 18h24M14 28h16" stroke="#fff" stroke-width=5 stroke-linecap=round /></svg>Comment “GENAI”</span>`);
// spoken captions
const NC=[];const add=(n,ph,end,tx)=>ph.forEach((s,i)=>NC.push([s,ph[i+1]||end,tx[i]]));add(0,D.n1,D.N2,D.tx[0]);add(4,D.n5,D.E,D.tx[4]);
const y0=t=>t<D.C?1470:t<D.N1?1500:t<D.N2?1340:t<D.N3?1470:t<D.N4?1370:1400;
const caps=[...D.caps.map(([s,en,w])=>({s,en,w:w.map(([x,ts])=>[x,ts])})),...NC.map(([s,en,x])=>{const parts=x.split(/(\*[^*]+\*)/).filter(z=>z.trim());return{s,en,w:parts.map((z,i)=>[z.replace(/\*/g,'').trim(),s+i*.12,z[0]=='*'])}}),
 {s:D.n3[0],en:D.n3[1],w:[['और हाँ…',D.n3[0]]]},{s:D.n3[3],en:D.N4,w:[['Classroom Batch',D.n3[3],true],['भी',D.n3[3]+.3]]}].map(c=>{const m=c.s+.02,e=$(root,`top:${y0(m)}px`,c.w.map(w=>`<span>${w[0]}</span>`).join(''),'t cap');const ww=[...e.children].reduce((a,q)=>a+q.offsetWidth+22,0);e.style.fontSize=Math.min(100,92*960/ww)+'px';return{...c,e}});
window.renderAt=async t=>{pend=[];for(const k in S){const s=S[k],on=t>=s.a-1e-4&&t<s.b-1e-4;s.on=on;s.u=t-s.a;s.e.style.display=on?'':'none'}
const z=(i,u,o='50% 40%',a=1)=>{i.style.transformOrigin=o;i.style.transform=`scale(${a+.012*u+.05*(1-exp(u/.35))})`};
if(S.A.on){const cut=t>=60/24-1e-4;A.go(t);z(A,cut?t-2.5:t,'50% 40%',1);hk.style.transform=`scale(${1+.25*(1-exp(t/.3))})`;hk.style.opacity=cut?0:1}
if(S.B.on){const u=S.B.u,cut=t>=7.75;B.go(u);z(B,cut?t-7.75:u,'50% 45%',cut?1.14:1);b1.style.opacity=Q(t,7.75,7.82);b1.style.transform=`scale(${L(1.3,1,exp((t-7.75)/.3))})`;b1.style.color=t>9?YE:'#fff'}
if(S.W.on){const u=S.W.u,n=t>=D.N1-1e-4?1:0,y=L(L(60,-20,Q(u,0,4.5)),-960,n)+0,sc=L(1,1.18,n);wb.style.transform=`translate(${L(0,-20,n)}px,${y+L(130,0,n)-(n?14*(t-D.N1):0)}px) scale(${sc})`;G.go(u);cr.style.transform=`scale(${spring(u*1.4)*(1-n)})`;url.style.opacity=1-n;
 hr.forEach((h,i)=>h.style.transform=`scaleX(${exp((t-[D.n1[0]+.3,D.n1[1]+.1,D.n1[2]+.1][i])/.5)})`)}
if(S.F1.on){FT.go(S.F1.u);z(FT,S.F1.u)}if(S.F2.on){PJ.go(S.F2.u);z(PJ,S.F2.u)}
if(S.T.on){tv.go(S.T.u);tk.forEach((k,i)=>{const s=D.n2[i],v=spring(t-s+.03),now=t>=s&&(i==4||t<D.n2[i+1]);k.style.opacity=t>=s-.03?1:0;k.style.transform=`scale(${L(1.5,1,v)*(now?1.05:.94)})`;k.style.color=now?YE:'#fff'})}
if(S.D.on){const u=S.D.u;J.go(u);d1.style.transform=`scale(${L(.82,1,spring(u+.04))})`;d2.style.transform=`scale(${spring(u-.45)})`;d3.style.transform=`scale(${spring(u-1.95)})`}
if(S.P.on){S.P.e.style.transform=`scale(${1+.012*S.P.u})`;pn.forEach(([p,l],i)=>{const v=t-D.n3[i+1]+.04;p.style.opacity=l.style.opacity=v>0?1:0;p.style.transform=`translateY(${-260*Math.max(0,1-v/.22)**2-26*Math.abs(Math.sin(v*9))*Math.exp(-5*v)}px)`;l.style.transform=`scale(${L(1.12,1,spring(v))})`})}
if(S.U.on){const u=S.U.u;const u1=t-D.n4[1],s2=u1>=-1e-4;U0.style.display=s2?'none':'';U.style.display=s2?'':'none';if(s2){U.go(u1);z(U,t>=D.n4[2]?t-D.n4[2]:u1,'60% 25%',t>=D.n4[2]?1.14:1)}else{U0.go(u);z(U0,u,'50% 45%',1.12)}uw.forEach((w,i)=>{const on=t>=D.n4[i]&&t<D.n4[i+1];w.style.opacity=on?1:0;w.style.transform=`scale(${L(1.35,1,spring(t-D.n4[i]))})`});const v=t-D.n4[2];u3.style.opacity=v>0?1:0;u3.style.transform=`scale(${L(1.18,1,spring(v+.02))})`;u4.style.opacity=u5.style.opacity=t>D.n4[3]-.03?1:0;u4.style.transform=`scale(${L(1.3,1,spring(t-D.n4[3]+.03))})`}
if(S.K.on){const u=S.K.u,s=L(.98,1.1,Q(u,0,3.4));ki.style.transformOrigin='48% 55%';ki.style.transform=`scale(${s}) rotate(${L(-1.2,.6,Q(u,0,3.4))}deg)`;kl.style.transform=`translateX(${L(-300,1700,Q(u,.5,2.3))}px) rotate(18deg)`;k1.style.transform=`scale(${L(1.4,1,spring(t-D.n5[1]+.04))})`;k1.style.opacity=t>D.n5[1]-.04?1:0}
if(S.E.on){const u=S.E.u,c=u>1.85;E1.style.display=c?'none':'';E2.style.display=c?'':'none';(c?E2:E1).go(c?u-1.85:u);z(c?E2:E1,c?u-1.85:u)}
if(S.Z.on){const u=S.Z.u;S.Z.e.style.transform=`scale(${1+.006*u})`;zl.style.transform=`scale(${L(.85,1,spring(u+.04))})`;z1.style.transform=`scale(${spring(u-.28)})`;z2.style.transform=`scale(${spring(u-.6)*(1+.02*Math.max(0,Math.sin(u*6.5)))})`;z3.style.transform=`scale(${spring(u-1.3)})`;z4.style.transform=`scale(${spring(u-1.7)})`}
pl.style.display=t<D.card-1e-3?'':'none';pl.style.transform=`scale(${1+.03*Math.max(0,Math.sin(t*4))**6})`;
caps.forEach(c=>{const on=t>=c.s-.02&&t<c.en-.001&&t<D.card-1e-3&&!(c.s<D.N3-.01&&t>=D.N3-1e-3);c.e.style.display=on?'':'none';if(!on)return;const now=c.w.reduce((a,w,i)=>t>=w[1]-.03?i:a,0);[...c.e.children].forEach((q,i)=>{const w=c.w[i],v=exp((t-w[1]+.04)/.16);q.style.opacity=t>=w[1]-.04?1:0;q.style.transform=`scale(${L(.86,1,v)})`;const p=S.P.on;q.style.color=p?(w[2]?OR:NV):(w.length>2?w[2]:i==now)?YE:'#fff';q.style.textShadow=p?'none':''})});
await Promise.all(pend)};
await Promise.all([...document.images].filter(i=>i.src).map(i=>i.decode().catch(()=>{})));await renderAt(0);window.ready=1}
init().catch(e=>console.error(e.stack));
