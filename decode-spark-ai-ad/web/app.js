const $=s=>document.getElementById(s),C=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),P=(t,a,d)=>C((t-a)/d),
out=x=>1-Math.pow(1-x,4),io=x=>x<.5?8*x**4:1-Math.pow(-2*x+2,4)/2,back=x=>x<=0?0:1+2.2*Math.pow(x-1,3)+1.2*Math.pow(x-1,2),L=(a,b,p)=>a+(b-a)*p;
const rnd=s=>{let a=s;return()=>{a=(a*16807)%2147483647;return a/2147483647}};
const css=(e,o)=>Object.assign(e.style,o),N='#00154A',O='#FF7300';
const {S,cap,w3}=CFG;
/* ---------- media ---------- */
const imgs={},load=u=>imgs[u]||(imgs[u]=new Promise((r,j)=>{const i=new Image;i.onload=()=>i.decode().then(()=>r(i));i.onerror=()=>j(u);i.src=u}));
const vf=(n,t,max,f=30)=>`v/${n}/${String(C(Math.floor(t*f)+1,1,max)).padStart(4,'0')}.jpg`;
/* ---------- GL ---------- */
const gl=$('gl').getContext('webgl',{preserveDrawingBuffer:true,antialias:false});
const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,35713))throw gl.getShaderInfoLog(o);return o};
const pr=gl.createProgram();gl.attachShader(pr,sh(35633,'attribute vec2 p;varying vec2 u;void main(){u=p*.5+.5;u.y=1.-u.y;gl_Position=vec4(p,0,1);}'));
gl.attachShader(pr,sh(35632,`precision highp float;varying vec2 u;uniform sampler2D T,D;uniform vec2 c,s,cam;uniform float dep,foc,ex,bl,sat,vg;
vec3 smp(vec2 q){if(bl<.0001)return texture2D(T,q).rgb;vec3 a=vec3(0);float w=0.;for(int i=0;i<28;i++){float f=float(i),r=sqrt(f/28.);vec2 o=vec2(cos(f*2.4),sin(f*2.4))*r*bl;o.x*=s.x/s.y*1.777;vec3 k=texture2D(T,q+o).rgb;float g=1.+dot(k,k)*2.;a+=k*g;w+=g;}return a/w;}
void main(){vec2 q=c+(u-.5)*s;if(dep>.5){vec2 v=cam*s;vec2 r=q+v*(1.-foc);vec2 st=v/24.;float h=1.;vec2 pr=r;for(int i=0;i<24;i++){float d=texture2D(D,r).r;if(d>=h)break;pr=r;r-=st;h-=1./24.;}
float d1=texture2D(D,r).r-h,d0=h+1./24.-texture2D(D,pr).r;q=mix(r,pr,clamp(d1/(d1+d0+1e-4),0.,1.));}
vec3 k=smp(q)*ex;float l=dot(k,vec3(.3,.59,.11));k=mix(vec3(l),k,sat);k=mix(k,k*vec3(.86,.97,1.16)+vec3(0.,.006,.03),1.-smoothstep(0.,.55,l));k*=1.-vg*pow(length((u-.5)*vec2(.8,1.)),2.2);gl_FragColor=vec4(k,1);}`));
gl.linkProgram(pr);gl.useProgram(pr);gl.bindBuffer(34962,gl.createBuffer());gl.bufferData(34962,new Float32Array([-1,-1,1,-1,-1,1,1,1]),35044);gl.enableVertexAttribArray(0);gl.bindAttribLocation(pr,0,'p');gl.vertexAttribPointer(gl.getAttribLocation(pr,'p'),2,5126,false,0,0);
const U=n=>gl.getUniformLocation(pr,n),tx=[0,1].map(i=>{const t=gl.createTexture();gl.activeTexture(33984+i);gl.bindTexture(3553,t);for(const[a,b]of[[10241,9729],[10240,9729],[10242,33071],[10243,33071]])gl.texParameteri(3553,a,b);return{u:null}});
gl.uniform1i(U('T'),0);gl.uniform1i(U('D'),1);
async function bg(url,o={}){const i=await load(url),d=o.d&&await load(o.d);[i,d].forEach((m,k)=>{if(m&&tx[k].u!==m){gl.activeTexture(33984+k);gl.texImage2D(3553,0,6407,6407,5121,m);tx[k].u=m}});
 const z=o.z||1,H=1/z,W=(i.height*9/16)/i.width/z;const m=o.m||0;let cx=C(o.x??.5,W/2+m,1-W/2-m),cy=C(o.y??.5,H/2,1-H/2);
 gl.uniform2f(U('c'),cx,cy);gl.uniform2f(U('s'),W,H);gl.uniform2f(U('cam'),(o.cam||[0,0])[0],(o.cam||[0,0])[1]);gl.uniform1f(U('dep'),d?1:0);gl.uniform1f(U('foc'),o.f??.5);gl.uniform1f(U('ex'),o.ex??1);gl.uniform1f(U('bl'),o.bl||0);gl.uniform1f(U('sat'),o.sat??1);gl.uniform1f(U('vg'),o.vg??.7);gl.drawArrays(5,0,4)}
