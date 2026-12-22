import * as T from 'three';
const LANG=new URLSearchParams(location.search).get('l')||'en';
export const D=[5,5,5,8,11,11,11,13,12,10,9],B=[0];D.forEach(d=>B.push(B.at(-1)+d));
const OFF=1.3;
const Q={en:{4:[0,.74,1.32,2.18,3.16,3.68],5:[3.22,4.72,5.94,7.1],6:[2.02,3.58,4.9,6.1],7:[1.52,2.2,3.18,3.74],8:[2.5,3.28,4.5,5.4,6.28],9:[0,.92,1.84,2.66,4.44,5.32,5.78,6.28,7.44],10:[2.6,3.66,4.54,5.3]},
hi:{4:[0,.34,.98,2.06,3.38,3.86],5:[2.92,4.44,5.48,6.82],6:[1.6,3.1,4.56,5.78],7:[1.86,2.86,4.12,4.82],8:[2.52,3.18,4.44,5.62,7],9:[0,.76,1.78,2.68,3.98,4.62,5.3,5.98,7.8],10:[3.08,3.94,5.04,6.6]}}[LANG];
const q=(s,i)=>Q[s][i]+(s==4?.35:OFF);
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lp=(a,b,k)=>a+(b-a)*k,io=x=>{x=cl(x);return x<.5?4*x*x*x:1-(-2*x+2)**3/2},out=x=>1-(1-cl(x))**4,back=x=>{x=cl(x);const c=1.25;return 1+(c+1)*(x-1)**3+c*(x-1)**2};
const rnd=s=>{const x=Math.sin(s*127.1+3.7)*43758.5453;return x-Math.floor(x)};
const N='#0b1650',P='#5a16b4',M='#c2185b',O='#e65a00';
const GL=[0,[38,58,170],[42,63,190],[70,60,210],[52,66,200],[235,105,10],[205,30,100],[30,90,220],[110,50,225],[190,40,130],[235,105,10],[84,52,210]];
const HEAD={2:'One app for every need',3:'All your needs in one place',4:'Six services. One home screen.',5:'Devotional Services',6:'Events (Rent)',7:'Home Improvement',8:'Home Equipments (Rent)',9:'Yoga & Wellness Services',10:'Property Rent/ Buy'};
const TAG={5:'Pujas and ceremonies, booked from the app',6:'Decoration and setup for every celebration',7:'Repairs and upgrades for your home',8:'Home appliances on rent',9:'Find a session that suits you',10:'Search homes to rent or buy'};
const NAMES={5:['Satyanarayan Katha','Griha Pravesh','Mundan Ceremony','Office Puja'],6:['Birthday Decoration','Wedding Decoration','Corporate Event','Festival Setup'],7:['Plumbing','Electrical Work','Painting','Carpentry'],8:['TV','Washing Machine','Refrigerator','Air Conditioner','Purifier'],9:['Hatha Yoga','Power Yoga','Meditation','Prenatal Yoga']};
// ---------- backgrounds
const bgs=document.getElementById('bgs'),fg=document.getElementById('fg'),bg=[];
const svg={};
{let s='';for(let k=0;k<4;k++){const y=430+k*250,dir=k%2?1:-1;let g='';for(let j=0;j<9;j++){const x=-20+j*140,yy=y+Math.sin(j/8*Math.PI)*110+dir*j*8;g+=`<circle cx="${x}" cy="${yy+22}" r="70" fill="url(#gl)" class="glow"/><circle cx="${x}" cy="${yy+22}" r="15" class="bulb"/>`}
s+=`<g data-k="${k}"><path d="M-40 ${y} ${Array.from({length:9},(_,j)=>`L${-20+j*140} ${y+Math.sin(j/8*Math.PI)*110+dir*j*8}`).join(' ')}" fill="none" stroke="#7a5560" stroke-width="5"/>${g}</g>`}svg[6]=`<defs><radialGradient id="gl"><stop offset="0" stop-color="#ffe9a8" stop-opacity=".95"/><stop offset="1" stop-color="#ffd166" stop-opacity="0"/></radialGradient></defs>`+s;}
svg[9]=[0,1,2,3,4].map(i=>`<circle class="br" cx="540" cy="1020" r="${260+i*150}" fill="none" stroke="#fff" stroke-opacity=".13" stroke-width="3"/>`).join('');
svg[8]=`<ellipse cx="540" cy="1130" rx="500" ry="120" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="4"/><ellipse cx="540" cy="1130" rx="620" ry="170" fill="none" stroke="#fff" stroke-opacity=".12" stroke-width="3"/>`;
{let s='';const h=[[-20,520,190],[150,760,170],[300,600,150],[640,690,170],[790,520,150],[920,820,190]];h.forEach(([x,ht,w],i)=>{const y=1920-ht-230;s+=`<g class="bd" data-i="${i}"><path d="M${x} 1920V${y}H${x+w}V1920" pathLength="1"/>`;for(let r=0;r<Math.floor(ht/110);r++)for(let c=0;c<2;c++)s+=`<rect x="${x+30+c*(w/2-8)}" y="${y+45+r*105}" width="${w/2-50}" height="48" pathLength="1"/>`;s+='</g>'});svg[10]=`<g fill="none" stroke="#fff" stroke-opacity=".34" stroke-width="4" stroke-dasharray="1">${s}</g><g id="pin"><path d="M0 0C-70-90-85-120-85-165A85 85 0 0 1 85-165C85-120 70-90 0 0Z" fill="#fff"/><circle cy="-165" r="34" fill="#e65a00"/></g>`;}
for(let i=1;i<=11;i++){const d=document.createElement('div');d.className='bg';d.innerHTML=svg[i]?`<svg viewBox="0 0 1080 1920">${svg[i]}</svg>`:'';bgs.append(d);bg[i]=d}
// ---------- foreground
const SI={5:'M60 104C30 104 14 84 14 66c16 0 30 8 38 22C44 66 48 40 60 20c12 20 16 46 8 68 8-14 22-22 38-22 0 18-16 38-46 38Z',6:'M18 28H102V104H18ZM18 50H102M40 16V38M80 16V38M60 60l5 11 12 1-9 8 3 12-11-6-11 6 3-12-9-8 12-1Z',7:'M22 104 66 56M50 36 76 14l30 28-10 10-10-4-18 20-14-14 4-10Z',8:'M24 12H96V108H24ZM24 32H96M60 44a25 25 0 1 1 0 50a25 25 0 1 1 0-50M36 22H48M80 22h4M42 72c12-8 24 8 36 0',9:'M60 14a10 10 0 1 1 0 20a10 10 0 1 1 0-20M60 40C48 40 46 52 46 72L22 88M60 40c12 0 14 12 14 32l24 16M18 100c20-14 34-14 42-6 8-8 22-8 42 6-26 8-58 8-84 0Z',10:'M14 58 60 18l46 40M26 50V104H94V50M50 104V74H70V104'};
fg.innerHTML=`<div id=cap></div><div id=ic style="position:absolute;inset:0"></div>`+Object.entries(HEAD).map(([k,h])=>`<div class="hd${k>4?' sv':''}" id=h${k}>${h.split(' ').map(w=>`<span><i>${w.replace('&','&amp;')}</i></span>`).join('')}</div>`).join('')+Object.entries(SI).map(([k,p])=>`<svg class=si id=si${k} viewBox="0 0 120 120"><path d="${p}" pathLength="1"/></svg>`).join('')+`<div id=nms></div><canvas id=fx width=1080 height=1920></canvas><div id=cta>Download the app<div id=sw></div></div><div id=blk></div>`;
const $=i=>document.getElementById(i),nms=$('nms');
const ICON=['M60 12C60 12 22 58 22 80a38 38 0 0 0 76 0C98 58 60 12 60 12Z','M68 8 26 68h30l-8 44 46-64H62Z','M20 100c22 0 14-28 34-28s18 30-6 34c-12 2-28-6-28-6ZM58 70 100 14c6-6 14 2 9 9L70 82','M10 40H110V80H10ZM10 53H70M40 66H110M84 53H100'];
$('ic').innerHTML=ICON.map((p,i)=>`<svg viewBox="0 0 120 120" style="position:absolute;width:210px;height:210px"><path d="${p}" pathLength="1" fill="none" stroke="#ffb133" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1"/></svg>`).join('');
// ---------- three
const R=new T.WebGLRenderer({canvas:$('c'),alpha:true,antialias:true,preserveDrawingBuffer:true});const PR=window.devicePixelRatio;R.setPixelRatio(1);R.setSize(1080*PR,1920*PR,false);
const sc=new T.Scene,cam=new T.PerspectiveCamera(30,9/16,.1,60);cam.position.z=14;
const env=new T.Scene;{const st=(c,k,w,h,x,y,z)=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(k),side:T.DoubleSide}));m.position.set(x,y,z);m.lookAt(0,0,0);env.add(m)};
st('#ff9040',16,1.3,9,-7,1,1.5);st('#7d4dff',20,1.6,9,7,0,.5);st('#ffffff',16,5,1.3,0,7,2.5);st('#ffffff',9,.7,8,-4.2,1,6.5);st('#dfe6ff',6,.4,8,4.8,0,6.5);st('#ffffff',10,1.2,8,-3,0,-7);st('#ffffff',5,8,.8,0,-7,2)}
const ET=new T.PMREMGenerator(R).fromScene(env,.015).texture;sc.environment=ET;
const key=new T.DirectionalLight('#fff',.5);key.position.set(-4,6,8);sc.add(key);const EM=[];
const W=2.42,H=W*1280/576,sw=W-.16,sh=sw*1280/576;
const rr=(w,h,r)=>{const s=new T.Shape,x=-w/2,y=-h/2;s.moveTo(x+r,y);s.lineTo(x+w-r,y);s.absarc(x+w-r,y+r,r,-Math.PI/2,0);s.lineTo(x+w,y+h-r);s.absarc(x+w-r,y+h-r,r,0,Math.PI/2);s.lineTo(x+r,y+h);s.absarc(x+r,y+h-r,r,Math.PI/2,Math.PI);s.lineTo(x,y+r);s.absarc(x+r,y+r,r,Math.PI,Math.PI*1.5);return s};
const plane=(w,h,r)=>{const g=new T.ShapeGeometry(rr(w,h,r),12),p=g.attributes.position,u=g.attributes.uv;for(let i=0;i<p.count;i++)u.setXY(i,p.getX(i)/w+.5,p.getY(i)/h+.5);return g};
const basic=o=>new T.MeshBasicMaterial({toneMapped:false,transparent:true,...o});
const ph=new T.Group;sc.add(ph);
{const g=new T.ExtrudeGeometry(rr(W-.04,sh+.12,.33),{depth:.13,bevelEnabled:true,bevelThickness:.045,bevelSize:.035,bevelSegments:5,curveSegments:18});g.translate(0,0,-.13);
ph.add(new T.Mesh(g,new T.MeshStandardMaterial({color:'#8f95a8',metalness:1,roughness:.2})));
const f=new T.Mesh(plane(W-.03,sh+.13,.33),new T.MeshStandardMaterial({color:'#05060a',roughness:.25}));f.position.z=.048;ph.add(f);
const b=new T.Mesh(plane(W-.03,sh+.13,.33),new T.MeshStandardMaterial({color:'#11142a',metalness:.85,roughness:.3}));b.rotation.y=Math.PI;b.position.z=-.178;ph.add(b);
for(const y of [1.95,1.35]){const m=new T.Mesh(new T.CylinderGeometry(.24,.24,.07,40),new T.MeshStandardMaterial({color:'#0a0c18',metalness:.6,roughness:.2}));m.rotation.x=Math.PI/2;m.position.set(.72,y,-.21);ph.add(m)}
const btn=new T.Mesh(new T.BoxGeometry(.03,.5,.06),new T.MeshStandardMaterial({color:'#8f95a8',metalness:1,roughness:.3}));btn.position.set(W/2+.02,.7,-.07);ph.add(btn)}
const tex=i=>{const t=new T.Texture(i);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;t.generateMipmaps=true;t.needsUpdate=true;return t};
const img=u=>new Promise((r,j)=>{const i=new Image;i.onload=()=>r(i);i.onerror=()=>j(u);i.src=u});
const fr=t=>`cap/${String(Math.round(t*30)+1).padStart(5,'0')}.jpg`,cache=new Map;
const frame=async t=>{const u=fr(t);if(!cache.has(u)){if(cache.size>60)cache.delete(cache.keys().next().value);cache.set(u,await img(u))}return cache.get(u)};
const scr=new T.Mesh(plane(sw,sh,.27),basic({}));scr.position.z=.056;ph.add(scr);const stx=tex(await frame(0));scr.material.map=stx;
const glass=new T.Mesh(plane(sw,sh,.27),new T.MeshStandardMaterial({color:'#fff',metalness:1,roughness:.06,blending:T.AdditiveBlending,transparent:true,depthWrite:false}));glass.position.z=.061;ph.add(glass);
ph.traverse(o=>{if(o.material&&o.material.isMeshStandardMaterial&&o!==glass)EM.push(o.material)});
const shT=(()=>{const c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d');x.filter='blur(22px)';x.fillStyle='#000';x.beginPath();x.roundRect(48,48,160,160,26);x.fill();return tex(c)})();
const phS=new T.Mesh(new T.PlaneGeometry(W*1.62,H*1.55),basic({map:shT,opacity:.4,depthWrite:false}));phS.renderOrder=-5;sc.add(phS);
// launcher
const li=await img('launch.jpg'),LW=841,mkL=(()=>{const c=document.createElement('canvas');c.width=1682;c.height=li.height;return c})(),lx=mkL.getContext('2d');
const lb=document.createElement('canvas');lb.width=1682;lb.height=li.height;{const x=lb.getContext('2d');x.filter='blur(24px)';x.drawImage(li,-30,-30,1742,li.height+60);x.filter='none'}
const hm=await frame(1.5),LG=document.createElement('canvas');LG.width=1152;LG.height=2560;const lgx=LG.getContext('2d'),iM=await img('mark.png'),iW=await img('word.png');
const drawLogo=l=>{const x=lgx,k=io((l-.35)/1.2),b=io((l-1.0)/.8),c=io((l-1.6)/.7);x.fillStyle='#fff';x.fillRect(0,0,1152,2560);const w=780,h=w*414/434,X=186,Y=620;x.save();x.beginPath();x.rect(X,Y,w*k,h);x.clip();x.drawImage(iM,X,Y,w,h);x.restore();const w2=960,h2=w2*170/580,X2=96,Y2=1470,ct=.66;x.save();x.beginPath();x.rect(X2,Y2,w2*b,h2*ct);x.rect(X2+w2*(.5-.5*c),Y2+h2*ct,w2*c,h2*(1-ct));x.clip();x.drawImage(iW,X2,Y2,w2,h2);x.restore();
 const s=(l-3)/1.2;if(s>0&&s<1){const g=x.createLinearGradient(-600+s*2400,600,-250+s*2400,800);g.addColorStop(0,'#fff0');g.addColorStop(.5,'#ffffffa0');g.addColorStop(1,'#fff0');x.fillStyle=g;x.fillRect(0,0,1152,2560)}};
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
const fan=[];for(const [t] of [[10],[30]]){const g=mkCard(await frame(t),[2,2,574,1278],1.7,2,.18);fan.push(g)}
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
const petals=parts(30,petG,['#ffc21a','#ffdf6b','#d81b60','#ff7a00','#fff0c2']),conf=parts(34,conG,['#ffd166','#fff3cf','#e0a030']);
const fall=(ps,t,a,sp)=>ps.forEach((m,i)=>{m.visible=a>0;if(!m.visible)return;const z=lp(-4,4,rnd(i+1)),h=(14-z)*.27+.4;let y=((rnd(i+50)*2*h-t*(sp+rnd(i+9)*.5))%(2*h)+2*h)%(2*h)-h;m.position.set(lp(-1,1,rnd(i+20))*(14-z)*.16+Math.sin(t*1.1+i)*.25,y,z);m.rotation.set(t*(1+rnd(i))+i,t*.8+i*2,t*.6+i);m.material.opacity=a});
// ---------- phone poses  [x,y,s,rx,ry,rz]
const zoomTap=(l,a,b)=>io((l-a)/.8)-0*b;
const side=(sgn)=>(l,d)=>{const z=io((l-.6)/1.2),o=io((l-d+3.2)/2.4);return[sgn*.05,-.56+.14*z-.05*o,.97+.09*z-.06*o,.06,sgn*(.55-.42*io((l-.2)/(d*.8))-.38*o)+Math.sin(l*.7)*.05,-sgn*.02]};
const iy=(.5-620/1870)*sh;
const PO={1:(l)=>{const a=io((l+.2)/5.0);return[lp(.75,0,a),lp(-1.5,-.4,a),lp(2.5,1,a),lp(.32,.05,a),lp(-2.75,-.22,a),lp(.12,0,a)]},
2:(l)=>{const k=io((l-2.0)/1.5);return[0,lp(-.4,-iy*3.1,k),lp(1,3.1,k),lp(.05,0,k),lp(-.22,0,io(l/1.6)),0]},
3:(l)=>{const z=io((l-.25)/1.7);return[0,lp(-iy*3.1,-.42,z),lp(3.1,1,z),lp(0,.05,z),lp(0,.38,io((l-1.0)/3.2)),0]},
4:(l)=>{const f=io((l-4.6)/1);return[0,-.42,lp(1.02,.84,f),.06,lp(lp(.38,-.42,io(l/4.6)),.0,f)+Math.sin(l)*.04,0]},
5:side(1),6:side(-1),7:side(1),8:(l)=>[0,-.42,.95,.09,Math.sin(l*.6)*.34,0],9:(l)=>[0,-.5+.06*Math.sin(l*.9),1+.04*Math.sin(l*.7-1),.05,.34*Math.cos(l*.45),0],10:side(-1),
11:(l)=>[0,.22+.05*Math.sin(l*1.1),lp(.92,1.04,io(l/6)),.03,lp(.42,-.1,io(l/3.6))+Math.sin(l*.8)*.05,0]};
const DIR={4:1,5:-1,6:1,7:-1,8:1,9:-1,10:1,11:-1};
function stime(i,l){switch(i){
case 3:return cl(1.5+Math.max(0,l-1)*.8,0,4.6);
case 4:return l<1.1?4.6:l<1.9?lp(25.2,26.6,io((l-1.1)/.8)):27;
case 5:return l<.9?7.3:cl(7.3+(l-.9)*1.1,0,10);
case 6:return l<.9?11.7:cl(11.7+(l-.9)*1.5,0,14.2);
case 7:return l<.9?16.35:cl(16.35+(l-.9)*1.3,0,18.7);
case 8:return l<.9?20:cl(20+(l-.9)*1.2,0,22.5);
case 9:return l<4.3?27:l<4.9?lp(27.3,28.3,(l-4.3)/.6):lp(31.4,33.4,io((l-4.9)/.6));
case 10:return l<.9?34.9:cl(34.9+(l-.9)*1.3,0,37.5);}return 1}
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
const fx=$('fx').getContext('2d'),rf=document.getElementById('rf').getContext('2d'),glow=document.getElementById('glow');
const streak=(p,y,col,w=1)=>{if(p<=0||p>=1)return;const a=Math.sin(p*Math.PI),x=lp(-300,1380,p);fx.save();fx.globalCompositeOperation='lighter';fx.translate(x,y);for(const [sx,sy,c,o] of [[900*w,5,'255,255,255',.9],[760*w,26,col,.55],[230*w,95,col,.4]]){fx.save();fx.scale(sx,sy);const g=fx.createRadialGradient(0,0,0,0,0,1);g.addColorStop(0,`rgba(${c},${o*a})`);g.addColorStop(.35,`rgba(${c},${o*a*.35})`);g.addColorStop(1,`rgba(${c},0)`);fx.fillStyle=g;fx.fillRect(-1,-1,2,2);fx.restore()}fx.restore()};
window.renderAt=async t=>{
 let i=1;while(i<11&&t>=B[i])i++;const l=t-B[i-1],d=D[i-1];
 sc.children.forEach(o=>{if(o!==ph&&o!==key&&o!==phS)o.visible=false});yf.forEach(m=>m.visible=false);pf.forEach(m=>m.visible=false);dot.visible=ring.visible=false;
 let p=PO[i](l,d),spin=0;const X=.55;let w=0,mix=0;
 if(i>=3&&i<11&&l>d-X){w=io((l-d+X)/(2*X));mix=w;const p2=PO[i+1](l-d,D[i]);p=p.map((a,k)=>lp(a,p2[k],w));spin=w*(DIR[i]||0)*Math.PI*2}
 else if(i>=4&&l<X){w=io((l+X)/(2*X));mix=w-1;const p1=PO[i-1](D[i-2]+l,D[i-2]);p=p.map((a,k)=>lp(p1[k],a,w));spin=(w-1)*(DIR[i-1]||0)*Math.PI*2}
 ph.position.set(p[0],p[1],0);ph.scale.setScalar(p[2]);ph.rotation.set(p[3],p[4]+spin,p[5]);ph.updateMatrixWorld();
 phS.visible=false;const li0=i==1?io(l/2.6):1;EM.forEach(m=>m.envMapIntensity=1.5*li0);glass.material.envMapIntensity=(i==1?lp(.07,.014,io((l-3.4)/1)):.014)*li0;key.intensity=.5*li0;
 // screen
 const LI=()=>{lx.globalAlpha=1;lx.drawImage(lb,0,0)};
 if(i<=2||(i==3&&l<1.1)){LI();const lift=i==1?0:i==2?io((l-2.4)/.8)*.18-.22*Math.sin(cl((l-3.95)/.4)*Math.PI):.18,r=106*(1+lift);
  lx.save();lx.shadowColor='#0008';lx.shadowBlur=60*cl(lift*5);lx.shadowOffsetY=16;lx.beginPath();lx.arc(840,1241,r-3,0,7);lx.fillStyle='#fff';lx.fill();lx.restore();lx.save();lx.beginPath();lx.arc(840,1241,r-3,0,7);lx.clip();lx.drawImage(li,734,1135,212,212,840-r,1241-r,2*r,2*r);
  if(i==2&&l>2.6){const s=(l-2.6)/.9,g=lx.createLinearGradient(840-r+(s*4-2)*r,0,840-r+(s*4-1)*r,80);g.addColorStop(0,'#fff0');g.addColorStop(.5,'#fffb');g.addColorStop(1,'#fff0');lx.fillStyle=g;lx.fillRect(840-r,1241-r,2*r,2*r)}lx.restore();
  lx.save();lx.drawImage(li,680,1385,320,90,680,1385,320,90);lx.restore();
  if(i==3){const o=io(l/1.0),x0=lp(740,0,o),y0=lp(1141,0,o),w0=lp(200,1682,o),h0=lp(200,li.height,o);lx.save();lx.beginPath();lx.roundRect(x0,y0,w0,h0,lp(100,60,o));lx.clip();lx.fillStyle='#fff';lx.fillRect(x0,y0,w0,h0);lx.globalAlpha=cl((l-.12)*4);const hh=w0*2.2222;lx.drawImage(hm,x0,y0,w0,hh);lx.restore()}
  if(i==1){const k=io((l-3.7)/.9);lx.globalAlpha=1-k;lx.fillStyle='#000';lx.fillRect(0,0,1682,li.height);lx.globalAlpha=1}
  if(stx.image!==mkL){stx.dispose();stx.image=mkL}stx.needsUpdate=true}
 else if(i==11){drawLogo(l);if(stx.image!==LG){stx.dispose();stx.image=LG}stx.needsUpdate=true}
 else{const im=await frame(stime(i,l));if(stx.image!==im){stx.dispose();stx.image=im;stx.needsUpdate=true}}
 // taps
 if(i==5)tap(l,.95,155,640);if(i==6)tap(l,.95,425,640);if(i==7)tap(l,.95,155,880);if(i==8)tap(l,.95,425,880);if(i==9)tap(l,4.25,150,740);if(i==10)tap(l,.95,425,740);
 // cards
 if(i==4)C[4].forEach((g,k)=>{const t0=Math.max(q(4,k)+.35,1.95+k*.16),a=l-t0;if(a<0||a>1.6||l>5.4)return;const s=src(g),u=Math.sin(cl(a/1.5)*Math.PI)**.6,sg=k%2?1:-1;const to=pose(s.p.x+sg*.12,s.p.y+.05,1.15,s.s*1.32,p[4]*.4,0);place(g,s,to,u,cl(a*10)*cl((1.6-a)*8))});
 if(i==4)fan.forEach((g,k)=>{const a=l-4.9-k*.18;if(a<0)return;const e=io((l-d+.65)/.5),tg=[pose(-1.2,-.1,.55,.62,.55,.03),pose(1.2,-.62,.75,.62,-.55,-.03)][k];const fr0={p:ph.position.clone().add(new T.Vector3(0,0,k==2?.1:-.4)),q:ph.quaternion.clone(),s:.9};let to=tg;if(e>0)to=mixP(tg,{p:ph.position.clone().add(new T.Vector3(0,0,-.4)),q:tg.q,s:.6},e);place(g,fr0,to,back(a/.8),cl(a*6)*cl((1-e)*2))});
 if([5,6,7,9].includes(i))list(i,l,d);
 if(i==5||(i==6&&l<.3))fall(petals,t,i==5?cl(l*1.2)*cl((d-l)*2.5+.3):1-l/.3,.55);
 if(i==6)fall(conf,t,cl((l-.2)*2)*cl((d-l)*2.5)*.95,.9);
 if(i==8){const n=5,seq=[0,1,2,3,4].map(k=>q(8,k)-.35);let a=0;for(let k=1;k<n;k++)a+=io((l-seq[k])/.6);a+=Math.max(0,io((l-seq[4]-1.6)/5)*5);const inn=back((l-seq[0]+.15)/.8),e=io((l-d+.6)/.45);C[8].forEach((g,k)=>{const th=(k-a)*Math.PI*2/n,fz=Math.cos(th),x=Math.sin(th)*1.62;const to=pose(x,-.72+.1*(1-fz),fz*2.1,lp(.62,1.02,(fz+1)/2),Math.sin(th)*.3);if(l<seq[0]-.15)return;const o=e>0?mixP(to,pose(x*2.5,-.7,2,.3),e):to;place(g,src(g),o,inn,cl(1-e*1.1)*cl((l-seq[0]+.15)*6))})}
 if(i==9)yf.forEach((m,k)=>{const a=l-q(9,4+k)+.1;m.visible=a>0&&a<(k==4?3:1.1);m.material.opacity=cl(a*6)*cl(((k==4?3:1.1)-a)*5)});
 if(i==10){const g=pc,t0=2.7,a=back((l-t0)/.8),e=io((l-d+.6)/.45);if(l>t0){let to=pose(0,-.5+Math.sin(l*1.2)*.03,1.9,1,-.12+.05*Math.sin(l*.8),0);if(e>0)to=mixP(to,pose(0,-3.4,2,.6),e);place(g,src(g),to,a,1-e);pf.forEach((m,k)=>{const b=l-q(10,k)+.1;m.visible=b>0;m.material.opacity=cl(b*6)*(k==3?1:cl((1.0-b)*5))*(1-e);m.visible=m.material.opacity>.01})}}
 // light, decor
 const c0=GL[i],c1=mix>0?GL[i+1]:mix<0?GL[i-1]:c0,cm=c0.map((a,k)=>Math.round(lp(a,c1[k],Math.abs(mix)))),gi=(i==1?io((l-.6)/3)*.75:i==11?1:.85)*(1+.06*Math.sin(t*1.2)),cs=cm.join(',');
 glow.style.background=`radial-gradient(640px 860px at ${540+Math.sin(t*.5)*50}px 940px,rgba(${cs},${.98*gi}),rgba(${cs},${.42*gi}) 50%,transparent 100%),linear-gradient(transparent 82%,rgba(${cs},${.4*gi}))`;
 for(let k=1;k<=11;k++){const ll=t-B[k-1],dd=D[k-1],o=svg[k]?cl((ll+.1)*2)*cl((dd-ll)*2.5):0;bg[k].style.display=o>0?'block':'none';bg[k].style.opacity=o}
 if(i==6)bg[6].querySelectorAll('g[data-k]').forEach((g,n)=>{const o=cl((l-(n==0?.3:q(6,n)-.4))*3)*(.86+.14*Math.sin(t*3+n));g.querySelectorAll('.glow').forEach(e=>e.style.opacity=o);g.querySelectorAll('.bulb').forEach(e=>e.setAttribute('fill',o>.3?'#fff3c4':'#4a2a35'))});
 if(i==9)bg[9].querySelectorAll('.br').forEach((c,n)=>c.setAttribute('r',(260+n*150)*(1+.07*Math.sin(t*1.3-n*.5))));
 if(i==10){bg[10].querySelectorAll('.bd').forEach((g,n)=>[...g.children].forEach((c,m)=>c.setAttribute('stroke-dashoffset',1-io((l-.3-n*.16-m*.05)/1.1))));$('pin').setAttribute('transform',`translate(940 ${lp(-200,660,back((l-.7)/.7))}) scale(.8)`)}
 // heads
 for(const k in HEAD){const e=$('h'+k),ll=t-B[k-1],dd=D[k-1];const on=ll>-.1&&ll<dd;e.style.display=on?'block':'none';if(!on)continue;const sO=k==2?2.0:dd-.55;[...e.querySelectorAll('i')].forEach((s,n)=>s.style.transform=`translateY(${(1-out((ll-(k==3?1.3:.3)-n*.09)/.6))*115-io((ll-sO-n*.03)/.4)*115}%)`)}
 // captions
 for(const k in SI){const e=$('si'+k),ll=t-B[k-1],dd=D[k-1],on=ll>.1&&ll<dd-.15;e.style.display=on?'block':'none';if(on){e.firstChild.setAttribute('stroke-dashoffset',1-io((ll-.2)/1.1));e.style.opacity=cl((dd-.2-ll)*4);e.style.transform=`scale(${1+.05*Math.sin(ll*2.2)})`}}$('cap').style.background=[5,6,7,8,9,10].includes(i)?'linear-gradient(transparent,#04050bf0 58%,#04050b)':'none';$('cap').style.height=i==10?'400px':'520px';$('cap').style.opacity=cl((l-.5)*3)*cl((d-.45-l)*4);
 for(const k in nmEl){nmEl[k].forEach((e,n)=>{if(k!=i){e.style.display='none';return}const L=nmEl[k].length,last=n==L-1;const st=last?(k==9?q(9,4)-.5:k==10?q(10,3)-.1:q(k,n-1)+1.7):q(k,n)-.15,en=last?d-.5:n==L-2?(k==9?4.3:k==10?q(10,3)-.15:q(k,n)+1.65):q(k,n+1)-.2;const a=out((l-st)/.4),b=io((l-en)/.18);e.style.display=l>st&&b<1?'block':'none';e.style.opacity=a*(1-b);e.style.transform=`translateY(${(1-a)*50-b*30}px)`})}
 // icons (home improvement)
 [...$('ic').children].forEach((e,n)=>{const st=i==7?q(7,n)-.1:99,en=i==7?(n<3?q(7,n+1)-.25:q(7,3)+1.2):0;const on=l>st&&l<en+.25;e.style.display=on?'block':'none';if(!on)return;e.style.left='435px';e.style.top='1450px';e.style.opacity=cl((en+.25-l)*5);e.firstChild.setAttribute('stroke-dashoffset',1-io((l-st)/.6));e.style.filter='drop-shadow(0 6px 14px #0009)'});
 // fx
 fx.clearRect(0,0,1080,1920);const cs2=cs;
 for(let n=0;n<46;n++){const z=rnd(n+3),x=((rnd(n)*1180+t*(6+z*16))%1180)-50,y=1970-((rnd(n+80)*2020+t*(10+z*26))%2020),o=(.12+.3*z)*(.6+.4*Math.sin(t*1.5+n))*(i==1?io(l/2):1);fx.globalAlpha=Math.max(0,o);fx.fillStyle=n%3?'#fff':`rgb(${cs})`;fx.beginPath();fx.arc(x,y,1.2+z*2.6,0,7);fx.fill()}fx.globalAlpha=1;
 if(i==1){streak((l-.5)/1.9,620,'255,150,70',1);streak((l-1.9)/2,1240,'130,90,255',1.1);streak((l-3.4)/1.3,960,'120,150,255',1.4)}
 if(i==2){if(l>3.3&&l<4.25){const k=io((l-3.3)/.65);fx.globalAlpha=cl((l-3.3)*4)*cl((4.25-l)*6)*.55;fx.fillStyle='#fff';fx.beginPath();fx.arc(540,960,lp(170,96,k),0,7);fx.fill()}}
 const ta=i==2?l-4.05:i==3?l+.95:-1;if(ta>0&&ta<1.4)[['#ff8a00',0],['#e0357a',.12],['#8a4dff',.24]].forEach(([c,o])=>{const b=ta-o;if(b<0||b>1.1)return;fx.globalAlpha=1-b/1.1;fx.strokeStyle=c;fx.lineWidth=lp(30,5,b/1.1);fx.beginPath();fx.arc(540,960,150+out(b/1.1)*620,0,7);fx.stroke()});fx.globalAlpha=1;
 if(i==3&&l<2.1){const a=cl(l*3)*cl((2.1-l)*1.3);fx.save();fx.globalCompositeOperation='lighter';fx.translate(540,960);for(let n=0;n<120;n++){const th=n*2.399,s=(rnd(n)+l*(.55+rnd(n+5)*.5))%1,r0=300+s*s*900,L=60+s*330;const c=['255,150,60','255,255,255','150,90,255','235,60,130'][n%4];fx.save();fx.rotate(th);const g=fx.createLinearGradient(r0,0,r0+L,0);g.addColorStop(0,`rgba(${c},0)`);g.addColorStop(1,`rgba(${c},${a*.75*cl(s*3)})`);fx.fillStyle=g;fx.fillRect(r0,-1.5-s*1.5,L,3+s*3);fx.restore()}fx.restore()}
 if(i>=4){const cc=GL[i].join(',');if(l<.6)streak((l+.6)/1.2,900+((i*137)%300)-150,cc,1.3);if(i<11&&l>d-.6)streak((l-d+.6)/1.2,900+(((i+1)*137)%300)-150,GL[i+1].join(','),1.3)}
 if(i==11){streak((l-2.6)/2.2,1640,'130,90,255',1.3);if(l>.3&&l<3)for(let n=0;n<60;n++){const a=(l-.3)/2.7,th=n*2.399,r2=330+out(a)*(200+rnd(n)*520);fx.globalAlpha=(1-a)*.9*cl(a*8);fx.fillStyle=['#ff8a00','#ffc21a','#e0357a','#8a4dff'][n%4];fx.beginPath();fx.arc(540+Math.cos(th)*r2,900+Math.sin(th)*r2*1.3,1.5+rnd(n+3)*4,0,7);fx.fill()}fx.globalAlpha=1}
 const ct=$('cta');ct.style.display=i==11&&l>2.9?'block':'none';if(i==11){ct.style.transform=`translateY(${(1-out((l-2.9)/.7))*60}px)`;ct.style.opacity=cl((l-2.9)*3);$('sw').style.left=lp(-200,900,cl((l-4.4)/1))+'px'}
 $('blk').style.opacity=i==1?1-cl(l/1.1):i==11?cl((l-d+.45)/.42):0;
 for(const m of [...petals,...conf])if(m.visible)m.material.opacity*=.85;
 R.render(sc,cam);rf.clearRect(0,0,540,960);if(i==1||i==4||(i==3&&l>1.2)){const f=880;rf.save();rf.globalAlpha=.3*(i==3?cl((l-1.2)*2):i==4?cl((d-l)*2):io((l-1.5)/2));rf.filter='blur(3px)';rf.translate(0,2*f);rf.scale(1,-1);rf.drawImage($('c'),0,0,540,960);rf.restore();rf.globalCompositeOperation='destination-out';const g=rf.createLinearGradient(0,f,0,960);g.addColorStop(0,'#0000');g.addColorStop(1,'#000');rf.fillStyle='#000';rf.fillRect(0,0,540,f);rf.fillStyle=g;rf.fillRect(0,f,540,960-f);rf.globalCompositeOperation='source-over'}return 1};
await document.fonts.load('800 40px G');await document.fonts.load('700 40px G');await Promise.all([img('mark.png'),img('word.png')]);window.ready=1;
