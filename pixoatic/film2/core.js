// Film 2 engine: everything is a pure function of time (renderAt), so any frame can be rendered alone.
gsap.config({force3D:false});
const T=gsap.timeline({paused:true,defaults:{ease:'expo.out',duration:.7}}),H=[],stage=document.getElementById('stage'),S=T2.S,NS=S.length-1;
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,t)=>a+(b-a)*t,pr=(t,a,d)=>cl((t-a)/d),eo=x=>1-Math.pow(1-x,4),eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,bk=x=>1+2.4*Math.pow(x-1,3)+1.4*Math.pow(x-1,2);
const C={ink:'#2a1240',lil:'#cbb5ff',org:'#ff6a2b',lime:'#d4f24a',pink:'#ffa3cf',mint:'#9ee7d0',cr:'#fff6e6',w:'#fff'};
// time of a spoken word: at(scene, line in scene, 'word' or word number)
const LN=T2.S.map((_,n)=>T2.L.filter(l=>l[2]==n));
function at(n,j,w=0){const l=LN[n][j];if(!l)throw Error('no line '+n+','+j);if(w===0)return l[0];const k=l[3].split(' ').map(x=>x.toLowerCase().replace(/[^a-z0-9'-]/g,'')),i=typeof w=='number'?w:k.indexOf(w.toLowerCase());if(i<0||i>=k.length)throw Error(`no word ${w} in "${l[3]}"`);return l[4][i]}
const end=(n,j)=>LN[n][j][1];
const B=(x,y,w,h,s='')=>`left:${x}px;top:${y}px;${w?`width:${w}px;`:''}${h?`height:${h}px;`:''}${s}`;
const MP='M301 191H953V806H480V640H301ZM381 270V562H480V364H633A145 138 0 0 1 633 640H562V730H873V270ZM562 443V562H633A64 59.5 0 0 0 633 443Z';
const mark=h=>`<svg viewBox="301 191 652 615" style="height:${h}px;width:${h*1.06}px;flex:none"><path fill="currentColor" fill-rule="evenodd" d="${MP}"/></svg>`;
const pix=h=>`<div style="display:flex;align-items:center;gap:${h*.32}px">${mark(h)}<div class="wm" style="width:${h*3}px"></div></div>`;
const po=(w,s='')=>`<img src="lib/po-icon.png" style="width:${w}px;display:block;${s}">`;
const face=(s,bg='#fff')=>`<div style="width:${s}px;height:${s}px;border-radius:50%;background:${bg};display:grid;place-items:center;flex:none">${po(s*.74)}</div>`;
const tick=(s=30,c='currentColor')=>`<svg viewBox="0 0 20 20" style="width:${s}px;height:${s}px;flex:none"><path d="M4 10.5l4 4 8-9" stroke="${c}" stroke-width="3.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
const cur=(id,c=C.ink)=>`<svg id="${id}" class="a" viewBox="0 0 40 46" style="left:0;top:0;width:52px;z-index:9"><path d="M4 3l30 18-14 3-7 14z" fill="${c}" stroke="#fff" stroke-width="4" stroke-linejoin="round"/></svg>`;
const chip=(t,bg=C.ink,fg='#fff',s='')=>`<span class="chip" style="background:${bg};color:${fg};${s}">${t}</span>`;
const bars=(ws,c='#2a124022',h=16,g=14)=>`<div style="display:grid;gap:${g}px">${ws.map(w=>`<i style="display:block;height:${h}px;width:${w}%;border-radius:9px;background:${c}"></i>`).join('')}</div>`;
// headline: lines rise out of their own baseline
const head=(id,ls,s='')=>`<div id="${id}" class="h a" style="${s}">${ls.map(l=>`<span class="l"><span>${l}</span></span>`).join('')}</div>`;
const rise=(id,t,g=.09)=>{const e=$$('#'+id+' .l>span');(Array.isArray(t)?e.map((x,i)=>[x,t[i]]):e.map((x,i)=>[x,t+i*g])).forEach(([x,q])=>T.from(x,{yPercent:118,rotation:5,transformOrigin:'0 100%',duration:.75},q))};
const pop=(s,t,o={})=>T.from(s,{scale:0,duration:.6,ease:'back.out(1.8)',...o},t),slide=(s,t,o={})=>T.fromTo(s,{opacity:0},{opacity:1,duration:.01,ease:'none'},t).from(s,{y:700,rotation:6,duration:.8,ease:'back.out(1.15)',...o},t);
const vis=(s,a,b)=>{T.fromTo(s,{opacity:0},{opacity:1,duration:.01,ease:'none'},a);if(b)T.to(s,{opacity:0,duration:.01,ease:'none'},b)};
const out=(s,t,o={})=>T.to(s,{scale:0,duration:.35,ease:'back.in(1.6)',...o},t);
function draw(s,t,d=.7,e='power2.inOut'){$$(s).forEach(p=>{p.setAttribute('pathLength',1);p.setAttribute('stroke-dasharray','1 1.01')});T.fromTo(s,{strokeDashoffset:1.008},{strokeDashoffset:0,duration:d,ease:e,stagger:.06},t)}
const HK=(n,f)=>H.push(t=>{if(t>=S[n]-.02&&t<S[n+1]+.02)f(t)});
function type(n,s,txt,t0,d){HK(n,t=>{const k=Math.floor(pr(t,t0,d)*txt.length),e=$(s),h=txt.slice(0,k)+(k<txt.length&&k>0?'<b style="opacity:.55">|</b>':'');if(e.innerHTML!=h)e.innerHTML=h})}
// pointer route: [[time,x,y,click?],...]
function route(n,id,P){HK(n,t=>{let i=0;while(i<P.length-1&&t>=P[i+1][0])i++;const a=P[i],b=P[i+1]||a,d=Math.min(.7,(b[0]-a[0])*.9),k=b==a?0:eio(pr(t,b[0]-d,d)),c=P.reduce((m,p)=>p[3]?Math.max(m,1-Math.abs(t-p[0]-.06)/.12):m,0);$('#'+id).style.transform=`translate(${mix(a[1],b[1],k)}px,${mix(a[2],b[2],k)-Math.sin(k*Math.PI)*40}px) scale(${1-.22*cl(c)})`;$('#'+id).style.opacity=t<P[0][0]?0:1})}
const wave=(n,id,N,w,h,c,on)=>{const g=w/N;HK(n,t=>{const e=$('#'+id).children;for(let i=0;i<N;i++){const v=on(t)*(.25+.75*Math.abs(Math.sin(t*9+i*1.7)*Math.sin(t*5.3+i*.83)))*(.35+.65*Math.sin((i+.5)/N*Math.PI));e[i].setAttribute('y',h/2-(6+v*(h/2-6)));e[i].setAttribute('height',2*(6+v*(h/2-6)))}});return `<svg id="${id}" viewBox="0 0 ${w} ${h}" style="width:${w}px;height:${h}px">${Array.from({length:N},(_,i)=>`<rect x="${i*g+g*.2}" width="${g*.6}" rx="${g*.3}" y="0" height="4" fill="${c}"/>`).join('')}</svg>`};
const talk=(n,j)=>t=>{let v=0;for(const q of [].concat(j)){const l=LN[n][q];v=Math.max(v,cl((t-l[0])/.12)*cl((l[1]-t)/.15))}return v};
const SC=[],Q=[];
// sc(number,{bg,ink,cap:[marker,text]}, back html, front html, animation)
function sc(n,o,back,front,f){SC[n]=o;const a=document.createElement('div'),b=document.createElement('div');a.className=b.className='sc';a.id='bk_'+n;b.id='fr_'+n;a.style.cssText=`background:${C[o.bg]};color:${C[o.ink||'ink']};z-index:1`;b.style.cssText=`color:${C[o.ink||'ink']};z-index:3`;a.innerHTML='<div class="lit"></div>'+back;if(o.bg=='ink')a.classList.add('dark');b.innerHTML=front;stage.append(a,b);if(f)Q.push(f)}
// torn paper (white collage), comment boxes, and a depth orbit
let seed=7;const RN=()=>(seed=(seed*16807)%2147483647)/2147483647;
function tornP(n=30,k=2.2){const p=[];for(let i=0;i<n;i++)p.push([i/n*100,RN()*k]);for(let i=0;i<n;i++)p.push([100-RN()*k*.6,i/n*100]);for(let i=n;i>0;i--)p.push([i/n*100,100-RN()*k]);for(let i=n;i>0;i--)p.push([RN()*k*.6,i/n*100]);return'polygon('+p.map(q=>q.map(v=>v.toFixed(2)+'%').join(' ')).join()+')'}
const paper=(c,b=12,k=2.2)=>`<div class="torn"><i style="background:#fff;clip-path:${tornP(30,k)}"></i><i style="inset:${b}px;background:${c};clip-path:${tornP(30,k)}"></i></div>`;
const tape=(x,y,r,w=150)=>`<i class="tape" style="left:${x}px;top:${y}px;width:${w}px;height:44px;transform:rotate(${r}deg)"></i>`;
const ava=(who,s=76)=>who=='PO'?face(s,'#e4d6ff'):`<i style="width:${s}px;height:${s}px;border-radius:50%;background:${C.ink};color:#fff;display:grid;place-items:center;font:800 ${s*.42}px Bri;font-style:normal;flex:none">${who[0]}</i>`;
const cmt=(cls,who,txt,bg,fg,fs=44,me=0,st='')=>`<div class="cmt ${me?'me':''} ${cls}" style="${st}">${ava(who)}<div class="cb" style="background:${bg};color:${fg}"><small>${who}</small><div style="font:700 ${fs}px/1.2 Han">${txt}</div></div></div>`;
// items circle a centre; the near side is larger and drawn on top
function orbit(n,els,cx,cy,rx,ry,sp,t0,o={}){HK(n,t=>{const e=$$(els),N=e.length;e.forEach((x,i)=>{const a=i/N*6.2832+(o.a||-1.6)+(t-t0)*sp,d=(Math.sin(a)+1)/2;x.style.transform=`translate(${cx+Math.cos(a)*rx}px,${cy+Math.sin(a)*ry+Math.cos(a)*(o.tilt||0)}px) translate(-50%,-50%) scale(${.8+.32*d})`;x.style.zIndex=Math.round(d*20)})})}
