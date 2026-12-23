const CAP=['Not another coding agent.','Your newest teammate. Meet PO.',"It takes ownership. Asks when it's blocked. Then picks right back up.",'A bug comes in. PO checks for duplicates, finds the root cause, and proves the fix.','When a reviewer comments, PO fixes the code and replies on the pull request.','It sees your whole system: the code, the tickets, and the reasons behind them.',"GitHub shows what's built. Issue tickets, what's planned. Knowledge base, why.",'PO connects all three into one living knowledge base.','Every root cause and every review feeds back in, so the next ticket starts smarter.',"Across legacy platforms and every customer variant, it's always on.",'And you stay in control.','Every merge and every closure is a human decision.','A new project? Onboarding takes around an hour.','Import it, and PO discovers your repositories and spaces.'];
stage.insertAdjacentHTML('beforeend',`<div id="cap">${CAP.map((c,i)=>`<div id="capt${i}">${c.split(' ').map(w=>`<span>${w}</span>`).join('')}</div>`).join('')}</div>`);
const COL=['#0a12f2','#fff','#070a3c','#ffc23d','#0a12f2','#fff'];
stage.insertAdjacentHTML('beforeend',COL.map((c,i)=>`<div class="strip" id="st${i}" style="left:${i*325-10}px;"><div style="position:absolute;inset:0;background:${c};clip-path:${torn(24,4)}"></div></div>`).join(''));
const toPaper=[2,4,6,8,10,12];
window.renderAt=o=>{const t=warp(o);T.time(t);stage.style.setProperty('--k',beatK(o).toFixed(3));let cur=1;for(let n=1;n<=12;n++)if(t>=S[n-1])cur=n;
 for(let n=1;n<=12;n++){const e=$('#s'+n),a=S[n-1],ink=!toPaper.includes(n),nextInk=n<12&&!toPaper.includes(n+1),on=t>=a&&t<S[n]+(nextInk?.6:0);e.style.display=on?'block':'none';e.style.zIndex=n;
  if(ink&&n>1){const k=eio(pr(t,a,.55));e.style.clipPath=k<1?`inset(${(1-k)*50}% ${(1-k)*50}% ${(1-k)*50}% ${(1-k)*50}% round ${(1-k)*80}px)`:'none'}
  if(on){const k=nextInk?eio(pr(t,S[n],.55)):0;e.style.transform=cam(n,o)+(k?` scale(${1+k*.25})`:'');eq(n,o,ink)}}
 let v=0;for(const n of toPaper){const d=t-S[n-1];if(d>-.42&&d<.55){v=1;COL.forEach((_,i)=>{const o=((i*5)%6)*.022,p=d<.0?1-eo(pr(d,-.42+o,.3)):-eio(pr(d,.02+o,.4));$('#st'+i).style.transform=`translateY(${(i%2?1:-1)*p*1330-90}px)`})}}
 $$('.strip').forEach(e=>e.style.display=v?'block':'none');
 H.forEach(f=>f(t));overlay(o,cur);
 WD.forEach((w,i)=>{const e=$('#capt'+i),a=LN[i][1]-.12,b=Math.min(LN[i][3]+.4,i<13?LN[i+1][1]-.13:99),k=pr(o,a,.16)*(1-pr(o,b-.12,.12));e.style.display=k>0?'flex':'none';e.style.opacity=k;e.style.transform=`translate(-50%,${(1-k)*24}px) scale(${.9+.1*back(k)})`;
  const ws=e.children,f=w.length/ws.length;let last=-1;[...ws].forEach((s,j)=>{if(o>=w[Math.min(w.length-1,Math.floor(j*f))][1]-.05)last=j});[...ws].forEach((s,j)=>s.className=j==last&&o<LN[i][3]?'on now':j<=last?'on':'')});
};
let WD,LN;(async()=>{WD=await(await fetch('vo/words.json')).json();LN=await(await fetch('vo/len.json')).json();TM=await(await fetch('time.json')).json();BD=await(await fetch('bands.json')).json();stage.appendChild(fxc);eqInit();
 await Promise.all(['700 20px Sora','600 20px Manrope','500 20px GM'].map(f=>document.fonts.load(f)));await Promise.all(['lib/wordmark.png','lib/grain.png','lib/po-icon.png','lib/po-logo.png'].map(u=>{const i=new Image;i.src=u;return i.decode()}));
 T.progress(1).progress(0);renderAt(0);window.ready=1})();
