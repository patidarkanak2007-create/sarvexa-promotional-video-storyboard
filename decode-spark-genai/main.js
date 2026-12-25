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
D=await (await fetch('data.json')).json();T=D.T;const LG=await (await fetch('logo.json')).json();
/* ---------- S1 workspace ---------- */
const s1=$(root,'div','sc'),keys=Seq(s1,'keys',109,'width:1080px;height:1920px');
$(s1,'div','fx','background:linear-gradient(180deg,rgba(6,8,42,.88) 0,rgba(8,9,48,.6) 34%,rgba(10,8,50,.05) 48%,rgba(5,6,30,.2) 70%,rgba(5,6,30,.75))');
const hook=$(s1,'div','abs h','left:80px;top:250px;width:940px;font-size:112px;font-stretch:104%');
const HT=['What if your','imagination','could become','reality?'];const hs=[];HT.forEach((l,i)=>{const r=$(hook,'div','','height:118px;white-space:nowrap');[...l].forEach(c=>hs.push($(r,'span','',i==1||i==3?'color:#ffb27a':'',c==' '?'&nbsp;':c)))});
const cur=$(s1,'div','st','left:0;top:0',star(74));
const s1b=$(root,'div','sc'),desk=Seq(s1b,'desk',150,'width:1080px;height:1920px');
$(s1b,'div','fx','background:linear-gradient(180deg,rgba(6,8,40,.7),rgba(6,8,40,0) 30%,rgba(6,8,40,0) 66%,rgba(6,8,40,.72))').id='dsh';
const pb=$(s1b,'div','glass','left:70px;top:250px;width:940px;height:262px;padding:34px 40px'),pbl=$(pb,'div','','font-weight:600;font-size:34px;color:#cfc6ff','Your idea'),pbt=$(pb,'div','','font-weight:600;font-size:54px;line-height:1.14;margin-top:10px;width:850px'),PT='A dreamer made of storm clouds and firelight';
const cur2=$(s1b,'div','st','left:0;top:0',star(58));
/* ---------- S2 orbit + image generation ---------- */
const s2=$(root,'div','sc','background:radial-gradient(900px 900px at 50% 42%,#3a1f9a 0,#1a1260 38%,#080b30 72%,#05071d)');
const orb=$(s2,'div','abs','left:540px;top:775px;width:0;height:0;perspective:1700px;'),ring=$(orb,'div','abs','transform-style:preserve-3d');
const ON=['por','mount','hero','canyon','flower','por2','neb','flame','f5','shades'],oc=ON.map((n,i)=>{const c=$(ring,'div','card','width:270px;height:340px;left:-135px;top:-170px;backface-visibility:visible');im(c,n+'.jpg');c.sh=$(c,'div','fx','background:#090a35');return c});
const gt=$(ring,'div','abs h','left:-540px;top:-150px;width:1080px;text-align:center;font-size:178px;font-stretch:100%;text-shadow:0 10px 60px rgba(20,8,90,.8)','<div>Generative</div><div style="font-size:250px;line-height:.86;color:#ffb27a">AI</div>');gt.innerHTML=gt.innerHTML.replace('Generative','GENERATIVE');
const artc=$(s2,'div','card','left:0;top:0;width:1080px;height:1920px;transform-origin:50% 50%');const arti=im(artc,'desk_end.jpg');
const s2b=$(root,'div','sc','background:radial-gradient(1000px 1000px at 60% 45%,#41249f 0,#1b1364 40%,#080b30 78%,#05071d)');
const t2=Title(s2b,['AI image','generation'],'left:80px;top:215px;width:960px',134);t2.ls.forEach(l=>l.style.textTransform='uppercase');
const gen=$(s2b,'div','card','left:165px;top:520px;width:750px;height:850px;border-radius:44px'),g0=im(gen,'src.jpg','','abs fill'),gs=['por','por2','por3'].map(n=>Seq(gen,'g_'+n,100,'width:750px;height:850px;left:0;top:0'));
const beam=$(gen,'div','abs','left:-200px;top:-100px;width:120px;height:1100px;background:linear-gradient(90deg,transparent,#ffb27a 45%,#fff 50%,#b79bff 55%,transparent);filter:blur(5px);mix-blend-mode:screen');
const chip=$(s2b,'div','glass','left:70px;top:1262px;width:940px;height:150px;border-radius:75px;padding:0 40px;display:flex;align-items:center;gap:26px'),chs=$(chip,'div','','flex:none',star(54)),cht=$(chip,'div','','font-weight:600;font-size:46px;white-space:nowrap;padding-top:8px');
const CP=['Violet paint splash portrait','Same face, pink petals','Now in soft blue bokeh'];
/* ---------- S3 video ---------- */
const s3=$(root,'div','sc','background:#060822');const amb=['hero','f5v','flamev'].map(n=>{const e=$(s3,'img','abs','left:-140px;top:-160px;width:1360px;height:2240px;object-fit:cover;filter:blur(70px) saturate(1.25) brightness(.62)');e.src=`img/${{hero:'hero',f5v:'f5',flamev:'flame'}[n]}.jpg`;return e});
$(s3,'div','fx','background:linear-gradient(180deg,rgba(8,8,50,.62),rgba(20,12,80,.25) 45%,rgba(5,6,34,.8))');
const t3=Title(s3,['AI VIDEO','CREATION'],'left:80px;top:215px;width:960px',150);
const vw=$(s3,'div','abs','left:40px;top:540px;width:1000px;height:586px;perspective:1800px'),vf=$(vw,'div','card','inset:0;border-radius:30px;background:#0b0d2c');
const sk=im(vf,'sketch.jpg','position:absolute;inset:0');const vs=[['v_hero',100],['v_f5',100],['v_flame',100]].map(([n,k])=>Seq(vf,n,k,'left:0;top:0;width:1000px;height:586px'));
const scan=$(vf,'div','abs','top:0;width:8px;height:100%;background:#fff;box-shadow:0 0 40px 14px rgba(255,150,60,.85),0 0 120px 50px rgba(139,108,255,.6)');
const tl=$(s3,'div','glass','left:40px;top:1165px;width:1000px;height:270px;padding:28px');
const trk=[[0,0,300,'sketch'],[0,308,330,'hero'],[0,646,298,'f5'],[1,0,400,'#8b6cff'],[1,408,536,'#5a7bff'],[2,120,560,'#ff8a3c']].map(([r,x,w,n])=>{const e=$(tl,'div','abs',`left:${28+x}px;top:${[30,150,204][r]}px;width:${w}px;height:${[106,42,42][r]}px;border-radius:14px;overflow:hidden;${n[0]=='#'?`background:${n}cc`:''}`);if(n[0]!='#')for(let i=0;i<3;i++){const k=im(e,n+'.jpg',`position:absolute;left:${i*112}px;width:112px;height:106px`)}else e.innerHTML=`<svg width=${w} height=42 style="opacity:.75">${[...Array(Math.floor(w/9))].map((_,i)=>{const h=6+26*Math.abs(Math.sin(i*1.7+x)*Math.sin(i*.31+r));return`<rect x=${i*9+4} y=${21-h/2} width=4 height=${h} rx=2 fill="#fff"/>`}).join('')}</svg>`;return e});
const ph=$(tl,'div','abs','top:10px;width:5px;height:250px;background:#ff6f0a;border-radius:3px'),phs=$(ph,'div','abs','left:-24px;top:-34px',star(54));
/* ---------- S4 white collage ---------- */
const s4=$(root,'div','sc','background:#eeedf6'),wall=$(s4,'div','abs','inset:0;transform-origin:50% 50%');
const pap=$(wall,'canvas','abs','left:-200px;top:-200px;width:1480px;height:2320px');pap.width=740;pap.height=1160;{const g=pap.getContext('2d'),d=g.createImageData(740,1160);let s=7;const r=()=>(s=(s*16807)%2147483647)/2147483647;for(let i=0;i<d.data.length;i+=4){const v=238+r()*11+4*Math.sin(i*.00031);d.data[i]=v;d.data[i+1]=v-1;d.data[i+2]=v+6;d.data[i+3]=255}g.putImageData(d,0,0)}
const B=[0,1,2].map(()=>$(wall,'div','abs','inset:0'));
const nv='color:#05184c;';
const mk=(p,css,html,o)=>{const e=$(p,'div','abs',css,html);e.o=o;return e},pcs=[];
const pc=(b,x,y,w,h,r,d,from,html,cls='paper',css='')=>{const e=$(B[b],'div',cls,`left:${x}px;top:${y}px;width:${w}px;height:${h}px;${css}`,html);if(cls!='paper')e.style.position='absolute';pcs.push({e,b,r,d,from});return e};
// beat 1: prompt engineering
pc(0,60,230,960,330,-1.2,0,[0,-500],`<div class=h style="${nv}font-size:150px;padding:36px 44px">PROMPT<br><span style="font-size:113px;color:#ff6f0a">ENGINEERING</span></div>`);
pc(0,-40,560,860,1010,-2,.1,[-900,100],`<img src=img/man_cut.png style="width:100%;height:100%;object-fit:contain;object-position:left bottom">`,'cut');
[['Subject','portrait of a dancer','#8b6cff'],['Style','fashion editorial','#ff6f0a'],['Light','warm orange backlight','#3f63ff'],['Camera','85mm, low angle','#05184c']].forEach(([a,b,c],i)=>pc(0,560-(i%2)*36,650+i*172,480,146,[2,-1.5,1.4,-2][i],.32+i*.16,[700,0],`<div style="padding:20px 28px;${nv}"><div style="font-weight:800;font-size:34px;color:${c}">${a}</div><div style="font-weight:600;font-size:43px;line-height:1.1;white-space:nowrap">${b}</div></div>`));
// beat 2: graphic design
pc(1,60,215,900,300,1,0,[0,-500],`<div class=h style="${nv}font-size:138px;padding:34px 40px;white-space:nowrap">AI GRAPHIC<br><span style="color:#ff6f0a">DESIGN</span></div>`.replace('138px','126px'));
const po=pc(1,150,560,720,900,-2.2,.08,[0,1500],`<div class=abs style="inset:26px;background:linear-gradient(160deg,#ff8a3c,#ff5a1f 45%,#5b2bd0);overflow:hidden"><div class="abs h" style="left:26px;top:26px;font-size:236px;line-height:.8;font-stretch:88%;color:#fff">BLOOM</div><img class="abs pg" src=img/gown_cut.png style="left:-20px;bottom:-10px;height:700px"><div class="abs" style="right:34px;bottom:40px;text-align:right;font-weight:700;font-size:40px;line-height:1.05">Summer<br>collection</div></div>`);
$(po,'div','tape','left:260px;top:-22px;width:200px;transform:rotate(-2deg)');
['#ff6f0a','#5b2bd0','#05184c','#ffd9bd'].forEach((c,i)=>pc(1,850,620+i*150,170,130,[4,-3,2,-4][i],.4+i*.08,[500,0],`<div class=abs style="inset:12px 12px 12px;background:${c}"></div>`));
// beat 3: creative content workflow
pc(2,60,215,900,310,-1,0,[0,-500],`<div class=h style="${nv}font-size:140px;padding:34px 40px">CREATIVE<br><span style="color:#ff6f0a">CONTENT</span></div>`);
pc(2,60,570,560,390,-3,.1,[-800,0],`<div class=abs style="inset:18px;background:#0b1450;color:#fff"><div class=h style="font-size:62px;padding:34px 34px 0;line-height:1">Brand story<br>in 3 slides</div><div class=abs style="left:34px;bottom:34px;display:flex;gap:16px;align-items:flex-end">${[70,120,96,170].map((h,i)=>`<div style="width:54px;height:${h*.7}px;background:${i==3?'#ff6f0a':'#8b6cff'}"></div>`).join('')}</div><img class=abs src=img/neb.jpg style="right:0;bottom:0;width:230px;height:200px;object-fit:cover"></div>`);
pc(2,610,640,400,520,3.5,.22,[800,0],`<img src=img/flower.jpg style="position:absolute;left:18px;top:18px;width:364px;height:400px;object-fit:cover"><div class=abs style="left:24px;bottom:18px;font-weight:700;font-size:42px;${nv}">Social post</div>`);
pc(2,90,1000,470,470,2,.34,[-800,200],`<img src=img/shades.jpg style="position:absolute;left:18px;top:18px;width:434px;height:350px;object-fit:cover;object-position:50% 40%"><div class=abs style="left:24px;bottom:18px;font-weight:700;font-size:42px;${nv}">Campaign visual</div>`);
pc(2,570,1190,450,280,-2.5,.46,[800,200],`<img src=img/canyon.jpg style="position:absolute;left:18px;top:18px;width:414px;height:174px;object-fit:cover"><div class=abs style="left:24px;bottom:12px;font-weight:700;font-size:42px;${nv}">Video thumbnail</div>`);
const s4s=$(s4,'div','st','left:0;top:0',star(120,'#ff6f0a',0));
/* ---------- S5 creator ---------- */
const s5=$(root,'div','sc'),phn=Seq(s5,'phones',90,'width:1080px;height:1920px;filter:brightness(1.32) contrast(1.05)'),edt=Seq(s5,'edit2',110,'width:1080px;height:1920px');
$(s5,'div','fx','background:linear-gradient(180deg,rgba(7,8,45,.74),rgba(8,8,50,.05) 36%,rgba(8,8,40,.05) 60%,rgba(5,6,30,.85))');
const t5=Title(s5,['PRACTICAL','PROJECTS'],'left:80px;top:215px;width:960px',148),t5b=Title(s5,['GOOD COURSE','PACKAGE'],'left:80px;top:215px;width:960px',132);
const cb1=$(s5,'div','glass','left:60px;top:1010px;width:800px;height:170px;padding:26px 32px;border-radius:40px 40px 40px 12px',`<div style="display:flex;gap:26px;align-items:center"><div style="width:104px;height:104px;border-radius:52px;background:#8b6cff;flex:none;display:grid;place-items:center;font-weight:800;font-size:52px;padding-top:8px">R</div><div style="font-weight:700;font-size:52px;line-height:1.1;padding-top:8px">ये सब कहाँ सीखें?</div></div>`);
const cb2=$(s5,'div','glass','left:250px;top:1210px;width:770px;height:170px;padding:26px 32px;border-radius:40px 40px 12px 40px;background:linear-gradient(135deg,rgba(255,130,40,.95),rgba(255,95,0,.86))',`<div style="display:flex;gap:24px;align-items:center"><div style="width:104px;height:104px;border-radius:52px;background:#fff;flex:none;display:grid;place-items:center">${star(74,'#ff6f0a',0)}</div><div style="font-weight:800;font-size:56px;padding-top:8px">Decode Spark पर!</div></div>`);
/* ---------- S6 logo ---------- */
const s6=$(root,'div','sc','background:radial-gradient(1100px 900px at 50% 33%,#fff 0,#fff 42%,#e9e4ff 78%,#cfc6f7)');
const lw=$(s6,'div','abs','left:105px;top:215px;width:870px;height:600px;transform-origin:50% 50%'),lp={};for(const n in LG){const[x,y,w,h]=LG[n];const e=$(lw,'img','abs',`left:${x}px;top:${y}px;width:${w}px;height:${h}px`);e.src=`img/logo_${n}.png`;lp[n]=e}
const fl=$(s6,'div','abs','left:0;top:900px;width:1080px;height:1020px;background:linear-gradient(180deg,#0a1a5e,#160f58 45%,#070b30);border-radius:70px 70px 0 0;box-shadow:0 -20px 90px rgba(60,40,170,.4)');
$(fl,'div','fx','border-radius:70px 70px 0 0;background:radial-gradient(700px 420px at 50% 0,rgba(139,108,255,.55),transparent)');
const f1=$(fl,'div','abs h','left:0;width:1080px;top:86px;text-align:center;font-size:118px;line-height:.95','GENERATIVE AI<br>COURSE'),f2=$(fl,'div','abs','left:0;width:1080px;top:350px;text-align:center;font-weight:700;font-size:60px;color:#d9d2ff;display:flex;justify-content:center;gap:26px'),f2w=['IMAGINE.','CREATE.','INNOVATE.'].map(w=>$(f2,'span','','',w));
const btn=$(fl,'div','abs','left:110px;top:474px;width:860px;height:250px;border-radius:60px;background:#ff6f0a;box-shadow:0 24px 70px rgba(255,111,10,.45);text-align:center;overflow:hidden',`<div style="font-weight:700;font-size:48px;padding-top:30px">CONTACT NOW</div><div class=h style="font-size:134px;font-stretch:100%;letter-spacing:.005em;line-height:1.02">7771867777</div>`),shn=$(btn,'div','abs','top:-60px;width:120px;height:400px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.55),transparent)');
const l6=$(s6,'div','st','left:0;top:0',star(186));
/* ---------- overlays ---------- */
const flash=$(root,'div','fx','background:radial-gradient(circle at 50% 45%,#fff,#ffd6b0 30%,#8b6cff);z-index:30');
const streak=$(root,'div','fx','z-index:31;background:linear-gradient(105deg,transparent 30%,rgba(255,150,60,.0) 34%,rgba(255,170,90,.75) 48%,#fff 50%,rgba(160,130,255,.75) 52%,transparent 68%);mix-blend-mode:screen');
const cap=$(root,'div');cap.id='cap';
const grain=$(root,'canvas','fx','z-index:60;width:1080px;height:1920px;opacity:.055;mix-blend-mode:overlay');grain.width=540;grain.height=960;const gx=grain.getContext('2d'),gd=[0,1,2,3].map(k=>{const d=gx.createImageData(540,960);let s=11+k*97;for(let i=0;i<d.data.length;i+=4){s=(s*16807)%2147483647;const v=s&255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}return d});
await document.fonts.load('800 50px A','Aआ');await document.fonts.ready;await Promise.all([...document.images].filter(i=>i.src).map(i=>i.decode().catch(()=>console.error('img',i.src))));
const hpos=hs.map(h=>{const r=h.getBoundingClientRect();return[r.right,r.top]});

