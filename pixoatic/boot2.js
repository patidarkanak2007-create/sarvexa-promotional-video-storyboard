stage.insertAdjacentHTML('beforeend',`<div id="cap">${T2.L.map((l,i)=>`<div id="capt${i}">${l[3].split(' ').map(w=>`<span>${w}</span>`).join('')}</div>`).join('')}</div>`);
const COL=['#0a12f2','#fff','#070a3c','#ffc23d','#0a12f2','#fff'],NS=S.length-1,paperN=n=>n%2==0;
stage.insertAdjacentHTML('beforeend',COL.map((c,i)=>`<div class="strip" id="st${i}" style="left:${i*325-10}px;"><div style="position:absolute;inset:0;background:${c};clip-path:${torn(24,4)}"></div></div>`).join(''));
window.renderAt=t=>{T.time(t);stage.style.setProperty('--k',beatK(t).toFixed(3));let cur=1;for(let n=1;n<=NS;n++)if(t>=S[n-1])cur=n;
 for(let n=1;n<=NS;n++){const e=$('#s'+n),a=S[n-1],ink=!paperN(n),ni=n<NS&&paperN(n),on=t>=a&&t<S[n]+(ni?.6:0)||(n==NS&&t>=a);if(e.style.display!=(on?'block':'none'))e.style.display=on?'block':'none';e.style.zIndex=n;
  if(ink&&n>1){const k=eio(pr(t,a,.55));e.style.clipPath=k<1?`inset(${(1-k)*50}% ${(1-k)*50}% ${(1-k)*50}% ${(1-k)*50}% round ${(1-k)*80}px)`:'none'}
  if(on){const k=ni?eio(pr(t,S[n],.55)):0;e.style.transform=cam(n,t)+(k?` scale(${1+k*.25})`:'');eq(n,t,ink)}}
 let v=0;for(let n=1;n<=NS;n++){if(!paperN(n)&&n>1)continue;const d=t-S[n-1];if(d>-.42&&d<.55){v=1;COL.forEach((_,i)=>{const o=((i*5)%6)*.022,p=d<0?1-eo(pr(d,-.42+o,.3)):-eio(pr(d,.02+o,.4));$('#st'+i).style.transform=`translateY(${(i%2?1:-1)*p*1330-90}px)`})}}
 $$('.strip').forEach(e=>e.style.display=v?'block':'none');
 H.forEach(f=>f(t));overlay(t,cur);
 T2.L.forEach((l,i)=>{const e=$('#capt'+i),a=l[0]-.12,b=Math.min(l[1]+.4,i<T2.L.length-1?T2.L[i+1][0]-.13:1e9),k=pr(t,a,.16)*(1-pr(t,b-.12,.12));const s=k>0?'flex':'none';if(e.style.display!=s)e.style.display=s;if(k<=0)return;e.style.opacity=k;e.style.transform=`translate(-50%,${(1-k)*24}px) scale(${.9+.1*back(k)})`;
  let last=-1;l[4].forEach((x,j)=>{if(t>=x-.05)last=j});[...e.children].forEach((x,j)=>x.className=j==last&&t<l[1]?'on now':j<=last?'on':'')})};
(async()=>{TM={S,B:S,beat:60/140};BD=await(await fetch('bands2.json')).json();stage.appendChild(fxc);eqInit();
 await Promise.all(['700 20px Sora','600 20px Manrope','800 20px Manrope','500 20px GM'].map(f=>document.fonts.load(f)));await Promise.all(['lib/wordmark.png','lib/grain.png','lib/po-icon.png','lib/po-logo.png'].map(u=>{const i=new Image;i.src=u;return i.decode()}));
 $$('.sc').forEach(e=>e.style.display='block');T.progress(1);LAY.forEach(f=>f());T.progress(0);renderAt(0);window.ready=1})();
