// node render.js stills 1,2,3 prefix | node render.js start end out.mp4   (FPS, S = device scale)
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
const M={'.js':'text/javascript','.html':'text/html','.css':'text/css','.png':'image/png','.woff2':'font/woff2','.json':'application/json'};
(async()=>{const s=http.createServer((q,r)=>{const f=path.join(__dirname,decodeURI(q.url.split('?')[0]));fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'content-type':M[path.extname(f)]||'text/plain'});r.end(b)})}).listen(0,'127.0.0.1');await new Promise(r=>s.on('listening',r));
const [a,b,o]=process.argv.slice(2),F=+(process.env.FPS||30),br=await chromium.launch({args:['--force-gpu-mem-available-mb=6000']})/* default limit drops tiles */,p=await br.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:+(process.env.S||1)});
p.on('pageerror',e=>{console.error('ERR',e.stack);process.exit(1)});p.on('console',m=>['error','warning'].includes(m.type())&&console.error(m.text()));
await p.goto(`http://127.0.0.1:${s.address().port}/index.html`);await p.waitForFunction('window.ready',null,{timeout:30000});
const jw=b=>{for(let i=2;i<b.length;){const m=b[i+1];if(m>=0xc0&&m<=0xc2)return b.readUInt16BE(i+7);i+=2+b.readUInt16BE(i+2)}};
const cdp=await p.context().newCDPSession(p),shot=async t=>{await p.evaluate(t=>renderAt(t),t);const j=Buffer.from((await cdp.send('Page.captureScreenshot',{format:'jpeg',quality:96,optimizeForSpeed:true,clip:{x:0,y:0,width:1920,height:1080,scale:+(process.env.S||1)}})).data,'base64');if(jw(j)!==1920*(process.env.S||1)){console.error('ERR frame width',jw(j));process.exit(1)}return j};
if(a=='stills'){const t0=Date.now(),ts=b.split(',');for(const t of ts)fs.writeFileSync(`${o}${(+t).toFixed(2).padStart(5,'0')}.jpg`,await shot(+t));console.log('ms/frame',(Date.now()-t0)/ts.length)}
else{const f0=Math.round(a*F),f1=Math.round(b*F),ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate',F,'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','1','-preset','veryfast','-crf',process.env.CRF||'15','-pix_fmt','yuv420p',o],{stdio:['pipe','inherit','inherit']});
for(let f=f0;f<f1;f++){const j=await shot(f/F);if(!ff.stdin.write(j))await new Promise(r=>ff.stdin.once('drain',r))}ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('DONE',o)}
await br.close();s.close()})()
