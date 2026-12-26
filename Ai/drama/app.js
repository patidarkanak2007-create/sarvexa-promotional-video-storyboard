const $=s=>document.getElementById(s),C=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),P=(t,a,d)=>C((t-a)/d),L=(a,b,p)=>a+(b-a)*p,out=x=>1-(1-x)**4,io=x=>x<.5?4*x**3:1-(-2*x+2)**3/2,back=x=>x<=0?0:1+2.7*(x-1)**3+1.7*(x-1)**2,css=(e,o)=>Object.assign(e.style,o);
const rnd=s=>()=>(s=s*16807%2147483647)/2147483647,W=1080,H=1920,BL='46,107,255',CY='34,224,255';
for(const c of['c','p']){$(c).width=W*2;$(c).height=H*2}const g=$('c').getContext('2d'),p2=$('p').getContext('2d');g.scale(2,2);p2.scale(2,2);
const cache={},vq=[],load=u=>cache[u]||(vq.push(u),vq.length>5&&delete cache[vq.shift()],cache[u]=new Promise((r,j)=>{const i=new Image;i.onload=()=>i.decode().then(()=>r(i));i.onerror=()=>j(u);i.src=u}));
const fr=(n,i,m,e='jpg')=>load(`v/${n}/${String(C(Math.round(i)+1,1,m)).padStart(4,'0')}.${e}`);
function cover(i,z,fx,fy,f){g.save();g.filter=f||'none';const s=Math.max(W/i.width,H/i.height)*z,w=i.width*s,h=i.height*s,x=C(W/2-fx*w,W-w,0),y=C(H*.42-fy*h,H-h,0);g.drawImage(i,x,y,w,h);g.restore()}
const grad=(y0,y1,a,b)=>{const k=g.createLinearGradient(0,y0,0,y1);k.addColorStop(0,a);k.addColorStop(1,b);g.fillStyle=k;g.fillRect(0,Math.min(y0,y1),W,Math.abs(y1-y0))};
const glow=(q,x,y,r,c)=>{const k=q.createRadialGradient(x,y,0,x,y,r);k.addColorStop(0,c);k.addColorStop(1,'rgba(0,0,0,0)');q.fillStyle=k;q.fillRect(x-r,y-r,2*r,2*r)};
/* moving bot character, drawn in code */
function bot(q,x,y,s,t,o={}){const ev=o.evil||0,sw=Math.sin(t*3.2),bow=Math.max(0,Math.sin(t*2.1))*.16;q.save();q.translate(x,y+Math.sin(t*4)*8*s);q.scale(s,s);q.rotate(sw*.05);
 const R=(a,b,c,d,r)=>{q.beginPath();q.roundRect(a,b,c,d,r)},M=(a,b,y0,y1)=>{const k=q.createLinearGradient(0,y0,0,y1);k.addColorStop(0,a);k.addColorStop(1,b);return k};
 if(!o.head){ // arms, body
  q.lineCap='round';q.lineWidth=44;q.strokeStyle='#b9c9ee';q.beginPath();q.moveTo(-120,150);q.quadraticCurveTo(-215,190,-190,262);q.stroke();
  const w=-.7+Math.sin(t*9)*.35;q.save();q.translate(125,150);q.rotate(w);q.beginPath();q.moveTo(0,0);q.lineTo(135,-35);q.stroke();q.fillStyle='#eaf0ff';q.beginPath();q.arc(160,-42,36,0,7);q.fill();q.restore();
  q.fillStyle='#eaf0ff';q.beginPath();q.arc(-190,270,36,0,7);q.fill();
  q.fillStyle=M('#f4f7ff','#9db2e2',90,350);R(-140,95,280,260,90);q.fill();q.fillStyle='#0c1740';R(-72,165,144,92,26);q.fill();q.fillStyle=ev>.5?'#FF3B4E':'#4ef0b8';q.font='800 50px A';q.textAlign='center';q.fillText(ev>.5?'LIE':'100%',0,229);
 }
 q.translate(0,40);q.rotate(o.head?0:bow*sw);q.translate(0,-40);
 q.strokeStyle='#b9c9ee';q.lineWidth=14;q.beginPath();q.moveTo(0,-170);q.lineTo(0,-215);q.stroke();q.fillStyle=ev>.5?'#FF3B4E':`rgb(${CY})`;q.beginPath();q.arc(0,-228,22+3*Math.sin(t*12),0,7);q.fill();
 q.fillStyle='#8fa6dc';R(-212,-90,40,96,18);q.fill();R(172,-90,40,96,18);q.fill();q.fillStyle=M('#ffffff','#b4c5ee',-170,80);R(-185,-170,370,250,96);q.fill();q.fillStyle='#0a1130';R(-150,-134,300,178,68);q.fill();
 const c=ev>.5?'#FF5163':`rgb(${CY})`,bl=(t%2.3)<.12?.12:1;q.fillStyle=c;q.strokeStyle=c;q.lineWidth=15;q.lineCap='round';
 for(const k of[-1,1]){q.save();q.translate(k*68,-62);if(ev>.5){q.rotate(k*-.42);R(-34,-12,68,24*bl,11);q.fill()}else{q.scale(1,bl);q.beginPath();q.arc(0,10,27,Math.PI,0);q.stroke()}q.restore()}
 const mo=o.m||0;if(mo>.12){q.beginPath();q.ellipse(0,-8,46+10*mo,6+30*mo,0,0,7);q.fill();q.fillStyle='#0a1130';q.beginPath();q.ellipse(0,-10,34+8*mo,Math.max(0,20*mo),0,0,7);q.fill()}else{q.beginPath();q.arc(0,-32,50+ev*14,.35,Math.PI-.35);q.stroke()}q.restore()}