/* ---------- overlay helpers ---------- */
const ov=$('ov').getContext('2d');
const star=(g,x,y,r,c=O,rot=0)=>{g.save();g.translate(x,y);g.rotate(rot);g.beginPath();g.moveTo(0,-r);for(let i=0;i<4;i++){g.rotate(Math.PI/2);g.quadraticCurveTo(r*.11,-r*.11-.0,0,-r)}g.fillStyle=c;g.fill();g.restore()};
const glow=(g,x,y,r,c)=>{const k=g.createRadialGradient(x,y,0,x,y,r);k.addColorStop(0,c);k.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=k;g.fillRect(x-r,y-r,2*r,2*r)};
const rr=(g,x,y,w,h,r)=>{g.beginPath();g.roundRect(x,y,w,h,r)};
const R0=rnd(77),nodes=[...Array(46)].map(()=>{const z=R0();return{x:(R0()-.5)*2.6,z:.06+z*.94}});
const proj=(n,t)=>{const z=((n.z-t*.035)%1+1)%1+.05,k=.30/z;return[540+n.x*620*Math.min(k*1.15,3.2)*.9,560+k*430,Math.min(k,2.4),z]};
const links=[];nodes.forEach((a,i)=>nodes.forEach((b,j)=>{if(j>i&&Math.hypot(a.x-b.x,(a.z-b.z)*2.2)<.62&&links.length<74)links.push([i,j,R0()])}));
const letters=(e,s)=>{e.innerHTML=[...s].map(c=>`<span style="display:inline-block">${c==' '?'&nbsp;':c}</span>`).join('')};letters($('h2'),'INTELLIGENT.');
const rise=(e,t,a,d=.5,y=60)=>{const p=out(P(t,a,d));css(e,{opacity:p,transform:`translateY(${(1-p)*y}px)`})};
/* ---------- S2 widgets ---------- */
const seven=["00000000","01111110","00000110","00001100","00011000","00110000","00110000","00000000"];
$('wg').innerHTML=[['DATA',70,330],['PATTERN',420,800],['PREDICTION',70,1060]].map((w,i)=>`<div class="ab glass" id="w${i}" style="left:${[60,470,60][i]}px;top:${[300,640,1010][i]}px;width:${[560,550,700][i]}px;height:${[400,430,390][i]}px"><canvas width="${[560,550,700][i]}" height="${[400,430,390][i]}"></canvas></div>`).join('');
const wt=(g,s,x,y,z=54)=>{g.font=`800 ${z}px A`;g.fontStretch='expanded';g.fillStyle='#fff';g.textAlign='left';g.fillText(s,x,y)};
function net(g,x,y,w,h,Ls,t,sp=1.2){const pt=Ls.map((n,l)=>[...Array(n)].map((_,i)=>[x+w*l/(Ls.length-1),y+h/2+(i-(n-1)/2)*h/Math.max(...Ls)]));const ph=(t*sp)%1*(Ls.length+.6);
 for(let l=0;l<Ls.length-1;l++)pt[l].forEach((a,i)=>pt[l+1].forEach((b,j)=>{const w0=((i*7+j*13+l*5)%10)/10,k=C(1-Math.abs(ph-l-.7)/.8);g.strokeStyle=k>.05&&w0>.45?`rgba(255,140,40,${.15+k*.8})`:`rgba(170,205,255,${.14+w0*.16})`;g.lineWidth=k>.05&&w0>.45?3:1.6;g.beginPath();g.moveTo(...a);g.lineTo(...b);g.stroke()}));
 pt.forEach((q,l)=>q.forEach((a,i)=>{const k=C(1-Math.abs(ph-l-.2)/.7)*(((i*3+l)%3)?1:.35);g.beginPath();g.arc(a[0],a[1],11+k*5,0,7);g.fillStyle=k>.12?`rgb(255,${200-k*70|0},${190-k*160|0})`:'#cfe0ff';g.fill()}))}
function widget(i,t){const c=$('w'+i).firstChild,g=c.getContext('2d');g.clearRect(0,0,c.width,c.height);wt(g,['DATA','PATTERN','PREDICTION'][i],40,76);
 if(i==0){const s=33;for(let y=0;y<8;y++)for(let x=0;x<8;x++){const on=+seven[y][x],p=out(P(t,(x+y)*.03,.25));g.fillStyle=on?`rgba(255,255,255,${p})`:`rgba(150,190,255,${.16*p})`;rr(g,40+x*s,108+y*s,s-5,s-5,6);g.fill()}
  const sc=(t*1.3)%1;g.fillStyle='rgba(255,115,0,.95)';g.fillRect(34,108+sc*258,s*8+8,4);for(let k=0;k<5;k++){const q=((t*.9+k/5)%1);g.fillStyle=`rgba(255,150,60,${Math.sin(q*3.14)})`;g.beginPath();g.arc(330+q*200,240+Math.sin(k*2+q*3)*50,7,0,7);g.fill()}}
 if(i==1)net(g,60,115,430,280,[5,6,6,3],t);
 if(i==2){const v=[.03,.07,.05,.04,.02,.03,.04,1,.05,.09];v.forEach((q,k)=>{const h=Math.max(6,q*180*out(P(t,.1+k*.025,.6)));g.fillStyle=k==7?O:'rgba(200,220,255,.55)';rr(g,40+k*44,300-h,30,h,8);g.fill();g.fillStyle='#fff';g.font='600 30px A';g.textAlign='center';g.fillText(k,55+k*44,342)});const p=back(P(t,.55,.4));g.save();g.translate(585,225);g.scale(p,p);g.fillStyle=O;g.beginPath();g.arc(0,0,76,0,7);g.fill();g.fillStyle=N;g.font='800 118px A';g.fillText('7',0,40);g.restore()}}
