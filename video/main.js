import * as T from 'three';import {RoomEnvironment} from './package/examples/jsm/environments/RoomEnvironment.js';
const LANG=new URLSearchParams(location.search).get('l')||'en';
export const D=[5,3,5,7,11,11,11,13,12,10,5,8],B=[0];D.forEach(d=>B.push(B.at(-1)+d));
const OFF=1.3;
const Q={en:{4:[0,.74,1.32,2.18,3.16,3.68],5:[3.22,4.72,5.94,7.1],6:[2.02,3.58,4.9,6.1],7:[1.52,2.2,3.18,3.74],8:[2.5,3.28,4.5,5.4,6.28],9:[0,.92,1.84,2.66,4.44,5.32,5.78,6.28,7.44],10:[2.6,3.66,4.54,5.3]},
hi:{4:[0,.34,.98,2.06,3.38,3.86],5:[2.92,4.44,5.48,6.82],6:[1.6,3.1,4.56,5.78],7:[1.86,2.86,4.12,4.82],8:[2.52,3.18,4.44,5.62,7],9:[0,.76,1.78,2.68,3.98,4.62,5.3,5.98,7.8],10:[3.08,3.94,5.04,6.6]}}[LANG];
const q=(s,i)=>Q[s][i]+(s==4?.35:OFF);
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lp=(a,b,k)=>a+(b-a)*k,io=x=>{x=cl(x);return x<.5?4*x*x*x:1-(-2*x+2)**3/2},out=x=>1-(1-cl(x))**4,back=x=>{x=cl(x);const c=1.25;return 1+(c+1)*(x-1)**3+c*(x-1)**2};
const rnd=s=>{const x=Math.sin(s*127.1+3.7)*43758.5453;return x-Math.floor(x)};
const N='#0b1650',P='#5a16b4',M='#c2185b',O='#e65a00';
const COL=['',N,N,'#ffffff',N,O,M,N,P,M,O,N,'#ffffff'],LIT=['','#2a3fa8','#2a3fa8','#fff','#2a3fa8','#ff9a2e','#ee4a86','#2a3fa8','#8a45ea','#ee4a86','#ff9a2e','#2a3fa8','#fff'];
const HEAD={1:'One app for every need',4:'Six services. One home screen.',5:'Devotional Services',6:'Events (Rent)',7:'Home Improvement',8:'Home Equipments (Rent)',9:'Yoga & Wellness Services',10:'Property Rent/ Buy',11:'Every service. One app.'};
const TAG={5:'Pujas and ceremonies, booked from the app',6:'Decoration and setup for every celebration',7:'Repairs and upgrades for your home',8:'Home appliances on rent',9:'Find a session that suits you',10:'Search homes to rent or buy'};
const NAMES={5:['Satyanarayan Katha','Griha Pravesh','Mundan Ceremony','Office Puja'],6:['Birthday Decoration','Wedding Decoration','Corporate Event','Festival Setup'],7:['Plumbing','Electrical Work','Painting','Carpentry'],8:['TV','Washing Machine','Refrigerator','Air Conditioner','Purifier'],9:['Hatha Yoga','Power Yoga','Meditation','Prenatal Yoga']};
// ---------- backgrounds
const bgs=document.getElementById('bgs'),fg=document.getElementById('fg'),bg=[];
const svg={};
{let s='';for(let k=0;k<4;k++){const y=430+k*250,dir=k%2?1:-1;let g='';for(let j=0;j<9;j++){const x=-20+j*140,yy=y+Math.sin(j/8*Math.PI)*110+dir*j*8;g+=`<circle cx="${x}" cy="${yy+22}" r="70" fill="url(#gl)" class="glow"/><circle cx="${x}" cy="${yy+22}" r="15" class="bulb"/>`}
s+=`<g data-k="${k}"><path d="M-40 ${y} ${Array.from({length:9},(_,j)=>`L${-20+j*140} ${y+Math.sin(j/8*Math.PI)*110+dir*j*8}`).join(' ')}" fill="none" stroke="#7d0d39" stroke-width="5"/>${g}</g>`}svg[6]=`<defs><radialGradient id="gl"><stop offset="0" stop-color="#ffe9a8" stop-opacity=".95"/><stop offset="1" stop-color="#ffd166" stop-opacity="0"/></radialGradient></defs>`+s;}
svg[9]=[0,1,2,3,4].map(i=>`<circle class="br" cx="540" cy="1020" r="${260+i*150}" fill="#fff" fill-opacity=".06"/>`).join('');
svg[8]=`<ellipse cx="540" cy="1130" rx="500" ry="120" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="4"/><ellipse cx="540" cy="1130" rx="620" ry="170" fill="none" stroke="#fff" stroke-opacity=".12" stroke-width="3"/>`;
{let s='';const h=[[-20,520,190],[150,760,170],[300,600,150],[640,690,170],[790,520,150],[920,820,190]];h.forEach(([x,ht,w],i)=>{const y=1920-ht-230;s+=`<g class="bd" data-i="${i}"><path d="M${x} 1920V${y}H${x+w}V1920" pathLength="1"/>`;for(let r=0;r<Math.floor(ht/110);r++)for(let c=0;c<2;c++)s+=`<rect x="${x+30+c*(w/2-8)}" y="${y+45+r*105}" width="${w/2-50}" height="48" pathLength="1"/>`;s+='</g>'});svg[10]=`<g fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="5" stroke-dasharray="1">${s}</g><g id="pin"><path d="M0 0C-70-90-85-120-85-165A85 85 0 0 1 85-165C85-120 70-90 0 0Z" fill="#fff"/><circle cy="-165" r="34" fill="${O}"/></g>`;}
for(let i=1;i<=12;i++){const d=document.createElement('div');d.className='bg';d.style.background=COL[i]=='#ffffff'?'#fff':`radial-gradient(900px 1000px at 50% 52%,${LIT[i]},${COL[i]} 85%)`;d.style.zIndex=i;d.innerHTML=svg[i]?`<svg viewBox="0 0 1080 1920">${svg[i]}</svg>`:'';bgs.append(d);bg[i]=d}
// ---------- foreground
fg.innerHTML=`<div id=ic style="position:absolute;inset:0"></div><div id=cap></div>`+Object.entries(HEAD).map(([k,h])=>`<div class=hd id=h${k}>${h.split(' ').map(w=>`<span><i>${w.replace('&','&amp;')}</i></span>`).join('')}</div>`).join('')+`<div id=nms></div><canvas id=fx width=1080 height=1920 style="position:absolute;inset:0"></canvas><div id=white></div><div id=logo><div id=lm style="background-image:url(mark.png);left:210px;top:420px;width:660px;height:${660*414/434}px"></div><div id=lw style="background-image:url(word.png);left:120px;top:1100px;width:840px;height:${840*170/580}px"></div><div id=ls style="left:0;top:380px;width:1080px;height:1000px"></div></div><div id=cta>Download the app<div id=sw></div></div>`;
const $=i=>document.getElementById(i),nms=$('nms');
const ICON=['M60 12C60 12 22 58 22 80a38 38 0 0 0 76 0C98 58 60 12 60 12Z','M68 8 26 68h30l-8 44 46-64H62Z','M20 100c22 0 14-28 34-28s18 30-6 34c-12 2-28-6-28-6ZM58 70 100 14c6-6 14 2 9 9L70 82','M10 40H110V80H10ZM10 53H70M40 66H110M84 53H100'];
$('ic').innerHTML=ICON.map((p,i)=>`<svg viewBox="0 0 120 120" style="position:absolute;width:210px;height:210px"><path d="${p}" pathLength="1" fill="none" stroke="#ffb133" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1"/></svg>`).join('');
// ---------- three
const R=new T.WebGLRenderer({canvas:$('c'),alpha:true,antialias:true,preserveDrawingBuffer:true});R.setSize(1080,1920,false);
const sc=new T.Scene,cam=new T.PerspectiveCamera(30,9/16,.1,60);cam.position.z=14;
sc.environment=new T.PMREMGenerator(R).fromScene(new RoomEnvironment(),.04).texture;
const key=new T.DirectionalLight('#fff',2.2);key.position.set(-4,6,8);sc.add(key);
const W=2.42,H=W*1280/576,sw=W-.16,sh=sw*1280/576;
const rr=(w,h,r)=>{const s=new T.Shape,x=-w/2,y=-h/2;s.moveTo(x+r,y);s.lineTo(x+w-r,y);s.absarc(x+w-r,y+r,r,-Math.PI/2,0);s.lineTo(x+w,y+h-r);s.absarc(x+w-r,y+h-r,r,0,Math.PI/2);s.lineTo(x+r,y+h);s.absarc(x+r,y+h-r,r,Math.PI/2,Math.PI);s.lineTo(x,y+r);s.absarc(x+r,y+r,r,Math.PI,Math.PI*1.5);return s};
const plane=(w,h,r)=>{const g=new T.ShapeGeometry(rr(w,h,r),12),p=g.attributes.position,u=g.attributes.uv;for(let i=0;i<p.count;i++)u.setXY(i,p.getX(i)/w+.5,p.getY(i)/h+.5);return g};
const basic=o=>new T.MeshBasicMaterial({toneMapped:false,transparent:true,...o});
const ph=new T.Group;sc.add(ph);
{const g=new T.ExtrudeGeometry(rr(W-.04,sh+.12,.33),{depth:.13,bevelEnabled:true,bevelThickness:.045,bevelSize:.035,bevelSegments:5,curveSegments:18});g.translate(0,0,-.13);
ph.add(new T.Mesh(g,new T.MeshStandardMaterial({color:'#8f95a8',metalness:1,roughness:.24})));
const f=new T.Mesh(plane(W-.03,sh+.13,.33),new T.MeshStandardMaterial({color:'#05060a',roughness:.25}));f.position.z=.048;ph.add(f);
const b=new T.Mesh(plane(W-.03,sh+.13,.33),new T.MeshStandardMaterial({color:'#1b2350',metalness:.5,roughness:.35}));b.rotation.y=Math.PI;b.position.z=-.178;ph.add(b);
for(const y of [1.95,1.35]){const m=new T.Mesh(new T.CylinderGeometry(.24,.24,.07,40),new T.MeshStandardMaterial({color:'#0a0c18',metalness:.6,roughness:.2}));m.rotation.x=Math.PI/2;m.position.set(.72,y,-.21);ph.add(m)}
const btn=new T.Mesh(new T.BoxGeometry(.03,.5,.06),new T.MeshStandardMaterial({color:'#8f95a8',metalness:1,roughness:.3}));btn.position.set(W/2+.02,.7,-.07);ph.add(btn)}
const tex=i=>{const t=new T.Texture(i);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;t.generateMipmaps=true;t.needsUpdate=true;return t};
const img=u=>new Promise((r,j)=>{const i=new Image;i.onload=()=>r(i);i.onerror=()=>j(u);i.src=u});
const fr=t=>`cap/${String(Math.round(t*30)+1).padStart(5,'0')}.jpg`,cache=new Map;
const frame=async t=>{const u=fr(t);if(!cache.has(u)){if(cache.size>60)cache.delete(cache.keys().next().value);cache.set(u,await img(u))}return cache.get(u)};
const scr=new T.Mesh(plane(sw,sh,.27),basic({}));scr.position.z=.056;ph.add(scr);const stx=tex(await frame(0));scr.material.map=stx;
// glass streak
{const c=document.createElement('canvas');c.width=256;c.height=512;const x=c.getContext('2d'),g=x.createLinearGradient(0,0,256,300);g.addColorStop(.3,'#fff0');g.addColorStop(.48,'#ffffff26');g.addColorStop(.5,'#ffffff08');g.addColorStop(.66,'#fff0');x.fillStyle=g;x.fillRect(0,0,256,512);var glass=new T.Mesh(plane(sw,sh,.27),basic({map:tex(c),depthWrite:false}));glass.position.z=.06;ph.add(glass)}
const shT=(()=>{const c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d');x.filter='blur(22px)';x.fillStyle='#000';x.beginPath();x.roundRect(48,48,160,160,26);x.fill();return tex(c)})();
const phS=new T.Mesh(new T.PlaneGeometry(W*1.62,H*1.55),basic({map:shT,opacity:.4,depthWrite:false}));phS.renderOrder=-5;sc.add(phS);
// launcher
const li=await img('launch.jpg'),LW=841,mkL=(()=>{const c=document.createElement('canvas');c.width=1682;c.height=li.height;return c})(),lx=mkL.getContext('2d');
const lb=document.createElement('canvas');lb.width=1682;lb.height=li.height;{const x=lb.getContext('2d');x.filter='blur(9px)';x.drawImage(li,0,0);x.filter='none';x.save();x.globalCompositeOperation='destination-out';const g=x.createRadialGradient(840,1270,190,840,1270,290);g.addColorStop(0,'#000');g.addColorStop(1,'#0000');x.fillStyle=g;x.fillRect(0,0,1682,li.height);x.restore()}
// cards
function mkCard(im,r,w,pad=10,rad=.1){const [x0,y0,x1,y1]=r,k=im.width/576,c=document.createElement('canvas'),cw=x1-x0+pad*2,ch=y1-y0+pad*2,S=3;c.width=cw*S;c.height=ch*S;const x=c.getContext('2d');x.imageSmoothingQuality='high';x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height);x.beginPath();x.roundRect(pad*S,pad*S,(x1-x0)*S,(y1-y0)*S,pad>7?17*S:8*S);x.clip();x.drawImage(im,x0*k,y0*k,(x1-x0)*k,(y1-y0)*k,pad*S,pad*S,(x1-x0)*S,(y1-y0)*S);
const h=w*ch/cw,g=new T.Group,m=new T.Mesh(plane(w,h,rad),basic({map:tex(c)})),s=new T.Mesh(new T.PlaneGeometry(w*1.6,h*1.6),basic({map:shT,opacity:.42,depthWrite:false}));s.position.set(.05,-.1,-.03);g.add(s,m);g.visible=false;sc.add(g);
g.userData={w,h,sx:((x0+x1)/2/576-.5)*sw,sy:(.5-(y0+y1)/2/1280)*sh,ss:(x1-x0)/576*sw/(w*(x1-x0)/cw),m,s};return g}
const r1=[[31,821,191,1010],[207,821,367,1010],[383,821,543,1010]],r1b=[[31,843,191,1010],[207,843,367,1010],[383,843,543,1010]],r2=[[31,1033,191,1202],[207,1033,367,1202]];
const C={};const F=async(s,t,rs,w)=>{const im=await frame(t);C[s]=rs.map(r=>mkCard(im,r,w))};
await F(5,10,[...r1,r2[0]],1.62);await F(6,14,[...r1,r2[0]],1.62);await F(7,18.7,[...r1b,r2[0]],1.62);await F(8,22.5,[...r1,...r2],1.45);
const G=[[34,148,273,354],[303,148,542,354],[34,376,273,607],[303,376,542,607],[34,631,273,861],[303,631,542,861]];{const im=await frame(27);C[4]=G.map(r=>mkCard(im,r,1.7,6))}
C[9]=[];for(const [n,x] of [['hatha',390],['power',138],['medit',305],['prenat',76]])C[9].push(mkCard(await img(`y_${n}.jpg`),[x+2,509,x+159,698],1.62));
C[10]=[mkCard(await frame(37.5),[14,752,562,1236],3.0,8,.16)];
{const im=await frame(27);C[11]=[mkCard(im,[292,1168,428,1248],1.15,6,.12)]}
// stream: every one of the 21 service cards
const stream=[];{const L=[5,6,7,8,9].flatMap(s=>C[s]);L.forEach((g,i)=>{const n=new T.Group,m=g.userData.m.clone(),s=g.userData.s.clone();m.material=m.material.clone();s.material=s.material.clone();n.add(s,m);n.visible=false;sc.add(n);stream.push(n)})}
// highlight outlines
const mkHi=(w,h,p)=>{const o=rr(w+.05,h+.05,.06);o.holes.push(rr(w,h,.045));const m=new T.Mesh(new T.ShapeGeometry(o,8),basic({color:'#ff8a00',depthTest:false}));m.renderOrder=20;p.add(m);m.visible=false;return m};
const onS=(m,x0,y0,x1,y1)=>m.position.set(((x0+x1)/2/576-.5)*sw,(.5-(y0+y1)/2/1280)*sh,.07);
const yf=[276,747,985,1102,1196].map(y=>{const m=mkHi(520/576*sw,66/1280*sh,ph);onS(m,28,y-33,548,y+33);return m});
const pc=C[10][0],pk=pc.userData.w/564,pf=[[122,855,546,919],[122,950,546,1014],[122,1045,546,1109],[28,1144,548,1212]].map(([a,b,c,d])=>{const m=mkHi((c-a)*pk,(d-b)*pk,pc);m.position.set(((a+c)/2-288)*pk,-((b+d)/2-994)*pk,.02);return m});
// tap dots
const ringG=new T.RingGeometry(.86,1,48),dotG=new T.CircleGeometry(1,40),dot=new T.Mesh(dotG,basic({color:'#fff',opacity:.6,depthTest:false})),ring=new T.Mesh(ringG,basic({color:'#ff8a00',depthTest:false}));dot.renderOrder=ring.renderOrder=21;ph.add(dot,ring);
const tap=(l,t0,x,y)=>{const a=l-t0;if(a<-.45||a>.6)return;const px=(x/576-.5)*sw,py=(.5-y/1280)*sh;dot.visible=a<.25;dot.position.set(px,py,.075);dot.scale.setScalar(a<0?lp(.2,.115,io((a+.45)/.45)):.115+a*.1);dot.material.opacity=cl((a+.45)*4)*cl((.25-a)*6)*.75;if(a>0){ring.visible=true;ring.position.set(px,py,.076);ring.scale.setScalar(.1+out(a/.6)*.45);ring.material.opacity=1-a/.6}};
// petals / confetti
const petG=(()=>{const s=new T.Shape;s.moveTo(0,-.13);s.bezierCurveTo(.13,-.06,.11,.1,0,.14);s.bezierCurveTo(-.11,.1,-.13,-.06,0,-.13);const g=new T.ShapeGeometry(s,8),p=g.attributes.position;for(let i=0;i<p.count;i++)p.setZ(i,p.getX(i)**2*3);return g})(),conG=new T.PlaneGeometry(.11,.16);
const parts=(n,g,cs)=>Array.from({length:n},(_,i)=>{const m=new T.Mesh(g,basic({color:cs[i%cs.length],side:T.DoubleSide}));m.visible=false;sc.add(m);return m});
const petals=parts(46,petG,['#ffc21a','#ffdf6b','#d81b60','#ff7a00','#fff0c2']),conf=parts(60,conG,['#ffd166','#fff','#8e24aa','#ff8a00','#4fc3f7']);
const fall=(ps,t,a,sp)=>ps.forEach((m,i)=>{m.visible=a>0;if(!m.visible)return;const z=lp(-4,4,rnd(i+1)),h=(14-z)*.27+.4;let y=((rnd(i+50)*2*h-t*(sp+rnd(i+9)*.5))%(2*h)+2*h)%(2*h)-h;m.position.set(lp(-1,1,rnd(i+20))*(14-z)*.16+Math.sin(t*1.1+i)*.25,y,z);m.rotation.set(t*(1+rnd(i))+i,t*.8+i*2,t*.6+i);m.material.opacity=a});
// ---------- phone poses  [x,y,s,rx,ry,rz]
const zoomTap=(l,a,b)=>io((l-a)/.8)-0*b;
const side=(sgn)=>(l,d)=>{const z=io((l-.7)/1.1);return[sgn*.05,-.42+.28*z,1+.1*z,.05,sgn*(.42-.2*io((l-.2)/d))+Math.sin(l*.7)*.05,-sgn*.02]};
const PO={1:(l)=>{const a=out(l/1.6),z=io((l-3)/1.9),iy=(.5-620/1870)*sh;return[0,lp(lp(-6.5,-.55,a),-iy*3.1,z),lp(1,3.1,z),lp(lp(-.9,-.12,a),0,z),lp(lp(.7,.12,a)+Math.sin(l)*.03,0,z),0]},
2:()=>PO[1](9),3:()=>[0,-8,1,-.3,-.9,0],
4:(l)=>{const k=io((l-1)/1.6);return[0,lp(-.5,-.42,k),1.02,.06,lp(-.5,.22,cl(l/7)),0]},
5:side(1),6:side(-1),7:side(1),8:(l)=>[0,-.3,.94,.09,Math.sin(l*.55)*.28,0],9:(l,d)=>[0,-.42+.06*Math.sin(l*.9),1+.03*Math.sin(l*.9),.04,.24*Math.cos(l*.4),0],10:side(-1),
11:(l)=>[0,-.5,.92,.05,lp(-.25,.25,cl(l/5)),0],12:(l)=>[0,lp(-6.5,-3.0,out((l-.2)/1.3)),1.05,lp(-.7,-.1,out((l-.2)/1.5)),lp(.8,0,io((l-.2)/1.8))+Math.sin(l*.7)*.05*cl(6-l),0]};
const DIR={4:1,5:-1,6:1,7:-1,8:1,9:-1,10:1,11:-1};
function stime(i,l){switch(i){
case 4:return l<1.1?cl(3.6+l*.6,3.6,4.1):l<1.9?lp(25.2,26.6,io((l-1.1)/.8)):27;
case 5:return l<.9?7.3:cl(7.3+(l-.9)*1.1,0,10);
case 6:return l<.9?11.7:cl(11.7+(l-.9)*1.5,0,14.2);
case 7:return l<.9?16.35:cl(16.35+(l-.9)*1.3,0,18.7);
case 8:return l<.9?20:cl(20+(l-.9)*1.2,0,22.5);
case 9:return l<4.3?27:l<4.9?lp(27.3,28.3,(l-4.3)/.6):lp(31.4,33.4,io((l-4.9)/.6));
case 10:return l<.9?34.9:cl(34.9+(l-.9)*1.3,0,37.5);
case 11:return 27;case 12:return cl(.3+l*.8,0,6.6);}return 1}
const v=new T.Vector3,qa=new T.Quaternion,qb=new T.Quaternion,eu=new T.Euler;
function place(g,from,to,k,op=1){g.visible=op>.01;if(!g.visible)return;g.position.lerpVectors(from.p,to.p,k);g.quaternion.slerpQuaternions(from.q,to.q,k);g.scale.setScalar(lp(from.s,to.s,k));g.userData.m&&(g.userData.m.material.opacity=op,g.userData.s.material.opacity=.42*op*cl(k*2))}
const src=g=>({p:ph.localToWorld(new T.Vector3(g.userData.sx,g.userData.sy,.09)),q:ph.quaternion.clone(),s:g.userData.ss*ph.scale.x});
const pose=(x,y,z,s,ry=0,rz=0)=>({p:new T.Vector3(x,y,z),q:new T.Quaternion().setFromEuler(new T.Euler(0,ry,rz)),s});
const mixP=(a,b,k)=>({p:a.p.clone().lerp(b.p,k),q:a.q.clone().slerp(b.q,k),s:lp(a.s,b.s,k)});
const REST=[[-1.36,1.0,.7],[1.36,.62,.7],[-1.36,-.72,.7],[1.36,-1.1,.7]];
const HOLD={5:1.25,6:1.2,7:.95,9:.85};
function list(s,l,d){C[s].forEach((g,i)=>{const t=q(s,i)-.3;if(l<t)return;const sg=i%2?1:-1,end=s==9?4.15:d-.62;
 const f=pose(sg*.52,-.55+Math.sin(l*2)*.03,2.5,1,-sg*.16,-sg*.05),r=pose(REST[i][0],REST[i][1]+Math.sin(l*1.3+i)*.05,1.1+.1*i,.62,-sg*.25,sg*.05);
 const a=back((l-t)/.6),nxt=q(s,i+1<C[s].length?i+1:i)-.3+(i+1<C[s].length?0:1.35),b=io((l-nxt)/.55),e=io((l-end)/.45);
 let to=mixP(f,r,b);if(e>0)to=mixP(to,pose(to.p.x*2.6,to.p.y+.4,3,.4,0,sg),e);place(g,src(g),to,a,cl(1-e*1.1)*cl((l-t)*8))})}
// ---------- names caption
const nmEl={};for(const s in NAMES)nmEl[s]=[...NAMES[s],TAG[s]].map((n,i,a)=>{const e=document.createElement('div');e.className='nm'+(i==a.length-1?' tag':'');e.textContent=n;nms.append(e);return e});nmEl[10]=['Select location','Select BHK','Select apartment',TAG[10]].map((n,i)=>{const e=document.createElement('div');e.className='nm'+(i==3?' tag':'');e.textContent=n;nms.append(e);return e});
const fx=$('fx').getContext('2d');
window.renderAt=async t=>{
 let i=1;while(i<12&&t>=B[i])i++;const l=t-B[i-1],d=D[i-1];
 sc.children.forEach(o=>{if(o!==ph&&o!==key&&o!==phS)o.visible=false});yf.forEach(m=>m.visible=false);pf.forEach(m=>m.visible=false);dot.visible=ring.visible=false;
 // phone pose with spin across scene cuts
 let p=PO[i](l,d),spin=0;const X=.5;let w=0,j=i;
 if(i>=3&&i<12&&l>d-X){w=io((l-d+X)/(2*X));j=i+1;const p2=PO[j](l-d,D[j-1]);p=p.map((a,k)=>lp(a,p2[k],w));spin=w*(DIR[i]||0)*Math.PI*2}
 else if(i>=4&&l<X){w=io((l+X)/(2*X));const p1=PO[i-1](D[i-2]+l,D[i-2]);p=p.map((a,k)=>lp(p1[k],a,w));spin=(w-1)*(DIR[i-1]||0)*Math.PI*2}
 ph.position.set(p[0],p[1],0);ph.scale.setScalar(p[2]);ph.rotation.set(p[3],p[4]+spin,p[5]);ph.updateMatrixWorld();ph.visible=!(i==3&&l<d-X)&&!(i==2&&l>2.98);
 phS.visible=ph.visible&&i>2;phS.position.set(p[0]+.25,p[1]-.3,-1);phS.scale.set(p[2]*(.35+.65*Math.abs(Math.cos(p[4]+spin))),p[2],1);phS.material.opacity=i==12?.22:.42;
 glass.material.map.offset.set(Math.sin(p[4]+spin)*.4,0);glass.visible=i!=2;
 // screen
 if(i<=2){const f=i==1?io((l-1.4)/1.2)*(1-0*l):1;lx.globalAlpha=1;lx.drawImage(li,0,0);lx.globalAlpha=f;lx.drawImage(lb,0,0);lx.globalAlpha=1;
  const lift=i==1?io((l-2.2)/.8)*.18:.18-.3*Math.sin(cl((l-.55)/.4)*Math.PI)*.6;const r=106*(1+lift);lx.save();lx.shadowColor='#0008';lx.shadowBlur=60*cl(lift*5);lx.shadowOffsetY=16;lx.beginPath();lx.arc(840,1241,r-3,0,7);lx.fillStyle='#fff';lx.fill();lx.restore();lx.save();lx.beginPath();lx.arc(840,1241,r-3,0,7);lx.clip();lx.drawImage(li,840-106,1241-106,212,212,840-r,1241-r,2*r,2*r);
  if(i==1&&l>2.9){const s=(l-2.9)/.8;const g=lx.createLinearGradient(840-r+(s*4-2)*r,0,840-r+(s*4-1)*r,80);g.addColorStop(0,'#fff0');g.addColorStop(.5,'#fffb');g.addColorStop(1,'#fff0');lx.fillStyle=g;lx.fillRect(840-r,1241-r,2*r,2*r)}lx.restore();
  if(stx.image!==mkL){stx.dispose();stx.image=mkL}stx.needsUpdate=true}
 else if(ph.visible){const im=await frame(stime(i==3?4:i,i==3?0:l));if(stx.image!==im){stx.dispose();stx.image=im;stx.needsUpdate=true}}
 // taps
 if(i==5)tap(l,.95,155,640);if(i==6)tap(l,.95,425,640);if(i==7)tap(l,.95,155,880);if(i==8)tap(l,.95,425,880);if(i==9)tap(l,4.25,150,740);if(i==10)tap(l,.95,425,740);
 // cards
 if(i==4)C[4].forEach((g,k)=>{const t0=Math.max(q(4,k)+.35,1.95+k*.16),a=l-t0;if(a<0||a>1.6)return;const s=src(g),u=Math.sin(cl(a/1.5)*Math.PI)**.6,sg=k%2?1:-1;const to=pose(s.p.x+sg*.12,s.p.y+.05,1.15,s.s*1.32,p[4]*.4,0);place(g,s,to,u,cl(a*10)*cl((1.6-a)*8))});
 if([5,6,7,9].includes(i))list(i,l,d);
 if(i==5||(i==6&&l<.3))fall(petals,t,i==5?cl(l*1.2)*cl((d-l)*2.5+.3):1-l/.3,.55);
 if(i==6)fall(conf,t,cl((l-.2)*2)*cl((d-l)*2.5)*.95,.9);
 if(i==8){const n=5,seq=[0,1,2,3,4].map(k=>q(8,k)-.35);let a=0;for(let k=1;k<n;k++)a+=io((l-seq[k])/.6);a+=Math.max(0,io((l-seq[4]-1.6)/5)*5);const inn=back((l-seq[0]+.15)/.8),e=io((l-d+.6)/.45);C[8].forEach((g,k)=>{const th=(k-a)*Math.PI*2/n,fz=Math.cos(th),x=Math.sin(th)*1.62;const to=pose(x,-.72+.1*(1-fz),fz*2.1,lp(.62,1.02,(fz+1)/2),Math.sin(th)*.3);if(l<seq[0]-.15)return;const o=e>0?mixP(to,pose(x*2.5,-.7,2,.3),e):to;place(g,src(g),o,inn,cl(1-e*1.1)*cl((l-seq[0]+.15)*6))})}
 if(i==9)yf.forEach((m,k)=>{const a=l-q(9,4+k)+.1;m.visible=a>0&&a<(k==4?3:1.1);m.material.opacity=cl(a*6)*cl(((k==4?3:1.1)-a)*5)});
 if(i==10){const g=pc,t0=2.7,a=back((l-t0)/.8),e=io((l-d+.6)/.45);if(l>t0){let to=pose(0,-.5+Math.sin(l*1.2)*.03,1.9,1,-.12+.05*Math.sin(l*.8),0);if(e>0)to=mixP(to,pose(0,-3.4,2,.6),e);place(g,src(g),to,a,1-e);pf.forEach((m,k)=>{const b=l-q(10,k)+.1;m.visible=b>0;m.material.opacity=cl(b*6)*(k==3?1:cl((1.0-b)*5))*(1-e);m.visible=m.material.opacity>.01})}}
 if(i==11){stream.forEach((g,k)=>{const r=Math.floor(k/3),lane=k%3,z=[-1.6,-2.6,1.7][lane],y=[1.75,-.2,-1.9][lane]+(rnd(k)-.5)*.5,dr=lane==1?-1:1,vx=lane==2?1.5:1.15;const off=(r-3)*1.55+dr*0;let x=dr*((l-2.4)*vx)+off;g.visible=true;const e=io((l-d+.75)/.7);g.position.set(lp(x,0,e),lp(y,-.4,e),lp(z,-1,e));g.rotation.set(0,x*-.08,0);g.scale.setScalar(lp([.8,.75,.6][lane],.05,e));const o=cl(l*3-r*.1)*cl((1-e)*3);g.children[1].material.opacity=o;g.children[0].material.opacity=.4*o});
  const g=C[11][0],a=l-(LANG=='en'?.35+.92:.35+1.44);if(a>0){const s=src(g),e=cl((d-.75-l)*5);const u=back(a/.5)*e;place(g,s,pose(0,-.95,2.7,1.25,0,0),u,cl(a*8)*cl(e*3))}}
 // backgrounds
 for(let k=1;k<=12;k++)bg[k].style.display='none';const show=(k,c)=>{bg[k].style.display='block';bg[k].style.clipPath=c};
 if(i>=3&&i<12&&l>d-.38){show(i,'none');show(i+1,`circle(${io((l-d+.38)/.76)*1300}px at 540px 1040px)`)}else if(i>=4&&l<.38){show(i-1,'none');show(i,`circle(${io((l+.38)/.76)*1300}px at 540px 1040px)`)}else show(i,'none');
 const deco=(k,ll)=>{if(k==6)bg[6].querySelectorAll('g[data-k]').forEach((g,n)=>{const o=cl((ll-(n==0?.3:q(6,n)-.4))*3)*(.86+.14*Math.sin(t*3+n));g.querySelectorAll('.glow').forEach(e=>e.style.opacity=o);g.querySelectorAll('.bulb').forEach(e=>e.setAttribute('fill',o>.3?'#fff3c4':'#8d1444'))});
  if(k==9)bg[9].querySelectorAll('.br').forEach((c,n)=>c.setAttribute('r',(260+n*150)*(1+.07*Math.sin(t*1.3-n*.5))));
  if(k==10){bg[10].querySelectorAll('.bd').forEach((g,n)=>[...g.children].forEach((c,m)=>c.setAttribute('stroke-dashoffset',1-io((ll-.3-n*.16-m*.05)/1.1)+io((ll-9.3)/.6))));const y=lp(-200,470,back((ll-.7)/.7));$('pin').setAttribute('transform',`translate(930 ${y+150})`)}};
 deco(i,l);if(i<12&&l>d-.5)deco(i+1,l-d);
 // heads
 for(const k in HEAD){const e=$('h'+k),ll=t-B[k-1],dd=D[k-1];const on=ll>-.1&&ll<dd;e.style.display=on?'block':'none';if(!on)continue;const sO=k==1?2.7:dd-.55;[...e.querySelectorAll('i')].forEach((s,n)=>s.style.transform=`translateY(${(1-out((ll-(k==1?.5:.25)-n*.09)/.6))*115-io((ll-sO-n*.03)/.4)*115}%)`)}
 // captions
 const wh=i==12||i<4;$('cap').style.background=[5,6,7,8,9,10].includes(i)?`linear-gradient(transparent,${COL[i]} 62%)`:'none';$('cap').style.height=i==10?'400px':'520px';$('cap').style.opacity=cl((l-.5)*3)*cl((d-.45-l)*4);
 for(const k in nmEl){nmEl[k].forEach((e,n)=>{if(k!=i){e.style.display='none';return}const L=nmEl[k].length,last=n==L-1;const st=last?(k==9?q(9,4)-.5:k==10?q(10,3)-.1:q(k,n-1)+1.7):q(k,n)-.15,en=last?d-.5:n==L-2?(k==9?4.3:k==10?q(10,3)-.15:q(k,n)+1.65):q(k,n+1)-.2;const a=out((l-st)/.4),b=io((l-en)/.18);e.style.display=l>st&&b<1?'block':'none';e.style.opacity=a*(1-b);e.style.transform=`translateY(${(1-a)*50-b*30}px)`})}
 // icons (home improvement)
 [...$('ic').children].forEach((e,n)=>{const st=i==7?q(7,n)-.1:99,en=i==7?(n<3?q(7,n+1)-.25:q(7,3)+1.2):0;const on=l>st&&l<en+.25;e.style.display=on?'block':'none';if(!on)return;e.style.left='435px';e.style.top='1440px';e.style.opacity=cl((en+.25-l)*5);e.firstChild.setAttribute('stroke-dashoffset',1-io((l-st)/.6));e.style.filter='drop-shadow(0 6px 14px #0009)'});
 // tap burst, white, particles
 fx.clearRect(0,0,1080,1920);let wr=0;const cy=960;
 if(i==2){const a=l-.75;if(l<.95){const k=io(l/.7);fx.globalAlpha=cl(l*4)*cl((.95-l)*6)*.55;fx.fillStyle='#fff';fx.beginPath();fx.arc(540,cy,lp(170,96,k),0,7);fx.fill();fx.globalAlpha=1}
  if(a>0)[['#ff8a00',0],['#c2185b',.12],['#6a1bd1',.24]].forEach(([c,o])=>{const b=a-o;if(b<0||b>1.1)return;fx.globalAlpha=1-b/1.1;fx.strokeStyle=c;fx.lineWidth=lp(34,6,b/1.1);fx.beginPath();fx.arc(540,cy,150+out(b/1.1)*620,0,7);fx.stroke()});fx.globalAlpha=1;
  wr=l>1.6?lp(120,1180,io((l-1.6)/1.35)):0;if(wr){for(let n=0;n<130;n++){const th=n*2.399,rr2=wr+rnd(n)*150*cl((l-1.6)*2)+20,s=2+rnd(n+7)*7;fx.fillStyle=['#ff8a00','#ffc21a','#c2185b','#6a1bd1'][n%4];fx.globalAlpha=.9*(1-rnd(n)*.5);fx.beginPath();fx.arc(540+Math.cos(th)*rr2,cy+Math.sin(th)*rr2,s,0,7);fx.fill()}fx.globalAlpha=1;fx.fillStyle='#fff';fx.beginPath();fx.arc(540,cy,wr,0,7);fx.fill()}}
 if(i==3||i==12){const a=(l-(i==3?.5:.6));if(a>0&&a<2.2)for(let n=0;n<70;n++){const th=n*2.399,b=out(a/2.2),rr2=250+b*(260+rnd(n)*420);fx.globalAlpha=(1-a/2.2)*.8*cl(a*5);fx.fillStyle=['#ff8a00','#ffc21a','#c2185b','#6a1bd1'][n%4];fx.beginPath();fx.arc(540+Math.cos(th)*rr2,(i==3?850:560)+Math.sin(th)*rr2,2+rnd(n+3)*6,0,7);fx.fill()}fx.globalAlpha=1}
 $('white').style.display='none';
 const lg=i==3||i==12;$('logo').style.display=lg?'block':'none';if(lg){const a=i==3?l+.3:l-.35,k=io(a/1.25);$('lm').style.clipPath=`inset(0 ${(1-k)*100}% 0 0)`;const b=io((a-.75)/.75),c=io((a-1.35)/.7);const cut=66;// name above, tagline below
  $('lw').style.clipPath=c<=0?`inset(${(1-b)*0}% ${(1-b)*100}% ${100-cut}% 0)`:`polygon(0 0,100% 0,100% ${cut}%,${50+50*c}% ${cut}%,${50+50*c}% 100%,${50-50*c}% 100%,${50-50*c}% ${cut}%,0 ${cut}%)`;
  const s=(l-2.5)/1.1;$('ls').style.background=s>0&&s<1?`linear-gradient(110deg,transparent ${s*140-30}%,#ffffffb0 ${s*140-18}%,transparent ${s*140-6}%)`:'none';
  const e=i==3?io((l-d+.75)/.6):0;const sc0=i==3?lp(1+.03*cl(l/4),.55,e):.8;$('logo').style.transform=`translateY(${i==12?-330:-e*300}px) scale(${sc0})`;$('logo').style.opacity=1-cl((e-.35)*2)}
 const ct=$('cta');ct.style.display=i==12&&l>2.2?'block':'none';if(i==12){ct.style.transform=`scale(${back((l-2.2)/.55)})`;$('sw').style.left=lp(-200,900,cl((l-3.6)/.9))+'px'}
 R.render(sc,cam);return 1};
await document.fonts.load('800 40px G');await document.fonts.load('700 40px G');await Promise.all([img('mark.png'),img('word.png')]);window.ready=1;