/* node field */
const r0=rnd(9),N3=[...Array(70)].map(()=>[(r0()-.5)*2.4,(r0()-.5)*3.2,(r0()-.5)*2.4,r0()]);
function nodes(t,push=0){grad(0,H,'#05070f','#081234');glow(g,540,700,900,`rgba(${BL},.30)`);const a=t*.16,q=N3.map(([x,y,z,k])=>{const X=x*Math.cos(a)-z*Math.sin(a),Z=x*Math.sin(a)+z*Math.cos(a)+2.5-push,s=1/Math.max(.35,Z);return[540+X*s*1000,860+y*s*1000,s,k]});
 q.forEach((u,i)=>{for(let j=i+1;j<q.length;j++){const v=q[j],A=N3[i],B=N3[j],d=Math.hypot(A[0]-B[0],A[1]-B[1],A[2]-B[2]);if(d<.72){const o=(1-d/.72)*C(u[2]*1.1)*.75;g.strokeStyle=`rgba(${i%2?CY:BL},${o})`;g.lineWidth=2.4*u[2]+1;g.beginPath();g.moveTo(u[0],u[1]);g.lineTo(v[0],v[1]);g.stroke();const f=(t*.7+u[3])%1;g.fillStyle=`rgba(200,250,255,${o})`;g.beginPath();g.arc(L(u[0],v[0],f),L(u[1],v[1],f),4,0,7);g.fill()}}});
 q.forEach((u,i)=>{const r=9*u[2]+3;glow(g,u[0],u[1],r*5,`rgba(${i%2?CY:BL},.5)`);g.fillStyle=i%2?'#aef5ff':'#7fa6ff';g.beginPath();g.arc(u[0],u[1],r,0,7);g.fill()})}
$('pn').innerHTML=['GROUNDING','EVALS','STATUS'].map((s,i)=>`<div class="rw x" id="r${i}"><span>${s}</span><span style="color:${i<2?'#FF5163':'#4ef0b8'}">${i<2?'NO':'LIVE'}</span></div>`).join('');

