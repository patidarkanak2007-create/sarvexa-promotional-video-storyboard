// records the course page in a desktop window with a clock of our own: node pg2.js three.min.js frames
const{chromium}=require('playwright'),fs=require('fs');(async()=>{const D=__dirname+'/',b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']}),p=await b.newPage({viewport:{width:1200,height:760},deviceScaleFactor:1.6}),F=fs.readFileSync(D+'../web/x/fontsource-variable-sora-5.3.1/files/sora-latin-wght-normal.woff2').toString('base64');
await p.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync(process.argv[2]),contentType:'text/javascript'}));await p.route('**/css2*',r=>r.fulfill({contentType:'text/css',body:`@font-face{font-family:Sora;font-weight:100 800;src:url(data:font/woff2;base64,${F})}`}));
await p.addInitScript(()=>{let q=[],T=0;performance.now=()=>T;window.requestAnimationFrame=f=>q.push(f);window.__go=d=>{T+=d;const a=q;q=[];a.forEach(f=>f(T))}});
await p.goto('file://'+D+'../k3/web/decode-spark-unlock-gate.html');await p.waitForTimeout(2500);fs.mkdirSync(D+'pg',{recursive:true});
await p.evaluate(()=>{const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode())if(/^\s*₹\s*(_|$)/.test(n.textContent)){n.parentElement.style.visibility='hidden'}});
for(let i=0;i<32;i++)await p.evaluate(()=>__go(40));
for(let i=0;i<+process.argv[3];i++){await p.evaluate(()=>__go(40));await p.screenshot({path:`${D}pg/${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:92,timeout:60000})}await b.close();console.log('PG')})()
