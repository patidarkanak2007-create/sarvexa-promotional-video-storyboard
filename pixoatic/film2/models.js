// 3D objects (three.js, software rendered): the PO cube, a laptop, an engine, a rocket, an aeroplane
import * as THREE from './lib/three.module.js';import {RoundedBoxGeometry as RB} from './lib/RoundedBoxGeometry.js';
const R=new THREE.WebGLRenderer({canvas:document.getElementById('gl'),antialias:true,alpha:true,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(1920,1080,false);
const W=new THREE.Scene,cam=new THREE.PerspectiveCamera(30,16/9,1,100);cam.position.z=20;
W.add(new THREE.HemisphereLight(0xffffff,0xb8a6d8,2.3));const sun=new THREE.DirectionalLight(0xffffff,2.4);sun.position.set(-5,8,9);W.add(sun);const rim=new THREE.DirectionalLight(0xffc7a0,1.2);rim.position.set(8,-2,4);W.add(rim);
const U=100.78,X=x=>(x-960)/U,Y=y=>(540-y)/U,mats={},M=(c,o={})=>mats[c+JSON.stringify(o)]??=new THREE.MeshStandardMaterial({color:c,roughness:.55,metalness:.05,...o});
const add=(g,geo,c,x=0,y=0,z=0,o={})=>{const m=new THREE.Mesh(geo,typeof c=='string'?M(c,o):c);m.position.set(x,y,z);g.add(m);return m};
const G=(p=W)=>{const g=new THREE.Group;p.add(g);return g},cyl=(a,b,h,n=48)=>new THREE.CylinderGeometry(a,b,h,n),box=(x,y,z,r=.1)=>new RB(x,y,z,5,r);
function bear(){const g=G(),c=document.createElement('canvas');c.width=c.height=512;const k=c.getContext('2d');
 k.fillStyle='#151017';for(const s of[-1,1]){k.save();k.translate(256+s*140,205);k.rotate(s*.18);k.beginPath();k.ellipse(0,0,92,122,0,0,7);k.fill();k.restore()}
 k.strokeStyle='#fff';k.lineWidth=19;k.lineCap='round';for(const s of[-1,1]){k.beginPath();k.arc(256+s*134,228,38,Math.PI*1.12,Math.PI*1.88);k.stroke()}
 k.fillStyle='#151017';k.beginPath();k.ellipse(256,300,38,25,0,0,7);k.fill();k.strokeStyle='#151017';k.lineWidth=14;k.beginPath();k.moveTo(256,315);k.lineTo(256,345);k.stroke();for(const s of[-1,1]){k.beginPath();k.arc(256+s*36,345,36,s>0?0.1:0,s>0?Math.PI:Math.PI-.1);k.stroke()}
 const tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;tx.anisotropy=8;
 add(g,box(2.1,1.9,2,.24),'#ffffff');add(g,new THREE.PlaneGeometry(1.9,1.8),new THREE.MeshStandardMaterial({map:tx,transparent:true,roughness:.6}),0,-.02,1.006);
 for(const s of[-1,1]){add(g,box(.05,1.05,1.15,.02),'#1b151e',s*1.04,.16,.1);const e=add(g,cyl(.47,.47,.34),'#1b151e',s*.82,1.13,-.25);e.rotation.x=Math.PI/2;const d=add(g,new THREE.SphereGeometry(.47,32,20),'#1b151e',s*.82,1.13,-.08);d.scale.z=.3}
 return g}
const PO=bear();
const lap=G();{add(lap,box(4.6,.16,3,.07),'#fff6e6');add(lap,box(3.9,.04,1.3,.02),'#2a1240',0,.09,-.35);add(lap,box(1.2,.04,.7,.02),'#e9dcff',0,.09,.95);const l=G(lap);l.position.set(0,.05,-1.45);l.rotation.x=-.22;add(l,box(4.6,3,.16,.07),'#fff6e6',0,1.5,0);add(l,box(4.25,2.65,.04,.02),'#2a1240',0,1.5,.09)}
// each model: parts=[mesh group, explode direction, label]
function part(g,d,name){const p=G(g);p.d=new THREE.Vector3(...d);p.name3=name;g.parts.push(p);return p}
const eng=G();eng.parts=[];{const b=part(eng,[0,0,0],'Block');
 for(const s of[-1,1]){const k=G(b);k.rotation.z=-s*.6;add(k,box(1,1.35,3.1,.1),'#ff6a2b',0,.95,0)}add(b,box(1.6,.9,3.2,.14),'#ff6a2b',0,0,0);
 const sh=part(eng,[0,-1.5,0],'Crankshaft');eng.crank=G(sh);const ax=add(eng.crank,cyl(.16,.16,4.2),'#d9d3e4',0,0,0,{metalness:.5,roughness:.3});ax.rotation.x=Math.PI/2;for(let i=0;i<6;i++){const w=add(eng.crank,box(.34,.8,.16,.05),'#8f7bb8',Math.cos(i*2.09)*.18,Math.sin(i*2.09)*.18,-1.25+i*.5);w.rotation.z=i*2.09}const fl=add(sh,cyl(.75,.75,.2,60),'#cbb5ff',0,0,2.05);fl.rotation.x=Math.PI/2;
 const pi=part(eng,[0,1.25,0],'Pistons');eng.pis=[];for(const s of[-1,1])for(let i=0;i<3;i++){const k=G(pi);k.rotation.z=-s*.6;const p=G(k);add(p,cyl(.33,.33,.42),'#f4effa',0,0,-1+i,{metalness:.4,roughness:.3});add(p,cyl(.335,.335,.05),'#2a1240',0,.1,-1+i);add(p,box(.13,.8,.13,.04),'#d4f24a',0,-.55,-1+i);p.ph=i*2.09+s;eng.pis.push(p)}
 const co=part(eng,[0,2.6,0],'Heads');for(const s of[-1,1]){const k=G(co);k.rotation.z=-s*.6;add(k,box(1.15,.36,3.25,.12),'#2a1240',0,1.85,0);for(let i=0;i<3;i++)add(k,cyl(.11,.11,.3),'#ffa3cf',0,2.12,-1+i)}add(co,box(.95,.55,2.7,.16),'#9ee7d0',0,1.75,0)}
const roc=G();roc.parts=[];{const o='#fff6e6';const n=part(roc,[0,1.5,0],'Payload');add(n,new THREE.LatheGeometry([[0,1.7],[.16,1.55],[.38,1.1],[.55,.5],[.6,0]].map(p=>new THREE.Vector2(...p)),48),'#ff6a2b',0,2.3,0,{side:2});add(n,new THREE.SphereGeometry(.2,24,16),'#9ee7d0',0,2.75,.42);
 const a=part(roc,[0,.55,0],'Oxygen tank');add(a,cyl(.6,.6,1.5),o,0,1.5,0);add(a,cyl(.61,.61,.16),'#cbb5ff',0,2.05,0);
 const f=part(roc,[0,-.45,0],'Fuel tank');add(f,cyl(.6,.6,2),o,0,-.35,0);add(f,cyl(.61,.61,.5),'#ffa3cf',0,.1,0);
 const e=part(roc,[0,-1.4,0],'Engine');add(e,cyl(.6,.5,.5),'#2a1240',0,-1.6,0);add(e,new THREE.CylinderGeometry(.22,.52,.75,40,1,true),'#8f7bb8',0,-2.2,0,{side:2,metalness:.4});for(let i=0;i<4;i++){const q=G(e);q.rotation.y=i*Math.PI/2+.5;const s=new THREE.Shape;s.moveTo(0,0);s.lineTo(.85,-.85);s.lineTo(.85,-1.25);s.lineTo(0,-.9);const m=add(q,new THREE.ExtrudeGeometry(s,{depth:.08,bevelSize:.02,bevelThickness:.02}),'#ff6a2b',.5,-1.1,-.04)}
 roc.fl=add(e,new THREE.ConeGeometry(.38,1.7,32),new THREE.MeshBasicMaterial({color:'#d4f24a'}),0,-3.4,0);roc.fl.rotation.x=Math.PI}
const pla=G();pla.parts=[];{const o='#fff6e6',f=part(pla,[0,0,0],'Cabin');const b=add(f,new THREE.CapsuleGeometry(.55,4.6,16,40),o);b.rotation.z=Math.PI/2;for(let i=0;i<13;i++)for(const s of[-1,1])add(f,box(.13,.17,.04,.02),'#2a1240',-1.9+i*.32,.14,s*.53);add(f,box(.3,.16,.7,.05),'#2a1240',-2.52,.24,0);
 const w=part(pla,[0,-1,0],'Wings');for(const s of[-1,1]){const h=new THREE.Shape;h.moveTo(-.7,0);h.lineTo(.6,0);h.lineTo(1.35,2.9);h.lineTo(.85,2.9);h.closePath();const m=add(w,new THREE.ExtrudeGeometry(h,{depth:.1,bevelSize:.03,bevelThickness:.03}),'#ff6a2b',0,-.2,s*.4);m.rotation.x=s*Math.PI/2}
 const e=part(pla,[0,-2,0],'Engines');for(const s of[-1,1]){const c=add(e,cyl(.27,.23,.85),'#cbb5ff',.15,-.52,s*1.45);c.rotation.z=Math.PI/2;const r=add(e,cyl(.28,.28,.1),'#2a1240',-.28,-.52,s*1.45);r.rotation.z=Math.PI/2}
 const q=part(pla,[.4,1.1,0],'Tail');const h=new THREE.Shape;h.moveTo(0,0);h.lineTo(1,0);h.lineTo(1.35,1.35);h.lineTo(.85,1.35);h.closePath();add(q,new THREE.ExtrudeGeometry(h,{depth:.1,bevelSize:.02,bevelThickness:.02}),'#ff6a2b',1.7,.35,-.05);for(const s of[-1,1]){const h=new THREE.Shape;h.moveTo(0,0);h.lineTo(.7,0);h.lineTo(1,1.15);h.lineTo(.6,1.15);h.closePath();const m=add(q,new THREE.ExtrudeGeometry(h,{depth:.07,bevelSize:.02,bevelThickness:.02}),'#ffa3cf',2,.2,s*.2);m.rotation.x=s*Math.PI/2}}
const ALL=[PO,lap,eng,roc,pla],v=new THREE.Vector3;
const boom=(m,k)=>m.parts.forEach(p=>p.position.copy(p.d).multiplyScalar(k));
const put=(m,x,y,s,rx=0,ry=0,rz=0)=>{m.visible=s>.001;m.position.set(X(x),Y(y),0);m.scale.setScalar(Math.max(s,.001));m.rotation.set(rx,ry,rz)};
window.scr=(p)=>{p.getWorldPosition(v);v.project(cam);return[960+v.x*960,540-v.y*540]};
window.M3={PO,lap,eng,roc,pla,put,boom};
window.gl3=(t,c)=>{const f=D3[c],e=R.domElement,d=f?'block':'none';if(e.style.display!=d)e.style.display=d;if(!f)return;ALL.forEach(m=>m.visible=false);f(t,M3);R.render(W,cam);D3L[c]&&D3L[c](t,M3)};
window.gl3ready=1;const s=document.createElement('script');s.src='boot.js';document.body.append(s);