const PW={0:[3,6],2:[2,5],3:[3],5:[3,8],6:[3,5],7:[2],8:[1,4],9:[2],10:[2,5]},cr=rnd(77),CF=[...Array(110)].map(()=>[cr(),cr(),cr(),cr(),cr()]);
const wordT=(l,k)=>l.t+l.d*.94*l.txt.split(' ').slice(0,k).join(' ').length/l.txt.length;
function punch(t,n){const l=CFG.ln.find(x=>x.i==+n.slice(1));let z=n=='cp'?.06:0,on=0;if(l)for(const k of PW[l.i]||[]){const p=P(t,wordT(l,k)-.04,.12);if(p>0){z=L(on?.15:0,on?0:.15,out(p));on=!on}}return 1+z}
function confetti(q,t,t0,n=110){const u=t-t0;if(u<0||u>3)return;CF.slice(0,n).forEach(([a,b,c,d,e],i)=>{const s=i%2?1:-1,x=(s>0?-40:W+40)+s*(500+900*a)*(1-Math.exp(-u*1.7)),y=1150-(900+900*b)*(1-Math.exp(-u*2.2))+620*u*u*(.5+.5*c);q.save();q.translate(x,y);q.rotate(u*8*(d-.5)+d*6);q.scale(1,Math.cos(u*9+e*6));q.globalAlpha=C((3-u)*2);q.fillStyle=['#22E0FF','#ffd23f','#ff4f8b','#2E6BFF','#ffffff'][i%5];q.fillRect(-13,-20,26,40);q.restore()})}
function speed(q,t){const R=rnd(1+Math.floor(t*15)*97);q.save();q.translate(540,800);q.fillStyle='rgba(255,255,255,.5)';for(let i=0;i<46;i++){const a=R()*6.283,w=.006+R()*.016,r=560+R()*260;q.beginPath();q.moveTo(Math.cos(a)*r,Math.sin(a)*r);q.lineTo(Math.cos(a-w)*1500,Math.sin(a-w)*1500);q.lineTo(Math.cos(a+w)*1500,Math.sin(a+w)*1500);q.fill()}q.restore()}
const G={c0:['bc',1700,0],e2:['be',1500,0],c3:['bc',1830,0],cp:['bc',1980,0],e5:['be',1420,0],t6:['bt',1420,0],e7:['be',1640,0],t8:['bt',1270,0],e9:['be',1450,0],t10:['bt',1270,0]};
const WHO={c:['CLIENT','#7a2946'],b:['AI BOT','#1c4fd8'],e:['ENGINEER','#1f3a7a'],t:['TRAINER','#0b6fb8']},vis=(i,o)=>css($(i),{display:o?'block':'none'});
async function seek(t){const f=Math.round(t*30),s=CFG.sh.find(s=>f>=s.a&&f<s.b)||CFG.sh.at(-1),n=s.n,k=f-s.a,l=k/30,D=(s.b-s.a)/30,w=n=='br'?'x':n[0];g.setTransform(2,0,0,2,0,0);p2.clearRect(0,0,W,H);p2.globalAlpha=1;let cy=1420,cc='#ffd23f',fl=0;
 const bad=n=='c3'||n=='cp'||n=='e5',J=(a,d)=>l<d?Math.sin(t*78)*a*(1-l/d):0;
 if(n=='br'){cover(await fr('clap',50+k*.8,170),1.12+.05*l,.42,.42,'saturate(1.12) contrast(1.04)')}
 else{if(n=="t6")cy=1340;const o=w=='b'?['bc']:G[n],bf=await fr(o[0],(f*.8)%140,144);cover(bf,1.14+.05*l/D+.035*Math.exp(-(((t-CFG.beat)%.5+.5)%.5)*9),.5,.5,w=='t'?'brightness(.42) saturate(.7)':bad?'brightness(.6) saturate(.6)':'brightness(.84)');
  if(w=='t'){g.fillStyle='rgba(10,30,110,.5)';g.fillRect(0,0,W,H);glow(g,540,760,900,'rgba(46,107,255,.5)')}if(bad){g.fillStyle='rgba(120,0,24,.32)';g.fillRect(0,0,W,H)}
  if(w!='b'){const im=await load(`v/${n}/${String(s.p[Math.min(k,s.p.length-1)]).padStart(4,'0')}.webp`),pu=n=='c3'?1+.10*io(C(l/D)):1+.045*l/D,z=o[1]*pu*punch(t,n),sx=J(n=='c3'||n=='cp'?16:n=='e2'?8:0,.35);
   p2.save();p2.filter=(w=='t'?'drop-shadow(0 0 30px rgba(60,170,255,.45)) contrast(1.05) saturate(1.08)':bad?'drop-shadow(0 10px 40px rgba(20,0,8,.5)) contrast(1.1) saturate(.95) brightness(.94)':'drop-shadow(0 10px 40px rgba(20,24,40,.35)) contrast(1.04) saturate(1.05)');p2.drawImage(im,540-z/2+o[2]+sx+Math.sin(t*1.3)*5,H-o[1]-(z-o[1])*.3+Math.cos(t*1.1)*4+6,z,z);p2.restore()}if(n=='c3'||n=='cp')speed(n=='cp'?p2:g,t)}
 {const q=w=='b'||n=='br'?g:p2,m=q.createLinearGradient(0,1150,0,H);m.addColorStop(0,'rgba(4,7,24,0)');m.addColorStop(1,'rgba(4,7,24,.86)');q.fillStyle=m;q.fillRect(0,1150,W,770)}
 const li=CFG.ln.find(x=>t>=x.t-.05&&t<x.t+x.d+.12);
 vis('tv',w=='b');if(w=='b'){const L=CFG.ln.find(x=>x.i==+n[1]),m=L.m[Math.round((t-L.t)*30)]||0,e=n=='b4';cy=1330;const q=out(C(l/.25));css($('tv'),{transform:`scale(${.94+.06*q+.03*l/D})`});css($('ci'),{transform:`scale(${e?0:back(P(t,L.t+L.d*.55,.3))})`});bot(p2,540,655,1.12*(1+.03*m),t,{evil:e&&t>L.t+.75?1:0,m});if(e&&t>L.t+.75)cc='#FF5163'}
 const nq=back(P(t,CFG.nf,.25));vis('nf',n=='e2'&&nq>0);css($('nf'),{transform:`rotate(-3deg) scale(${L(1.8,1,C(nq))})`,opacity:C(nq*2)});
 vis('pn',n=='e5');if(n=='e5')CFG.r.forEach((a,i)=>{const q=back(P(t,a,.28));css($('r'+i),{opacity:C(q*2),transform:`translateX(${(1-q)*(i%2?400:-400)}px)`})});
 vis('tr',n=='t6');if(n=='t6'){css($('tr'),{opacity:C(l/.2),transform:`translateY(${-60*(1-out(C(l/.4)))}px)`});CFG.m.forEach((a,i)=>{const q=back(P(t,a,.3));css($('m'+i),{opacity:C(q*2),transform:`scale(${.4+.6*q})`})})}
 const pc=n=='t8'||n=='t10';vis('pc',pc);if(pc){const q=n=='t8'?out(C(l/.35)):1;css($('pc'),{opacity:q,transform:`perspective(1800px) rotateX(${(1-q)*40}deg) rotateY(${Math.sin(t*1.1)*3}deg)`});css($('st'),{width:`${$('op').firstChild.offsetWidth+28}px`,transform:`rotate(-5deg) scaleX(${out(P(t,CFG.strike,.3))})`});const z=P(t,CFG.stamp,.2);css($('of'),{opacity:C(z*3),transform:`rotate(9deg) scale(${L(2.6,1,z*z)})`});css($('bx'),{opacity:n=='t10'?1:0});css($('lk'),{transform:`rotate(${Math.sin(t*26)*9*Math.max(0,Math.sin(t*3))}deg)`})}
 [...document.querySelectorAll('.u')].forEach((e,i)=>css(e,{opacity:.45+.55*Math.max(0,Math.sin(t*7-i*.9))}));
 const q9=back(P(t,CFG.box,.3));css($('q9'),{display:n=='e9'&&q9>0?'flex':'none',opacity:C(q9*2),transform:`scale(${.6+.4*q9})`});
 const co=n=='t10'?out(P(t,CFG.cta+.0,.4)):0;css($('ct'),{display:co?'block':'none',opacity:co,transform:`translateY(${(1-co)*260}px)`});css($('cm'),{transform:`scale(${1+.045*Math.abs(Math.sin((t-CFG.cta)*5))})`});if(n=='t10')cy=-900;
 const wh=WHO[w];vis('nm',wh&&n!='br'&&n!='t10'&&n!='cp');if(wh)css($('nm'),{left:'60px',top:(cy-86)+'px',background:wh[1]}),$('nm').textContent=wh[0];
 $('cap').innerHTML='';if(li&&n!='br'){const x=li.txt.split(' ');let a=0;$('cap').innerHTML=x.map(y=>{const s=li.t+li.d*.94*a/li.txt.length;a+=y.length+1;const e=li.t+li.d*.94*a/li.txt.length,q=back(P(t,s-.06,.16)),on=t>=s-.03&&t<e;return`<span style="opacity:${C(q*2)};transform:translateY(${(1-q)*30}px) scale(${on?1.07:1});color:${on||/^(POLITE|LIAR|LIVE|90%|OFF)/.test(y)&&t>=s?cc:'#fff'}">${y}</span>`}).join(' ')}
 css($('cap'),{top:cy+'px'});css($('tag'),{opacity:t<CFG.sh[8].a/30&&n!='e5'?.9:0});css($('fl'),{opacity:(n=='c3'||n=='t6')&&l<.1?.5:0});
 if(n=='t8'||n=='e9')confetti(p2,t,CFG.stamp+.15);if(n=='t10')confetti(p2,t,CFG.cta+.1,70);
 const wi=k<4&&f>3?(1-k/4)**2:0,wo=s.b-f<=3&&s.b<CFG.sh.at(-1).b?((4-(s.b-f))/4)**2:0,wq=Math.max(wi,wo),dr=CFG.sh.indexOf(s)%2?1:-1;
 $('wb').setAttribute('stdDeviation',`${(wq*70).toFixed(1)} 0`);css(document.body,{transform:wq?`translateX(${(wi?wi:-wo)*150*dr*(wi?1:1)}px) scale(${1+.3*wq})`:'none',filter:wq>.02?'url(#wf)':'none'})}
document.fonts.load('800 50px A').then(()=>Promise.all([...document.images].map(i=>i.decode())));window.seek=seek;