/* ---------- S3 cards ---------- */
const ON=['MACHINE<br>LEARNING','AI<br>MODELS','INTELLIGENT<br>SYSTEMS'];
$('cards').innerHTML=[0,1,2].map(i=>`<div class="ab" id="c${i}" style="left:240px;top:700px;width:600px;height:560px;border-radius:52px;background:linear-gradient(145deg,rgba(90,130,230,.62),rgba(10,32,105,.86) 55%,rgba(2,14,60,.94));box-shadow:inset 0 2px 0 rgba(255,255,255,.6),inset 0 0 0 2px rgba(255,255,255,.2),0 50px 90px rgba(0,4,30,.6)"><canvas width="600" height="560"></canvas></div>`).join('')+['DATA ANALYSIS','VISION','LANGUAGE','AUTOMATION'].map((s,i)=>`<div class="ab" id="k${i}" style="left:390px;top:940px;width:300px;text-align:center"><span style="display:inline-block;background:#fff;color:var(--n);border-radius:40px;padding:14px 28px 8px;font-weight:700;font-size:34px;font-stretch:112%;white-space:nowrap">${s}</span></div>`).join('');
const R1=rnd(5),pts=[...Array(90)].map(()=>{const k=R1()<.5,a=R1()*6.28,r=Math.sqrt(R1());return k?[.32+Math.cos(a)*r*.25,.36+Math.sin(a)*r*.27,1]:[.7+Math.cos(a)*r*.24,.66+Math.sin(a)*r*.25,0]});
function card(i,t){const g=$('c'+i).firstChild.getContext('2d');g.clearRect(0,0,600,560);
 if(i==0){const p=out(P(t,.2,1.6)),x=50,y=50,w=500,h=460;g.strokeStyle='rgba(180,210,255,.16)';g.lineWidth=2;for(let k=0;k<=5;k++){g.beginPath();g.moveTo(x+k*100,y);g.lineTo(x+k*100,y+h);g.moveTo(x,y+k*92);g.lineTo(x+w,y+k*92);g.stroke()}
  const f=u=>L(.5,1.04-u,p)+Math.sin(u*7)*.07*p+(1-p)*.12*Math.sin(u*3+t*3);g.beginPath();g.moveTo(x,y);for(let u=0;u<=1.001;u+=.04)g.lineTo(x+u*w,y+C(f(u))*h);g.lineTo(x+w,y);g.closePath();g.fillStyle='rgba(255,115,0,.17)';g.fill();
  pts.forEach((q,k)=>{const s=back(P(t,-.4+k*.008,.3));g.beginPath();g.arc(x+q[0]*w,y+q[1]*h,8.5*s,0,7);g.fillStyle=q[2]?O:'#dbe8ff';g.fill()});g.beginPath();for(let u=0;u<=1.001;u+=.04)g.lineTo(x+u*w,y+C(f(u))*h);g.strokeStyle='#fff';g.lineWidth=6;g.stroke()}
 if(i==1)net(g,70,40,460,480,[5,7,7,7,4],t,.9);
 if(i==2){const A=[['SENSE',300,95],['DECIDE',465,400],['ACT',135,400]];g.lineWidth=5;const q=(t*.55)%1*3;A.forEach((a,k)=>{const b=A[(k+1)%3];g.strokeStyle='rgba(180,210,255,.45)';g.setLineDash([4,14]);g.lineCap='round';g.beginPath();g.moveTo(a[1],a[2]);g.lineTo(b[1],b[2]);g.stroke();g.setLineDash([]);if(q>=k&&q<k+1){const u=q-k,x=L(a[1],b[1],u),y=L(a[2],b[2],u);glow(g,x,y,70,'rgba(255,130,20,.7)');star(g,x,y,30)}});
  A.forEach((a,k)=>{const on=C(1-Math.min(Math.abs(q-k),3-Math.abs(q-k))/.45);rr(g,a[1]-115,a[2]-52,230,104,52);g.fillStyle=on>.05?`rgb(255,${L(255,115,on)|0},${L(255,0,on)|0})`:'#fff';g.fill();g.fillStyle=N;g.font='800 42px A';g.textAlign='center';g.fillText(a[0],a[1],a[2]+15)});star(g,300,300,48,'#fff',t*.4)}}
