// Text badalne ke baad: node build.js
const fs=require('fs'),{chromium}=require('playwright');
// node build.js [5x7] [hinglish]
const HI=process.argv.includes('hinglish'),TALL=process.argv.includes('5x7'),HT=TALL?1512:1350;
const HANDLE='@pixelrisemedia2026',NAME='PixelRise Media',COL='#62ccff',INK='#0d0f16';
const box=(x,y,w,h,s,t='')=>`<div class="a d" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;${s}">${t}</div>`;
const hl=t=>`<span class="hl"><svg viewBox="0 0 300 80" preserveAspectRatio="none"><path d="M10 10 L272 3 L270 9 L294 12 L289 34 L299 40 L296 72 L30 78 L32 72 L4 70 L9 44 L1 38Z" fill="${COL}"/></svg><b>${t}</b></span>`;
const svg=(b,sw=9)=>`<svg class="a d" style="left:0;top:0" width="1080" height="1350" fill="none" stroke="${INK}" stroke-width="${sw}" stroke-linecap="round" stroke-linejoin="round">${b}</svg>`;
const out=(c,r)=>[0,45,90,135,180,225,270,315].map(d=>`drop-shadow(${(r*Math.cos(d*Math.PI/180)).toFixed(1)}px ${(r*Math.sin(d*Math.PI/180)).toFixed(1)}px 0 ${c})`).join(' ');
const pic=(f,x,y,w,o={})=>`<img class="a d" src="${f}" style="left:${x}px;top:${y}px;width:${w}px;filter:${o.bw?'grayscale(1) contrast(1.12) ':''}${o.o?out(o.o,4):'drop-shadow(10px 10px 14px rgba(0,0,0,.22))'};${o.flip?'transform:scaleX(-1)':''}">`;
const H=(y,s,t)=>`<div class="a h" style="top:${y}px;font-size:${s}px">${t}</div>`,Sb=(y,s,t)=>`<div class="a s" style="top:${y}px;font-size:${s}px">${t}</div>`;
const list=(y,a)=>`<div class="a s" style="top:${y}px;font-size:43px;line-height:1.52">${a.map(t=>`<div>•&ensp;${t}</div>`).join('')}</div>`;
const share=`<div class="a f" style="left:60px">Share it <svg width="50" height="42" viewBox="0 0 24 20"><path d="M14 0 L24 8.5 L14 17 V12 C7 12 3 14 0 20 C0 11 5 5 14 5Z" fill="${INK}"/></svg></div>`,
save=`<div class="a f" style="right:60px">Save it <svg width="30" height="40" viewBox="0 0 15 20"><path d="M0 0 H15 V20 L7.5 13.5 L0 20Z" fill="${INK}"/></svg></div>`;
const laptop=(x,y,k)=>`<g transform="translate(${x} ${y}) scale(${k})"><rect x="30" y="0" width="240" height="160" rx="14" fill="#fff"/><path d="M0 184 H300 L282 206 H18Z" fill="${COL}"/><path d="M112 52 L82 80 L112 108 M188 52 L218 80 L188 108 M162 42 L138 118"/></g>`;
const bulb=(x,y,k)=>`<g transform="translate(${x} ${y}) scale(${k})"><path d="M45 130 C45 100 10 95 10 55 A50 50 0 0 1 110 55 C110 95 75 100 75 130Z" fill="#ffd84d"/><path d="M45 148 H75 M50 164 H70"/></g>`;
const burst=d=>svg(`<path d="${d}"/>`);
const slides={
1:H(196,92,`Why Some ${hl('Brands')} Grow<br>Fast`)+Sb(408,50,'(And Others Stay Stuck)')
 +svg(`<path d="M150 510 C160 690 260 830 420 870"/><path d="M372 822 L424 871 L362 902"/>`,11)+pic('person.png',440,560,700,{bw:1,o:COL})+share,
2:H(196,88,`Fast-Growing ${hl('Brands:')}`)+list(306,['Clear Brand Positioning','Strong Online Presence','Consistent Messaging','Focus on Value, Not Just Sales'])
 +burst('M330 758 L398 794 M306 858 L382 864 M392 674 L436 734 M742 758 L812 710 M766 848 L846 830 M690 698 L724 634')+pic('person.png',360,696,510)+share+save,
3:H(196,88,`Stuck ${hl('Brands:')}`)+list(306,['No Strategy, Just Random Posting','Inconsistent Branding','Ignoring Audience Needs','Only Selling, No Value'])
 +svg(`<path d="M150 640 C140 800 230 910 380 950"/><path d="M330 904 L384 951 L320 978"/><g transform="translate(170 1010) rotate(8)"><path d="M0 50 L45 0 H125 L170 50 V190 H0Z" fill="#fff"/><path d="M0 150 H170"/><circle cx="85" cy="44" r="14"/><path d="M85 44 C120 -40 210 -30 214 40"/></g>`)+pic('person-half.png',470,750,610,{bw:1,flip:1})+share+save.replace('class="a f"','class="a f w"'),
4:H(196,88,`Growth Is ${hl('Not Luck,')} It’s<br>Strategy`)+Sb(396,46,'The right approach changes<br>everything.')
 +svg(`<g transform="translate(76 700)"><rect x="0" y="16" width="220" height="250" rx="16" fill="#fff"/><rect x="66" y="0" width="88" height="34" rx="8" fill="${COL}"/><path d="M34 222 H188 M52 222 V170 H78 V222 M98 222 V136 H124 V222 M144 222 V96 H170 V222" /><path d="M34 84 H110"/></g><path d="M230 670 C270 600 390 566 520 584"/><path d="M482 546 L526 585 L476 616"/>`+bulb(850,900,1.25)+`<path d="M900 700 H1020 V790 H960 L934 820 V790 H900Z" fill="#8fe0a0"/><path d="M924 730 H996 M924 758 H980"/><path d="M760 760 H880 V850 H846 L820 880 V850 H760Z" fill="#ff8a8a"/><path d="M784 790 H856 M784 818 H840"/>`,8)
 +box(560,526,470,120,`font:108px bg;letter-spacing:4px;color:#fff;-webkit-text-stroke:5px ${INK};paint-order:stroke fill;text-shadow:3px 3px 0 ${INK},6px 6px 0 ${INK},9px 9px 0 ${INK},12px 12px 0 ${INK};transform:rotate(-3deg)`,'STRATEGY')+pic('person.png',376,690,420)+share+save,
5:H(200,HI?75:79,`Ready to scale your ${hl('brand?')}`)
 +svg(`<circle cx="930" cy="330" r="12" fill="${INK}"/><path d="M930 330 C1040 440 1040 640 940 730 C870 786 790 770 806 716 C822 670 894 706 862 780 C842 826 790 852 740 862"/><path d="M790 820 L736 863 L802 882"/><path d="M92 648 L142 700 M190 580 L214 646 M46 750 L112 768"/>`)
 +svg(`<circle cx="535" cy="470" r="44" fill="#a9ecb8" stroke="none" opacity=".7"/><circle cx="765" cy="470" r="44" fill="#ffb3d4" stroke="none" opacity=".7"/><path d="M650 350 V590 M596 604 H704 M535 392 H610 L628 372 H672 L690 392 H765 M535 392 L490 492 M535 392 L580 492 M765 392 L720 492 M765 392 L810 492"/><path d="M482 492 H588 C580 530 490 530 482 492Z M712 492 H818 C810 530 720 530 712 492Z" fill="${INK}"/>`,7)
 +pic('person-half.png',0,660,670)+save};
