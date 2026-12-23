// long captions are shown in two parts, cut at a sentence or comma
const CP=T2.L.flatMap(l=>{const w=l[3].split(' ');if(l[3].length<82)return[{a:l[0],b:l[1],w,t:l[4]}];let c=0,best=0,bs=1e9,n=0;w.forEach((x,i)=>{n+=x.length+1;if(i<w.length-1&&/[.,?]$/.test(x)){const s=Math.abs(n-l[3].length/2)-(/[.?]$/.test(x)?14:0);if(s<bs){bs=s;best=i+1}}});return[{a:l[0],b:l[4][best]-.02,w:w.slice(0,best),t:l[4].slice(0,best)},{a:l[4][best],b:l[1],w:w.slice(best),t:l[4].slice(best)}]});
// captions, corner logo, the "PO line" transition, and renderAt
stage.insertAdjacentHTML('beforeend',`<div id="logo" class="a" style="left:52px;top:44px;z-index:6">${pix(34)}</div>
<div id="cap" style="z-index:7">${CP.map((l,i)=>`<div id="cp${i}">${l.w.map(w=>`<span>${w}</span>`).join('')}</div>`).join('')}</div>
<svg id="sw" class="a" viewBox="0 0 1920 1080" style="left:0;top:0;width:1920px;height:1080px;z-index:8;display:none"><g><path id="swp" d="M-420 130C500 -60 1500 -40 2020 190C2300 330 2100 520 1500 520C900 520 300 480 -60 640C-300 760 -100 960 500 940C1100 920 1700 900 2500 960" fill="none" stroke-width="540" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1.2"/></g></svg><div id="swf" class="a" style="left:0;top:0;z-index:9;display:none">${face(170)}</div>`);
Q.forEach(f=>f());
const FL=['','translate(1920 0) scale(-1 1)','translate(0 1080) scale(1 -1)','translate(1920 1080) scale(-1 -1)'];
window.renderAt=t=>{T.time(t);let c=0;while(c<NS-1&&t>=S[c+1])c++;
 for(let n=0;n<NS;n++){if(!SC[n])continue;const d=n==c?'block':'none';for(const k of ['bk_','fr_']){const e=$('#'+k+n);if(e.style.display!=d)e.style.display=d}}
 {const l=$('#bk_'+c+'>.lit');if(l)l.style.opacity=pr(t,S[c],.6)}
 H.forEach(f=>f(t));window.gl3(t,c);
 const o=SC[c]||SC[0],P=.6,q=c<NS-1?pr(t,S[c+1]-P,P):0;$('#sw').style.display=$('#swf').style.display=q>0?'block':'none';
 if(q>0){const p=$('#swp'),k=q<.5?2*q*q:1-Math.pow(-2*q+2,2)/2,L=SW||(SW=p.getTotalLength()),z=c%4;p.style.stroke=C[(SC[c+1]||SC[0]).bg];p.style.strokeDashoffset=1-k;p.parentNode.setAttribute('transform',FL[z]);const v=p.getPointAtLength(k*L),x=z%2?1920-v.x:v.x,y=z>1?1080-v.y:v.y;$('#swf').style.transform=`translate(${x-85}px,${y-85}px) rotate(${(z%2?-1:1)*q*300}deg)`}
 $('#logo').style.color=C[o.ink||'ink'];$('#logo').style.display=o.nologo?'none':'block';
 const cap=$('#cap');cap.style.color=C[o.capc||o.ink||'ink'];cap.style.setProperty('--capm',C[(o.cap||['org'])[0]]);cap.style.setProperty('--capk',C[(o.cap||[0,'w'])[1]||'w']);
 CP.forEach((l,i)=>{const e=$('#cp'+i),a=l.a-.1,nx=CP[i+1],b=Math.min(l.b+.45,nx?nx.a-.1:1e9),on=t>=a&&t<b,d=on?'flex':'none';if(e.style.display!=d)e.style.display=d;if(!on)return;e.style.transform=`translateY(${(1-eo(pr(t,a,.25)))*26}px)`;let last=-1;l.t.forEach((x,j)=>{if(t>=x-.05)last=j});[...e.children].forEach((x,j)=>x.className=j==last&&t<l.b+.1?'now':j<=last?'on':'')})};
let SW=0;
(async()=>{await Promise.all(['800 20px Bri','700 20px Han','500 20px GM'].map(f=>document.fonts.load(f)));await Promise.all(['wordmark','po-icon','po-logo'].map(u=>{const i=new Image;i.src=`lib/${u}.png`;return i.decode()}));await window.gl3ready;
 $$('.sc').forEach(e=>e.style.display='block');T.progress(1);T.progress(0);renderAt(0);window.ready=1})();
