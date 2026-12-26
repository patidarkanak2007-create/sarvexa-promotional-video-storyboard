const {chromium}=require('playwright');(async()=>{const m=process.argv[2],D='/tmp/claude-0/s/524887824351/scratchpad/';const b=await chromium.launch({args:['--allow-file-access-from-files']});
const ts=m=='all'?[...Array(1637).keys()].map(i=>[i/24,D+'out/fin4/'+String(i).padStart(4,'0')+'.jpg']):process.argv[3].split(',').map(t=>[+t,D+'out/st4/'+t+'.png']);
require('fs').mkdirSync(D+'out/fin4',{recursive:true});require('fs').mkdirSync(D+'out/st4',{recursive:true});
await Promise.all([0,1,2,3].map(async w=>{const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:m=='all'?2:1});p.on('pageerror',e=>console.log(e.message));await p.goto('file://'+D+'web/edit2.html');await p.evaluate(()=>document.fonts.load('600 20px Sora').then(()=>document.fonts.load('600 20px PJ')));
for(let i=w;i<ts.length;i+=4){await p.evaluate(t=>draw(t),ts[i][0]);await p.screenshot({path:ts[i][1],...(m=='all'?{type:'jpeg',quality:93}:{})})}
const x=await p.evaluate(()=>window.miss||[]);if(x.length)console.log('MISSING',[...new Set(x)].slice(0,4))}));await b.close()})()
