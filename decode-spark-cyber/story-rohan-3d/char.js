import * as X from 'three';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
export const V=(x,y,z)=>new X.Vector3(x,y,z),C=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),L=(a,b,k)=>a+(b-a)*k;
export const M=(c,o={})=>new X.MeshStandardMaterial({color:c,roughness:.62,metalness:0,...o});
export const mesh=(g,m,p,x=0,y=0,z=0)=>{const e=new X.Mesh(g,m);e.position.set(x,y,z);e.castShadow=e.receiveShadow=true;p&&p.add(e);return e};
export const box=(w,h,d,m,p,x,y,z,r=.04)=>mesh(new RoundedBoxGeometry(w,h,d,4,Math.min(r,w/2.01,h/2.01,d/2.01)),m,p,x,y,z);
const sph=(r,m,p,x,y,z,sx=1,sy=1,sz=1)=>{const e=mesh(new X.SphereGeometry(r,28,22),m,p,x,y,z);e.scale.set(sx,sy,sz);return e};
const cap=(r,l,m,p)=>mesh(new X.CapsuleGeometry(r,l,8,18),m,p);
// head surface: egg with cheeks and a chin
const HX=.5,HY=.58,HZ=.5;const jaw=y=>y<0?1-.24*(-y)**1.7:1-.05*y*y;
const faceZ=(x,y)=>{const v=y/HY,j=jaw(v),u=x/(HX*j);return HZ*Math.sqrt(Math.max(.02,1-u*u-v*v))*(v<0?1-.06*v*v:1)};
export function person(o){const root=new X.Group(),skin=M(o.skin,{roughness:.55}),top=M(o.top,{roughness:.85}),top2=M(o.top2||o.top,{roughness:.85}),hair=M(o.hair||0x1a1311,{roughness:.68}),pant=M(o.pant||0x1c2a44,{roughness:.9});
 const body=new X.Group();root.add(body);
 // torso
 const prof=[[0,0],[.33,0],[.37,.08],[.385,.3],[.41,.62],[.4,.8],[.31,.93],[.16,1.0],[.13,1.03],[0,1.03]].map(p=>new X.Vector2(...p));const tr=mesh(new X.LatheGeometry(new X.SplineCurve(prof.slice(1,9)).getPoints(40).map(p=>new X.Vector2(Math.max(0,p.x),p.y)),40),top,body);tr.scale.z=.74;tr.material.side=X.DoubleSide;
 mesh(new X.CylinderGeometry(.125,.15,.3,20),skin,body,0,1.06,0);
 if(o.hood){const h=mesh(new X.TorusGeometry(.225,.092,14,30),top2,body,0,1.0,-.03);h.rotation.x=1.32;h.scale.set(1.12,1,1);for(const s of[-1,1]){const c=cap(.013,.2,M(0xf4f7fb),body);c.position.set(.085*s,.8,.3);c.rotation.z=.05*s;c.rotation.x=-.12}box(.4,.2,.05,top2,body,0,.22,.275,.025)}
 if(o.blazer){for(const s of[-1,1]){const c=box(.13,.5,.03,top2,body,.13*s,.74,.262,.014);c.rotation.z=.34*s;c.rotation.x=-.16}const sh=mesh(new X.ConeGeometry(.15,.42,3),M(0xf6f8fb),body,0,.79,.225);sh.rotation.set(Math.PI-.16,Math.PI/3,0);sh.scale.z=.35;for(let i=0;i<2;i++)sph(.018,M(0xdfe9f5),body,.0,.42-i*.14,.292)}
 // head
 const head=new X.Group();head.position.set(0,1.64,.02);body.add(head);const hg=new X.SphereGeometry(1,48,40),q=hg.attributes.position;for(let i=0;i<q.count;i++){const y=q.getY(i),j=jaw(y);q.setXYZ(i,q.getX(i)*HX*j,y*HY,q.getZ(i)*HZ*(q.getZ(i)<0?1.02:(y<0?1-.06*y*y:1)))}hg.computeVertexNormals();mesh(hg,skin,head);
 for(const s of[-1,1]){const e=sph(.115,skin,head,.49*s,-.03,-.02,.5,1,.8);sph(.06,M(o.skin2),head,.525*s,-.03,.02,.5,1,.8)}
 sph(.056,skin,head,0,-.1,faceZ(0,-.1)+.012,1.05,.8,.9);sph(.04,skin,head,0,-.055,faceZ(0,-.055)+.004,.8,1.5,.8);
 for(const s of[-1,1]){const k=sph(.095,new X.MeshStandardMaterial({color:o.blush||0xc9663f,transparent:true,opacity:.13,roughness:.8}),head,.265*s,-.15,faceZ(.265,-.15)-.028,1,.7,.42);k.castShadow=false}
 // eyes
 const eyes=[];for(const s of[-1,1]){const g=new X.Group();g.position.set(.182*s,.045,faceZ(.182,.045)-.052);g.rotation.y=.2*s;g.scale.set(1,1.18,.78);head.add(g);const w=sph(.122,M(0xffffff,{roughness:.2}),g,0,0,0);const ir=new X.Group();g.add(ir);const i1=mesh(new X.SphereGeometry(.0665,24,18),M(o.iris||0x3a2012,{roughness:.15}),ir,0,0,.079);i1.scale.z=.72;const i2=mesh(new X.SphereGeometry(.036,18,14),M(0x050303,{roughness:.1}),ir,0,0,.108);i2.scale.z=.6;const hl=mesh(new X.SphereGeometry(.0155,10,8),new X.MeshBasicMaterial({color:0xffffff}),ir,.027,.03,.128);[i1,i2,hl].forEach(m=>m.castShadow=false);const lid=mesh(new X.SphereGeometry(.1295,28,14,0,6.2832,0,1.5708),new X.MeshStandardMaterial({color:o.skin2,roughness:.55,side:2}),g);const lo=mesh(new X.SphereGeometry(.128,28,14,0,6.2832,0,1.5708),new X.MeshStandardMaterial({color:o.skin2,roughness:.55,side:2}),g);if(o.lash){const l=mesh(new X.TorusGeometry(.13,.011,8,24,Math.PI),M(0x140c0a),lid);l.rotation.x=Math.PI/2}
  const br=mesh(new X.CapsuleGeometry(o.browR||.029,.15,6,12),hair,head);eyes.push({g,ir,lid,lo,br,s})}
 // mouth: rebuilt each frame on the face surface
 const N=22,mk=(c)=>{const g=new X.BufferGeometry();g.setAttribute('position',new X.BufferAttribute(new Float32Array((N+1)*2*3),3));const ix=[];for(let i=0;i<N;i++){const a=i*2;ix.push(a,a+1,a+2,a+1,a+3,a+2)}g.setIndex(ix);const m=new X.Mesh(g,new X.MeshBasicMaterial({color:c,side:2}));m.frustumCulled=false;head.add(m);return m},mo=mk(0x4a0f12),te=mk(0xffffff),lp=mk(o.lip||0x8a4634);
 const strip=(m,f0,f1,z)=>{const a=m.geometry.attributes.position;for(let i=0;i<=N;i++){const k=i/N*2-1,[x0,y0]=f0(k),[x1,y1]=f1(k);a.setXYZ(i*2,x0,y0,faceZ(x0,y0)+z);a.setXYZ(i*2+1,x1,y1,faceZ(x1,y1)+z)}a.needsUpdate=true};
 // hair
 const HG=new X.Group();head.add(HG);
 {const cg=new X.SphereGeometry(1,44,30,0,6.2832,0,1.66),p=cg.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),n=1;p.setXYZ(i,x*.545*n,y*.635*n,z*.55*n)}cg.computeVertexNormals();const c=mesh(cg,hair,HG,0,.045,-.055);c.rotation.x=o.long?-.88:-.9;c.material.side=2}
 if(o.long){sph(.5,hair,HG,0,-.12,-.17,1.12,1.32,.78);for(const s of[-1,1]){sph(.17,hair,HG,.45*s,-.3,-.09,.75,2.5,.95);const f=sph(.2,hair,HG,.25*s,.41,.22,1.3,.6,.9);f.rotation.z=-.62*s;const g=sph(.13,hair,HG,.43*s,.17,.12,.6,1.7,.9);g.rotation.z=.12*s}}
 else{const T=[[-.3,.44,.2,.17],[-.17,.52,.27,.17],[-.02,.57,.3,.18],[.13,.59,.28,.19],[.27,.54,.22,.18],[-.4,.33,.08,.15],[.41,.36,.08,.16],[0,.63,.08,.22],[-.2,.58,.04,.2],[.22,.61,.04,.21],[-.09,.5,.36,.11],[.07,.54,.37,.12],[.2,.52,.34,.11]];for(const[x,y,z,r]of T){const e=sph(r,hair,HG,x,y,z,1.05,.72,1);e.rotation.z=-x*.9+.25}for(const s of[-1,1])box(.05,.24,.13,hair,HG,.482*s,.06,.03,.024)}
 if(o.beard){const g=new X.SphereGeometry(1,40,24,0,Math.PI,1.72,1.4),p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),j=jaw(y);p.setXYZ(i,x*HX*j*1.012,y*HY*1.012,z*HZ*1.012)}}
 if(o.glasses){const gm=M(o.glasses,{roughness:.25,metalness:.3});for(const s of[-1,1]){const r=mesh(new X.TorusGeometry(.163,.0155,10,36),gm,head,.19*s,.035,.515);r.rotation.y=.17*s;const a=cap(.012,.42,gm,head);a.rotation.x=Math.PI/2;a.position.set(.41*s,.05,.25);a.rotation.z=.2*s}const b=cap(.013,.05,gm,head);b.rotation.z=Math.PI/2;b.position.set(0,.05,.54)}
 if(o.ear)for(const s of[-1,1])sph(.026,M(0xffc46b,{metalness:.6,roughness:.25}),head,.52*s,-.16,.0);
 // arms and hands
 const A=.5,B=.47,arms=[-1,1].map(s=>{const u=cap(.118,A-.06,top,body),f=cap(.102,B-.12,top,body),cu=mesh(new X.TorusGeometry(.092,.03,10,22),top2,body),h=new X.Group();body.add(h);sph(.105,skin,h,0,.07,0,.92,1.08,.62);for(let i=0;i<4;i++){const c=cap(.0315,.085,skin,h);c.position.set((i-1.5)*.05,.19-(Math.abs(i-1.4)*.012),.012);c.rotation.z=-(i-1.5)*.07;h['f'+i]=c}const th=cap(.034,.07,skin,h);th.position.set(-.1*s,.09,.03);th.rotation.z=.75*s;h.th=th;sph(.128,top,body,.36*s,.86,0);return{s,u,f,cu,h}});
 // legs
 const legs=[-1,1].map(s=>{const g=new X.Group();g.position.set(.17*s,.05,0);body.add(g);const a=cap(.145,.36,pant,g);a.position.y=-.24;const k=new X.Group();k.position.y=-.47;g.add(k);const b=cap(.122,.34,pant,k);b.position.y=-.2;box(.23,.15,.42,M(0xf3f6fa,{roughness:.6}),k,0,-.47,.07,.07);return{g,k}});
 const up=V(0,1,0),place=(m,a,b)=>{m.position.copy(a).add(b).multiplyScalar(.5);m.quaternion.setFromUnitVectors(up,b.clone().sub(a).normalize())};
 function pose(p){p={t:0,x:0,y:0,z:0,ry:0,lean:0,tilt:0,hx:0,hy:0,hz:0,gx:0,gy:0,lid:0,brow:0,bt:0,open:0,smile:0,mw:1,l:[-.42,.2,.5],r:[.42,.2,.5],lr:[0,0,0],rr:[0,0,0],fl:.15,fr:.15,walk:null,sit:0,seed:0,...p};
  root.position.set(p.x,p.y,p.z);root.rotation.y=p.ry;body.rotation.set(p.lean,0,p.tilt);const br=Math.sin(p.t*2.1+p.seed)*.008;tr.scale.set(1+br,1,.74+br*1.4);
  head.rotation.set(p.hx+Math.sin(p.t*1.3+p.seed)*.012,p.hy+Math.sin(p.t*.9+p.seed*2)*.018,p.hz);head.position.y=1.64+br*.8;
  const c=(p.t+p.seed*.7)%2.9,bl=c<.16?Math.sin(c/.16*Math.PI):0,lid=C(Math.max(p.lid,bl),-1,1);
  for(const e of eyes){e.ir.rotation.set(-p.gy*.5,p.gx*.6-.2*e.s*.6,0);e.lid.rotation.x=lid>=0?L(-.86,.98,lid):L(-.86,-1.35,-lid);e.lo.rotation.x=Math.PI+L(.72,.35,C(lid))+(lid<0?.35*-lid:0)-C(p.smile)*.28;const by=.245+p.brow*.07,bx=.19;e.br.position.set(bx*e.s,by,faceZ(bx,by)+.012);e.br.rotation.set(0,.32*e.s,Math.PI/2+(p.bt*.42-.06)*e.s*-1+(p.b1&&e.s==p.b1?.0:0));if(p.b1&&e.s==p.b1){e.br.position.y+=.07}}
  const w=.158*p.mw*(1+.18*C(p.smile)-.28*C(p.open)*(p.smile>.3?0:1)),y0=-.3,sm=p.smile*.062,op=.011+p.open*.135,ue=k=>[k*w,y0+sm*(k*k-.35)*1.5+.012*(1-k*k)+p.open*.02*(1-k*k)],lo=k=>{const[x,y]=ue(k);return[x*.985,y-op*Math.sqrt(Math.max(0,1-k*k*.985))*(1+.25*C(p.smile))]};
  const out=(f,d)=>k=>{const[x,y]=f(k);return[x*(1+.07),y+d*Math.sqrt(1-k*k*.9)]};strip(lp,out(ue,.02),out(lo,-.022),.008);strip(mo,ue,lo,.013);te.visible=p.open>.16;if(te.visible)strip(te,k=>{const[x,y]=ue(k);return[x*.86,y-.004]},k=>{const[x,y]=ue(k),[,l]=lo(k);return[x*.86,Math.max(l+.004,y-.034)]},.017);
  arms.forEach((a,i)=>{const S=V(.36*a.s,.86,.0),H=V(...(i?p.r:p.l)),d=H.clone().sub(S);let D=d.length();const mx=A+B-.004;if(D>mx){d.multiplyScalar(mx/D);H.copy(S).add(d);D=mx}const n=d.clone().normalize(),x=(A*A-B*B+D*D)/(2*D),h=Math.sqrt(Math.max(0,A*A-x*x)),P=V(...(i?(p.pr||[.75,-1,-.25]):(p.pl||[-.75,-1,-.25])));P.addScaledVector(n,-P.dot(n)).normalize();const E=S.clone().addScaledVector(n,x).addScaledVector(P,h);place(a.u,S,E);const ha=H.clone().sub(E).normalize(),W=H.clone().addScaledVector(ha,-.03);place(a.f,E,W);a.cu.position.copy(H).addScaledVector(ha,-.02);a.cu.quaternion.setFromUnitVectors(V(0,0,1),ha);a.h.position.copy(H);a.h.quaternion.setFromUnitVectors(up,ha);const r=i?p.rr:p.lr;a.h.rotateX(r[0]);a.h.rotateY(r[1]);a.h.rotateZ(r[2]);const cu=i?p.fr:p.fl;for(let q=0;q<4;q++){const pt=(i?p.point:0)&&q==(1);const c=pt?0:cu;a.h['f'+q].rotation.x=c*1.7;a.h['f'+q].position.y=.19-c*.07;a.h['f'+q].position.z=.012+c*.055}});
  legs.forEach((l,i)=>{const s=i?1:-1;if(p.walk!=null){const w=p.walk+(i?0:Math.PI);l.g.rotation.x=-Math.sin(w)*.6;l.k.rotation.x=Math.max(0,Math.sin(w+1.9))*.95}else if(p.sit){l.g.rotation.x=-1.5;l.k.rotation.x=1.5}else{l.g.rotation.x=p.leg?-p.leg*.6:0;l.k.rotation.x=p.leg?p.leg*1.2:0}})}
 return{root,head,body,pose}}