window.renderAt=async t=>{pend=[];const{a,b,c,d,e,f,g,h}=T; // a:desk b:orbit c:imagegen d:video e:collage f:creator g:logo h:end
// S1
if(vis(s1,t<a+.02)){keys.at(t+.6);keys.style.transform=`scale(${1.02+.05*t/a})`;const n=Math.floor(C(.3+t/1.55*.7)*hs.length);hs.forEach((x,i)=>x.style.opacity=i<n?1:0);const p=n?hpos[n-1]:[80,hpos[0][1]];tf(cur,p[0]+10,p[1]+14,1+.12*Math.sin(t*9),0)}
if(vis(s1b,t>=a&&t<b)){const u=t-a;desk.at(u);const pi=back(P(u,.1,.7)),po=P(u,2.55,2.95)**2;pb.style.opacity=C(P(u,.1,.35)-po);tf(pb,0,(1-pi)*-90-po*60,L(.94,1,pi));const n=Math.floor(P(u,.55,2.2)*PT.length);const k=n;if(pbt.k!==k){pbt.k=k;pbt.innerHTML=PT.slice(0,n)+'<i id=ce></i>'}
 const r=document.getElementById('ce').getBoundingClientRect(),z=io(P(u,2.25,2.62));tf(cur2,L(r.left+8,426,z),L(r.top+2,922,z)-Math.sin(z*Math.PI)*0,L(1,1.9,z)*(1-P(u,2.6,2.85)),z*180,P(u,.3,.5));}
// S2
if(vis(s2,t>=b&&t<c)){const u=t-b,q=io(P(u,0,.75));ring.style.transform=`translateZ(-320px) rotateX(${L(-2,-5,sm(P(u,0,c-b)))}deg)`;const N=oc.length,sp=u*34+70*(1-exp(P(u,0,1.6)));
 oc.forEach((x,i)=>{const th=(i/N*360+sp)*Math.PI/180,R=L(1500,680,exp(P(u,.1,1.3))),X=Math.sin(th)*R,Z=Math.cos(th)*R,Y=Math.sin(th*2+u)*24;x.style.transform=`translate3d(${X}px,${Y+(i%2?400:-410)}px,${Z}px) rotateY(${Math.sin(th)*32}deg)`;x.sh.style.opacity=C(.5-Z/R*.55,0,.8)});
 const g1=exp(P(u,.25,1.1));gt.style.transform=`translateZ(60px) scale(${L(1.35,1,g1)})`;gt.style.opacity=P(u,.25,.6);
 artc.style.transform=`translate(0,${L(0,-160,q)}px) scale(${L(1,.12,q)})`;artc.style.borderRadius=L(0,240,q)+'px';artc.style.opacity=1-P(u,.5,.78)}
if(vis(s2b,t>=c&&t<d)){const u=t-c,dur=d-c;t2.at(t,c+.05,d+1);const ci=exp(P(u,0,.8));gen.style.transform=`translateY(${(1-ci)*500}px) scale(${1+.03*u/dur})`;
 const st=[.55,dur*.5,dur*.75],w=[.75,.5,.5];gs.forEach((s,i)=>{const p=io(P(u,st[i],st[i]+w[i])),x=p*150-20;s.at(u-st[i]+.4*i);s.style.clipPath=`polygon(0 0,${x+14}% 0,${x-14}% 100%,0 100%)`;vis(s,p>0)});
 let B0=0;st.forEach((s,i)=>{const p=io(P(u,s,s+w[i]));if(p>0&&p<1){B0=1;tf(beam,200+(p*1.5-.2)*750-60,0,1,18.5)}});beam.style.opacity=B0;
 const j=u<st[1]-.15?0:u<st[2]-.15?1:2,t0=[.1,st[1]-.15,st[2]-.15][j];cht.textContent=CP[j].slice(0,Math.ceil(P(u,t0,t0+[.5,.3,.3][j])*CP[j].length));const pi=back(P(u,.05,.6));tf(chip,0,(1-pi)*160,1,0,P(u,.05,.3));chs.style.transform=`rotate(${u*90}deg) scale(${1+.25*B0})`}
// S3
if(vis(s3,t>=d&&t<e)){const u=t-d,W=e-d,x1=1.0,x2=W*.47,x3=W*.75;t3.at(t,d+.05,e+1);const vi=exp(P(u,0,.9));vf.style.transform=`translateY(${(1-vi)*240}px) rotateX(${(1-vi)*28+2*Math.sin(u*.8)}deg) rotateY(${L(-9,7,sm(u/W))}deg) scale(${L(.9,1,vi)})`;
 const sp=io(P(u,x1-.35,x1+.55));sk.style.transform=`scale(${1.06+.05*u})`;const m=[1,u>=x2,u>=x3];vs[0].at(u-x1+.35);vs[0].style.clipPath=`inset(0 ${100-sp*100}% 0 0)`;scan.style.left=sp*1000-4+'px';scan.style.opacity=sp>0&&sp<1?1:0;
 vis(vs[1],m[1])&&vs[1].at(u-x2);vis(vs[2],m[2])&&vs[2].at(u-x3);[x2,x3].forEach((x,i)=>{const p=P(u,x,x+.3);if(p>0&&p<1){vs[i+1].style.transform=`scale(${1+.18*(1-out(p))})`;vs[i+1].style.filter=`brightness(${1+1.1*(1-p)**2})`}else{vs[i+1].style.filter='';vs[i+1].style.transform=''}});
 amb.forEach((e,i)=>e.style.opacity=[1,P(u,x2,x2+.3),P(u,x3,x3+.3)][i]);
 const ti=back(P(u,.25,.95));tf(tl,0,(1-ti)*260,1,0,P(u,.25,.5));trk.forEach((k,i)=>{const p=exp(P(u,.45+i*.07,1.1+i*.07));k.style.clipPath=`inset(0 ${100-p*100}% 0 0 round 14px)`});ph.style.left=28+(u<x1?308*P(u,.4,x1):u<x2?308+338*(u-x1)/(x2-x1):646+298*(u-x2)/(W-x2))+'px'}
// S4
if(vis(s4,t>=e&&t<f)){const u=t-e,W=f-e,bt=[0,D.b2,D.b3,W+9];pcs.forEach(({e:x,b,r,d:dl,from})=>{const p=back(P(u,bt[b]+dl,bt[b]+dl+.6)),o=io(P(u,bt[b+1]-.02-(dl%.3)*.2,bt[b+1]+.42));if(vis(x,u>=bt[b]+dl&&o<1))x.style.transform=`translate(${from[0]*(1-p)-from[0]*0+(-1300)*o}px,${from[1]*(1-p)}px) rotate(${r+(1-p)*9-o*8+.5*Math.sin(u*1.3+dl*9)}deg)`});
 wall.style.transform=`scale(${1+.02*u/W}) rotate(${-.4+.8*u/W}deg)`;
 const S=[[930,520],[860,480],[960,470]],j=u<bt[1]?0:u<bt[2]?1:2,k=back(P(u,bt[j]+.35,bt[j]+.8)),q=P(u,(bt[j+1]>W?99:bt[j+1])-.2,(bt[j+1]>W?99:bt[j+1]));tf(s4s,S[j][0]-60,S[j][1]-60,C(k*(1-q),0,2),u*40)}
// S5
if(vis(s5,t>=f&&t<g)){const u=t-f,W=g-f,m=W*.46;vis(phn,u<m)&&(phn.at(u+.2),phn.style.transform=`scale(${1.04+.03*u})`);vis(edt,u>=m)&&edt.at(u-m);t5.at(t,f+.1,f+m+.02);t5b.at(t,f+m+.02,g+1);
 [[cb1,m-.55],[cb2,m+.25]].forEach(([x,s])=>{const p=back(P(u,s,s+.5));tf(x,0,(1-p)*120,L(.7,1,p),0,P(u,s,s+.18))})}
// S6
if(vis(s6,t>=g)){const u=t-g;const ap=io(P(u,.12,.95));
 // spark follows the logo arc
 const A=[105+218,215+206],Z=[105+649+93,215+10+94.5],K=[105+400,215+30];const bx=(1-ap)**2*A[0]+2*ap*(1-ap)*K[0]+ap*ap*Z[0],by=(1-ap)**2*A[1]+2*ap*(1-ap)*K[1]+ap*ap*Z[1];
 const land=P(u,.95,1.0);tf(l6,bx-93,by-93,L(.45,1,ap)*(1+.35*Math.sin(P(u,.9,1.35)*Math.PI)),360*io(P(u,.1,1.1)),1);vis(l6,u<1.36);vis(lp.star,u>=1.36);
 lp.arc.style.clipPath=`inset(-5px ${100-ap*100}% -5px -5px)`;
 ['tri','D','e1','c','o','d','e2','S','p','a','r','k'].forEach((n,i)=>{const s=.38+i*.05,p=out(P(u,s,s+.6));lp[n].style.opacity=P(u,s,s+.2);lp[n].style.transform=n=='tri'?`translate(${(1-p)*-70}px,${(1-p)*70}px)`:`translateY(${(1-p)*(i<7?70:-60)}px)`});
 lw.style.transform=`scale(${L(1.06,1,sm(P(u,0,3)))})`;
 const fp=exp(P(u,1.0,1.9));fl.style.transform=`translateY(${(1-fp)*1080}px)`;[[f1,1.25],[btn,1.75]].forEach(([x,s])=>{const p=exp(P(u,s,s+.8));tf(x,0,(1-p)*90,1,0,P(u,s,s+.35))});f2w.forEach((x,i)=>{const p=P(u,1.5+i*.16,1.8+i*.16);x.style.opacity=p;x.style.display='inline-block';x.style.transform=`translateY(${(1-out(p))*30}px)`});
 shn.style.left=L(-200,1000,sm(P((u-2.5)%2.2,0,.9)))+'px';btn.style.scale=1+.012*Math.sin(Math.max(0,u-2.4)*4.2)}
// transitions
const fk=[[a,.5],[b,0],[g,1]].reduce((m,[x,v])=>Math.max(m,v*(t<x?P(t,x-.16,x)**2:1-P(t,x,x+.45))),0);vis(flash,fk>.002);flash.style.opacity=fk;
let sk1=0;[c,d,e,f].forEach(x=>{const p=P(t,x-.22,x+.3);if(p>0&&p<1){sk1=1;streak.style.transform=`translateX(${L(-1300,1300,p)}px) scaleX(1.5)`}});vis(streak,sk1);
// captions
const gq=D.caps.find(q=>t>=q.s&&t<q.e),lt=t>=e&&t<f;if(vis(cap,!!gq&&t<g)){const kk=gq.s+'';if(cap.k!==kk){cap.k=kk;cap.innerHTML='<div class=in>'+gq.w.map(w=>`<span>${w.t}</span>`).join('')+'</div>'}
 const bx=cap.firstChild;bx.style.background=lt?'rgba(7,15,70,.94)':'rgba(7,9,45,.58)';[...bx.children].forEach((s,i)=>{const w=gq.w[i],on=t>=w.s,n=on&&(i==gq.w.length-1||t<gq.w[i+1].s);s.style.color=n?'#ff9a4d':'#fff';s.style.opacity=on?1:.42});bx.style.transform=`translateY(${(1-out(P(t,gq.s,gq.s+.2)))*24}px)`;cap.style.opacity=P(t,gq.s,gq.s+.12)}
gx.putImageData(gd[Math.floor(t*15)%4],0,0);
await Promise.all(pend)};
window.ready=1}
init().catch(e=>console.error(e.stack));