/* ---------- S4 collage board ---------- */
const tear=(n,s,a=1.4)=>{const r=rnd(s),q=[];for(let i=0;i<=n;i++)q.push([100*i/n,r()*a]);for(let i=1;i<=n;i++)q.push([100-r()*a,100*i/n]);for(let i=1;i<=n;i++)q.push([100-100*i/n,100-r()*a]);for(let i=1;i<n;i++)q.push([r()*a,100-100*i/n]);return`polygon(${q.map(p=>p[0].toFixed(2)+'% '+p[1].toFixed(2)+'%').join(',')})`};
const el=(h)=>{const d=document.createElement('div');d.innerHTML=h;const e=d.firstElementChild;$('bd').append(e);return e},B=[];
const add=(z,d,h,rot=0,fx='pop')=>B.push({z,d,rot,fx,e:el(h)});
const shp=(x,y,w,h,c,s,extra='')=>`<div class="ab" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;background:${c};clip-path:${tear(16,s)};${extra}"></div>`;
const tape=(x,y,t,c,f,z=118)=>`<div class="tape x" style="left:${x}px;top:${y}px;background:${c};color:${f};font-size:${z}px;clip-path:${tear(9,t.length*31+7,3)}">${t}</div>`;
const cut=(n,x,y,w)=>`<img class="ab" src="img/${n}_cs.png" style="left:${x}px;top:${y}px;width:${w}px">`;
const vid=(id,x,y,w,h)=>`<div class="ab" style="left:${x}px;top:${y}px;filter:drop-shadow(0 22px 26px rgba(0,21,74,.28))"><div style="background:#fff;padding:24px;clip-path:${tear(22,w)}"><canvas id="${id}" width="${w}" height="${h}" style="display:block"></canvas></div></div>`;
$('bd').innerHTML=`<div class="ab" style="inset:-400px;background-image:radial-gradient(rgba(0,21,74,.17) 3px,transparent 3.5px);background-size:54px 54px"></div>`;
// zones
add(0,0,shp(90,250,860,940,O,3),-4);add(0,.06,vid('v0',160,320,720,900),2);add(0,.2,tape(70,1200,'EDUCATION',N,'#fff',136),-3,'slide');
add(1,0,`<div class="ab" style="left:1200px;top:300px;width:840px;height:840px;border-radius:50%;background:${N}"></div>`);add(1,.08,cut('biz',1230,250,790),0,'up');add(1,.2,tape(1210,1190,'BUSINESS',O,N,146),2,'slide');
add(2,0,shp(1180,2060,880,960,'#CFE0FF',9),3);add(2,.08,cut('assist',1150,2060,930),0,'up');add(2,.2,tape(1120,2990,'PRODUCTIVITY',N,'#fff',100),-2,'slide');
add(3,0,shp(110,2060,840,960,N,12),4);add(3,.06,vid('v3',170,2060,710,920),-2);add(3,.2,tape(70,2990,'TECHNOLOGY',O,N,118),2,'slide');
add(4,.05,tape(275,1500,'AI TOOLS',N,'#fff',310),-2,'slide');add(4,.3,tape(560,1810,'NEXT LEVEL',O,N,170),1.5,'slide');
const cams=[[540,960,1],[1620,960,1],[1620,2750,1],[540,2750,1],[1080,1985,.43]];
/* ---------- S5 ---------- */
const PT=['PRACTICAL<br>TRAINING','LIVE<br>PROJECTS','GOOD COURSE<br>PACKAGE'],PS=['Practical Training','Live Projects','Good Course Package'];
$('pl').innerHTML=PS.map((s,i)=>`<div class="ab glass" id="q${i}" style="left:60px;top:${1040+i*138}px;padding:24px 48px 16px 28px;border-radius:70px;display:flex;align-items:center;gap:24px;font-size:52px;font-weight:700"><svg width="68" height="68" viewBox="0 0 68 68" style="margin-top:-8px"><circle cx="34" cy="34" r="34" fill="${O}"/><path d="M19 35l11 11 20-23" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg><span>${s}</span></div>`).join('');
['l_sw','l_de','l_sp','l_st'].forEach(i=>css($(i),{width:'850px',left:0,top:0}));
const starP=(cx,cy,r)=>{const q=[];for(let k=0;k<4;k++){const a=k*Math.PI/2-Math.PI/2,b=a+Math.PI/2;for(let i=0;i<14;i++){const u=i/14,m=.1;const x0=Math.cos(a),y0=Math.sin(a),x1=Math.cos(b),y1=Math.sin(b),mx=(x0+x1)*m,my=(y0+y1)*m;q.push([(1-u)**2*x0+2*u*(1-u)*mx+u*u*x1,(1-u)**2*y0+2*u*(1-u)*my+u*u*y1])}}return'polygon('+q.map(p=>`${(cx+p[0]*r).toFixed(1)}px ${(cy+p[1]*r).toFixed(1)}px`).join(',')+')'};
const show=i=>['s0','s1','s2','s3','s4','s5','s6'].forEach((s,k)=>$(s).style.display=k==i?'block':'none');
const fit=(e,w,z)=>{e.style.whiteSpace='nowrap';e.style.fontSize=z+'px';const r=document.createRange();r.selectNodeContents(e);const o=e.style.transform;e.style.transform='none';const k=r.getBoundingClientRect().width;e.style.transform=o;if(k>w)e.style.fontSize=z*w/k+'px'};
let det;
async function draw(t){
 let n=0;while(n<6&&t>=S[n+1])n++;const l=t-S[n],D=S[n+1]-S[n];show(n);ov.clearRect(0,0,1080,1920);
 let sh=.0,flash=n>0&&n<6&&n!=4?C(1-l/.13)*.22:0;$('gl').style.display=n==3||n==4||n==6?'none':'block';$('shade').style.display=$('gl').style.display;
 const kick=Math.exp(-l*7);
 if(n==0){await bg(vf('bridge',t*1.1,150),{z:1.12-.1*out(P(t,0,3)),ex:.98,sat:1.15});
  const g=ov;g.globalCompositeOperation='lighter';links.forEach(([i,j,r],k)=>{const a=proj(nodes[i],t),b=proj(nodes[j],t);if(Math.abs(a[3]-b[3])>.5)return;const p=out(P(t,.1+r*1.2,.6));if(!p)return;const mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2-Math.hypot(a[0]-b[0],a[1]-b[1])*.42;const al=C(1.05-Math.min(a[3],b[3])*.65)*p;g.strokeStyle=`rgba(120,180,255,${al*.6})`;g.lineWidth=1.4+a[2]*1.1;g.beginPath();g.moveTo(a[0],a[1]);g.quadraticCurveTo(mx,my,b[0],b[1]);g.stroke();
   const u=(t*.8+r*3)%1,q=v=>[(1-v)**2*a[0]+2*v*(1-v)*mx+v*v*b[0],(1-v)**2*a[1]+2*v*(1-v)*my+v*v*b[1]];if(k%2==0&&p>=1){const e=q(u);glow(g,...e,16+a[2]*12,'rgba(255,130,20,.95)')}});
  nodes.forEach((o,i)=>{const a=proj(o,t),p=back(P(t,.05+i*.02,.35));glow(g,a[0],a[1],(14+a[2]*16)*p,'rgba(150,200,255,.75)');g.fillStyle='#fff';g.beginPath();g.arc(a[0],a[1],Math.max(0,(2.5+a[2]*2.4)*p),0,7);g.fill()});g.globalCompositeOperation='source-over';
  const gd=g.createLinearGradient(0,240,0,900);gd.addColorStop(0,'rgba(0,8,34,0)');gd.addColorStop(.35,'rgba(0,8,34,.62)');gd.addColorStop(.75,'rgba(0,8,34,.55)');gd.addColorStop(1,'rgba(0,8,34,0)');g.fillStyle=gd;g.fillRect(0,240,1080,660);
  rise($('h1'),t,-.25,.4);[...$('h2').children].forEach((e,i)=>{const p=out(P(t,.02+i*.03,.35));css(e,{opacity:p,transform:`translateY(${(1-p)*90}px) scaleY(${1+(1-p)*.6})`})});const p=back(P(t,1.5,.35));css($('h3'),{opacity:C(p*3),transform:`scale(${.7+.3*p})`,transformOrigin:'0 50%'})}
 if(n==1){const X=CFG.s1b-S[1];if(l<X){const f=l,z=1.18+.16*P(l,0,X),fr=C(Math.floor(f*30),0,118);const cx=.56,cy=.52;await bg(vf('traffic',f,120),{z,x:cx,y:cy,ex:1.12,sat:1.05,vg:.5});
   const W=1/z,mx=C(cx,W/2,1-W/2),my=C(cy,W/2,1-W/2),tr=(x,y)=>[((x/1080-mx)/W+.5)*1080,((y/1920-my)/W+.5)*1920];const g=ov;
   det.filter(d=>d.a).forEach((d,i)=>{const k0=fr-fr%2,A=d.f[k0],Bb=d.f[k0+2]||A;if(!A)return;const u=(fr%2)/2,b=A.map((v,k)=>L(v,Bb[k],u)),[x,y]=tr(b[0],b[1]),w=b[2]*z,h=b[3]*z,p=back(P(l,.12+i*.07,.3));if(p<=0||h<44)return;const o=(1-C(p))*30,X0=x-o,Y0=y-o,W0=w+2*o,H0=h+2*o,c=Math.min(26,W0*.3,H0*.3),col=d.c=='CAR'||d.c=='TRAM'?O:'#fff';g.strokeStyle=col;g.lineWidth=5;g.lineCap='round';g.beginPath();[[X0,Y0,1,1],[X0+W0,Y0,-1,1],[X0,Y0+H0,1,-1],[X0+W0,Y0+H0,-1,-1]].forEach(([a,b,sx,sy])=>{g.moveTo(a+c*sx,b);g.lineTo(a,b);g.lineTo(a,b+c*sy)});g.stroke();
    if(d.lb){g.font='700 32px A';const s=`${d.c} ${Math.round(b[4]*100)}%`,tw=g.measureText(s).width+28;rr(g,X0-2,Y0-52,tw,44,10);g.fillStyle=col;g.fill();g.fillStyle=N;g.textAlign='left';g.fillText(s,X0+12,Y0-19)}})}
  else if(l<CFG.s1c-S[1]){const m=l-X,p=P(m,0,CFG.s1c-S[1]);await bg('img/head.jpg',{d:'img/head_d.png',x:L(.30,.66,io(P(m,.15,1.5))),y:.5,z:1.08,cam:[L(-.09,.09,p),0],f:.5,ex:1.1,vg:.4});flash=C(1-m/.13)*.22}
  else{const X2=CFG.s1c-S[1],m=l-X2,p=P(m,0,D-X2);await bg('img/face.jpg',{d:'img/face_d.png',x:.545,y:.5,z:1.02+.1*p,cam:[L(-.1,.1,p),.0],f:.6,ex:1.08,vg:.35,sat:1.05});flash=C(1-m/.13)*.22;
   const g=ov,r=rnd(9);g.globalCompositeOperation='lighter';for(let i=0;i<60;i++){const x=r()*1080,y=r()*1920,s=r(),q=(m*(.05+s*.12)+r())%1;glow(g,x+Math.sin(m+i)*20,(y-q*500+1920)%1920,6+s*16,`rgba(${i%3?'120,200,255':'255,140,40'},${Math.sin(q*3.14)*.75})`)}g.globalCompositeOperation='source-over'}
  const a=CFG.ai-S[1];['t1','t2'].forEach((e,i)=>{const p=out(P(l,a+i*.22,.55));css($(e),{opacity:C(p*2),clipPath:`inset(-10% ${(1-p)*100}% -10% 0)`,transform:`translateX(${(1-p)*-60}px)`,textShadow:'0 6px 40px rgba(0,8,34,.8)'})})}
 if(n==2){const X=CFG.s2b-S[2];if(l<X){await bg('img/dev.jpg',{d:'img/dev_d.png',x:.45,z:1.12+.1*P(l,0,X),cam:[L(.09,-.05,l/X),0],bl:.007,ex:.95});}else{const m=(l-X)/(D-X);await bg('img/assist.jpg',{d:'img/assist_d.png',x:L(.52,.64,io(m)),z:1.04+.08*m,cam:[L(-.09,.09,m),0],bl:.0035,ex:.78});flash=C(1-(l-X)/.13)*.22}
  const txt='AI कैसे काम करता है?',seg=[...new Intl.Segmenter('hi',{granularity:'grapheme'}).segment(txt)].map(s=>s.segment),k=Math.floor(P(l,.28,.85)*seg.length);$('ctx').innerHTML=seg.slice(0,k).join('')+`<span style="color:${O};font-weight:400;opacity:${l<1.2||(l*2%1)<.5?1:0}">|</span>`;
  const o1=l>=X;css($('cb'),{display:o1?'none':'block'});css($('rp'),{display:o1?'none':'flex'});$('wg').style.display=o1?'block':'none';
  const pi=back(P(l,.02,.4)),up=io(P(l,1.42,.4));css($('cb'),{opacity:C(pi*2),transform:`perspective(1600px) translateY(${(1-pi)*200-up*150}px) rotateX(${(1-pi)*-22}deg) rotateY(${L(-7,5,l/X)}deg) scale(${1-.05*up})`});const pr=1-.12*Math.sin(P(l,1.2,.2)*3.14);$('send').style.transform=`scale(${pr})`;
  const rp=back(P(l,1.5,.4));css($('rp'),{opacity:C(rp*2),transform:`perspective(1600px) translateY(${(1-rp)*160}px) rotateY(${L(-7,5,l/X)}deg)`});
  if(o1)for(let i=0;i<3;i++){const m=l-X-.05-i*.42,p=back(P(m,0,.45));css($('w'+i),{opacity:C(p*2),transform:`perspective(1500px) translate(${(1-p)*(i%2?260:-260)}px,${Math.sin(l*1.3+i*2)*9}px) rotateY(${L(i%2?-13:13,i%2?-5:5,P(m,0,2))}deg) rotateZ(${(1-p)*(i%2?8:-8)}deg)`});widget(i,Math.max(0,m))}}
 if(n==3){const a=w3.map(x=>x-S[3]);let th=L(-.9,0,io(P(l,0,Math.max(.4,a[0]))))+io(P(l,a[1]-.3,.6))+io(P(l,a[2]-.3,.6));const cur=l<a[1]-.05?0:l<a[2]-.05?1:2;
  $('o1').innerHTML=ON[cur];const lt=l-(cur?a[cur]-.05:a[0]-.25),p=out(P(lt,0,.35));css($('o1'),{opacity:p,transform:`translateY(${(1-p)*50}px) scale(${1.12-.12*p})`,fontSize:cur==2?'122px':'138px'});
  const g=$('ring').getContext('2d');g.clearRect(0,0,1080,1920);g.save();g.translate(540,970);g.rotate(-.12);[[620,190],[470,140],[780,250]].forEach(([w,h],k)=>{g.strokeStyle=`rgba(150,190,255,${.45-k*.1})`;g.lineWidth=2.5;g.setLineDash(k==1?[3,14]:[]);g.beginPath();g.ellipse(0,0,w*out(P(l,k*.1,.7)),h*out(P(l,k*.1,.7)),0,0,6.3);g.stroke()});g.setLineDash([]);for(let k=0;k<7;k++){const q=l*.9+k*.9;star(g,Math.cos(q)*620,Math.sin(q)*190,16+Math.sin(q)*8,k%2?O:'#fff')}g.restore();
  css($('br'),{transform:`translateY(${Math.sin(l*1.4)*10}px) scale(${.6+.42*out(P(l,0,.8))+.012*Math.sin(l*6)})`});
  for(let i=0;i<3;i++){const q=(i-th)*2.094,c=Math.cos(q),s=Math.sin(q),k=.62+.38*(c+1)/2*1.0,z=c;css($('c'+i),{transform:`translate(${s*470}px,${c*118-10+(s*-40)}px) scale(${.42+.58*Math.pow((z+1)/2,1.3)}) perspective(1200px) rotateY(${s*48}deg)`,zIndex:z>-.1?20+Math.round(z*9):3,opacity:C(P(l,.1+i*.06,.4))*L(.55,1,(z+1)/2),filter:`brightness(${L(.55,1,(z+1)/2)})`});card(i,Math.max(0,l-(a[i]-.3)))}
  for(let i=0;i<4;i++){const q=-l*.75+i*1.571+.6,c=Math.cos(q),s=Math.sin(q);css($('k'+i),{transform:`translate(${s*395}px,${430+c*70}px) scale(${.72+.28*(c+1)/2})`,zIndex:c>0?32:12,opacity:C(P(l,.4+i*.08,.4))*L(.35,1,(c+1)/2)})}}
 if(n==4){const zs=CFG.z4.map(x=>x-S[4]);let k=0;while(k<4&&l>=zs[k+1])k++;const a=cams[Math.max(0,k-1)],b=cams[k],p=k?io(P(l,zs[k]-.12,.5)):1,dr=(l-zs[k])*.02;const cx=L(a[0],b[0],p),cy=L(a[1],b[1],p),z=L(a[2],b[2],p)*(1-.0)*(1+(k<4?dr:dr*.6))*(1-.12*Math.sin(p*3.1416)*(k&&k<4?1:0));
  const rot=(k%2?1:-1)*L(-1.4,1.2,P(l,zs[k],1.3))*(k<4?1:.3);$('bd').style.transform=`translate(540px,960px) rotate(${rot}deg) scale(${z}) translate(${-cx}px,${-cy}px)`;
  for(const o of B){const m=l-zs[o.z]-o.d+.1,p=back(P(m,0,.34)),q=out(P(m,0,.34));const st=Math.floor(l*8)%2*.5;css(o.e,{opacity:m<=0?0:1,transform:o.fx=='slide'?`translateX(${(1-q)*-500}px) rotate(${o.rot+st*.6}deg)`:o.fx=='up'?`translateY(${(1-q)*500}px) rotate(${st}deg)`:`scale(${p}) rotate(${o.rot+(1-p)*-16+st*.5}deg)`})}
  for(const[id,nm,z0,z0y]of[['v0','stu',0,.6],['v3','robot',3,.0]]){const m=l-zs[z0]+.3;if(m<0)continue;const i=await load(vf(nm,m,150)),c=$(id),g=c.getContext('2d');const h=i.width*c.height/c.width;g.filter='grayscale(1) contrast(1.15)';g.drawImage(i,0,(i.height-h)*z0y,i.width,h,0,0,c.width,c.height);g.filter='none'}
 }
 if(n==5){const c=CFG.z5.map(x=>x-S[5]);let k=0;while(k<2&&l>=c[k+1])k++;const m=l-c[k];await bg(vf(['stu','hand','type'][k],m*.9+(k==0?1.6:.2),[150,150,120][k]),{z:1.04+.05*m,ex:k==0?1.08:1.05,sat:1,vg:.9});if(k)flash=C(1-m/.13)*.22;
  const g=ov;const gd=g.createLinearGradient(0,200,0,820);gd.addColorStop(0,'rgba(0,8,34,.0)');gd.addColorStop(.3,'rgba(0,8,34,.6)');gd.addColorStop(1,'rgba(0,8,34,0)');g.fillStyle=gd;g.fillRect(0,200,1080,620);
  $('p0').innerHTML=PT[k];const p=out(P(m,.02,.4));css($('p0'),{opacity:p,transform:`translateX(${(1-p)*-90}px)`,fontSize:k==2?'126px':'144px'});for(let i=0;i<3;i++){const q=back(P(l,Math.max(c[i],c[1]-.1)+.18+(i==1?.1:0),.4));css($('q'+i),{opacity:C(q*2),transform:`translateX(${(1-q)*-300}px)`})}}
 if(n==6){const A=.12;const sw=io(P(l,A,.62));const px=u=>[ (208+u*526)*1 , 0];$('l_sw').style.clipPath=`inset(0 ${100-L(24,86,sw)}% 0 0)`;
  // spark flies along the logo arc
  const u=sw,bx=(1-u)**2*212+2*u*(1-u)*430+u*u*734,by=(1-u)**2*197+2*u*(1-u)*20+u*u*95,sc=L(.35,1,u)*(1+.55*Math.sin(P(l,A+.6,.35)*3.14));css($('l_st'),{transformOrigin:'734px 95px',transform:`translate(${bx-734}px,${by-95}px) rotate(${(1-u)*-270}deg) scale(${sc})`,opacity:C(l*8)});
  const d=out(P(l,A+.15,.6));css($('l_de'),{clipPath:`inset(0 ${(1-d)*100}% 0 0)`});const s=out(P(l,A+.45,.5));css($('l_sp'),{opacity:C(s*2),transform:`translateY(${(1-s)*70}px)`});css($('lg'),{transform:`scale(${1.05-.05*out(P(l,0,1.2))})`});
  rise($('f1'),l,1.0,.5,50);rise($('f2'),l,1.35,.5,40);const f=back(P(l,1.7,.42)),pu=1+.022*Math.max(0,Math.sin((l-2.2)*Math.PI*2))*(l>2.2);css($('f3'),{opacity:C(f*2),transform:`scale(${(.6+.4*f)*pu})`});
  const g=$('net').getContext('2d');g.clearRect(0,0,1080,1920);const w=P(l,A+.62,.9);if(w>0&&w<1){const x=115+734,y=330+95;for(let i=0;i<16;i++){const a=i*.3927+.1,r1=60+out(w)*340,r0=60+out(C(w*1.0-.12))*330;g.strokeStyle=`rgba(255,115,0,${1-w})`;g.lineWidth=6;g.lineCap='round';g.beginPath();g.moveTo(x+Math.cos(a)*r0,y+Math.sin(a)*r0);g.lineTo(x+Math.cos(a)*r1,y+Math.sin(a)*r1);g.stroke()}}
  const r=rnd(31),q=[...Array(34)].map(()=>{const top=r()<.5;return[r()*1080+Math.sin(l*.5+r()*6)*18,(top?r()*250:1640+r()*280)+Math.cos(l*.4+r()*6)*14]});g.globalAlpha=out(P(l,.6,1));q.forEach((a,i)=>q.forEach((b,j)=>{const d=Math.hypot(a[0]-b[0],a[1]-b[1]);if(j>i&&d<210){g.strokeStyle=`rgba(0,21,74,${.2*(1-d/210)})`;g.lineWidth=2.5;g.beginPath();g.moveTo(...a);g.lineTo(...b);g.stroke()}}));q.forEach((a,i)=>{g.fillStyle=i%5?'rgba(0,21,74,.24)':O;g.beginPath();g.arc(...a,6,0,7);g.fill()});g.globalAlpha=1}
 // star iris into the white worlds
 const ir=$('iris');ir.style.display='none';for(const k of[4,6]){const p=P(t,S[k]-.3,.3);if(p>0&&t<S[k]){css(ir,{display:'block',background:'#fff',clipPath:starP(540,900,30+4200*Math.pow(p,2.6))})}}
 $('fl').style.opacity=flash;
 const wl=n==4||n==6;css($('chip'),{opacity:n==6?0:C(P(t,.3,.4)),boxShadow:wl?'0 10px 30px rgba(0,21,74,.16)':'none'});
 const c=cap.find(c=>t>=c.a&&t<c.b),q=$('cap');if(!c)q.style.display='none';else{q.style.display='block';q.className='ab '+(wl?'lt':'dk');const w=c.h.split(' '),tot=w.join('').length;let ac=0;const u=(t-c.a)/(c.e-c.a);q.children[0].innerHTML=w.map(x=>{const s=ac/tot;ac+=x.length;const on=u>=s&&u<ac/tot;return`<span style="${on?`color:${wl?'#d95f00':'#FF9A3D'}`:''}">${x}</span>`}).join(' ');q.children[1].textContent=c.n;const p=out(P(t,c.a,.2));q.style.transform=`translateY(${(1-p)*16+(n==6?190:0)}px)`;q.style.opacity=p;
  if(n==4){q.style.background='rgba(255,255,255,.93)';q.style.borderRadius='30px';q.style.padding='22px 30px 14px'}else{q.style.background='none';q.style.padding=0}}
}
window.ready=(async()=>{det=await(await fetch('det.json')).json();det.forEach((d,i)=>{const n=Object.keys(d.f).length;d.a=n>40&&d.c!='SIGNAL'||d.c=='TRAM';d.lb=0});
 let nl={CAR:0,PERSON:0,TRAM:0,BUS:0};det.forEach(d=>{if(d.a&&nl[d.c]<({CAR:2,PERSON:2,TRAM:1,BUS:0})[d.c]){d.lb=1;nl[d.c]++}});await document.fonts.load('800 50px A');await document.fonts.load('700 50px D','क');{const v=[['s0','h1',620,104],['s0','h2',955,170],['s0','h3',800,104],['s1','t1',900,150],['s1','t2',955,150],['s6','f1a',900,120],['s6','f2',900,60]];for(const[a,b,w,z]of v){$(a).style.display='block';fit($(b),w,z);$(a).style.display='none'}};await Promise.all([...document.images].map(i=>i.decode().catch(()=>console.log('bad',i.src))))})();
window.seek=async t=>{await ready;await draw(t);await new Promise(r=>requestAnimationFrame(()=>r()));for(const k in imgs)if(k[0]=='v'){delete imgs[k]}};