if(HI){const tr=[
[1,`Why Some ${hl('Brands')} Grow<br>Fast`,`Kuch ${hl('Brands')} Tezi Se<br>Kyun Badhte Hain?`],[1,'(And Others Stay Stuck)','(Aur baaki wahin atke rehte hain)'],
[2,`Fast-Growing ${hl('Brands:')}`,`Badhne Wale ${hl('Brands:')}`],[2,'Clear Brand Positioning','Brand ki saaf pehchaan'],[2,'Strong Online Presence','Online strong presence'],[2,'Consistent Messaging','Har jagah ek hi message'],[2,'Focus on Value, Not Just Sales','Sirf sales nahi, value par focus'],
[3,`Stuck ${hl('Brands:')}`,`Atke Hue ${hl('Brands:')}`],[3,'No Strategy, Just Random Posting','Plan nahi, bas random posting'],[3,'Inconsistent Branding','Baar baar badalti branding'],[3,'Ignoring Audience Needs','Audience ki zaroorat bhoolna'],[3,'Only Selling, No Value','Sirf bechna, value kuch nahi'],
[4,`Growth Is ${hl('Not Luck,')} It’s<br>Strategy`,`Growth ${hl('Kismat Nahi,')}<br>Strategy Hai`],[4,'The right approach changes<br>everything.','Sahi tareeka sab kuch<br>badal deta hai.'],
[5,`Ready to scale your ${hl('brand?')}`,`Apna brand ${hl('grow')} karna hai?`]];
for(const[n,a,b]of tr){if(!slides[n].includes(a))throw Error('text nahi mila: '+a);slides[n]=slides[n].replace(a,b)}
for(const n in slides)slides[n]=slides[n].replace('Share it <','Share karo <').replace('Save it <','Save karo <')}
const css=`@font-face{font-family:ls;src:url(fonts/ls.woff2)}@font-face{font-family:m;font-weight:400;src:url(fonts/m4.woff2)}@font-face{font-family:m;font-weight:600;src:url(fonts/m6.woff2)}@font-face{font-family:bg;src:url(fonts/bg.woff2)}*{margin:0;box-sizing:border-box}
${TALL?'.h{margin-top:36px}.s{margin-top:60px}.d{margin-top:162px}':''}svg{overflow:visible}body{width:1080px;height:${HT}px;position:relative;overflow:hidden;color:${INK};background:linear-gradient(#dfe1e5 2px,transparent 2px) 0 40px/90px 90px,linear-gradient(90deg,#dfe1e5 2px,transparent 2px) 44px 0/90px 90px,#fcfcfc}
.a{position:absolute}.h{left:60px;font-family:ls;font-weight:700;line-height:1.08;letter-spacing:-.015em;white-space:nowrap}.s{left:62px;font-family:m;line-height:1.3;white-space:nowrap}
.hl{position:relative;display:inline-block;padding:0 14px;margin:0 -6px}.hl svg{position:absolute;left:0;top:-6%;width:100%;height:100%}.hl b{position:relative}
.f{bottom:50px;font:600 40px m;display:flex;align-items:center;gap:16px}.w{background:#fcfcfc;padding:10px 18px;border-radius:14px;margin:0 -18px -10px 0}`;
const head=`<div class="a" style="left:54px;top:44px;display:flex;align-items:center;gap:18px"><div style="width:96px;height:96px;border-radius:50%;background:#fff;border:3px solid ${COL};display:grid;place-items:center"><img src="mark.png" style="width:66px"></div><div><div style="font:600 32px/1.2 m">${HANDLE}</div><div style="font:400 26px/1.3 m">${NAME} | Digital Marketing Agency</div></div></div><svg class="a" style="right:0;top:0" width="250" height="170" fill="none" stroke="${COL}" stroke-width="8" stroke-linecap="round"><path d="M20 56 L82 -8 M56 112 L166 -8 M112 150 L250 4 M178 160 L256 84 M44 -8 L198 162 M112 -8 L250 134 M182 -8 L256 62"/></svg>`;
(async()=>{const b=await chromium.launch();await Promise.all(Object.entries(slides).map(async([n,h])=>{const f=`${__dirname}/.${n}.html`;fs.writeFileSync(f,`<!doctype html><meta charset=utf-8><style>${css}</style><body>${head}${h}`);const p=await b.newPage({viewport:{width:1080,height:HT}});await p.goto('file://'+f);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${__dirname}/../brand-growth-${HI?'hinglish-':''}${TALL?'5x7-':''}${n}.png`});fs.unlinkSync(f)}));await b.close()})();
