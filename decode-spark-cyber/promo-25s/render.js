// node render.js lang start end out.mp4 | node render.js lang stills t1,t2,.. out-prefix
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
const T={'.js':'text/javascript','.html':'text/html','.jpg':'image/jpeg','.png':'image/png','.woff2':'font/woff2'};
(async()=>{const s=http.createServer((q,r)=>{const f=path.join(__dirname,"p2",decodeURI(q.url.split('?')[0]));fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'content-type':T[path.extname(f)]||'text/plain'});r.end(b)})}).listen(0,'127.0.0.1');await new Promise(r=>s.on('listening',r));
const [L,a,b,o]=process.argv.slice(2),br=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await br.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:+(process.env.DSF||1)});
p.on('pageerror',e=>{console.error('ERR',e.message);process.exit(1)});p.on('console',m=>m.type()=='error'&&console.error(m.text()));
await p.goto(`http://127.0.0.1:${s.address().port}/decode-spark-cyber-25s-preview.html?raw`);await p.waitForFunction('window.ready',null,{timeout:60000});
const shot=async t=>{await p.evaluate(t=>renderAt(t),t);await p.evaluate(()=>Promise.all([...document.images].filter(i=>i.offsetParent).map(i=>i.decode().catch(()=>0))));return p.screenshot({type:'jpeg',quality:95})};
if(a=='stills'){const t0=Date.now(),ts=b.split(',');for(const t of ts)fs.writeFileSync(`${o}${(+t).toFixed(2).padStart(6,'0')}.jpg`,await shot(+t));console.log('ms/frame',(Date.now()-t0)/ts.length)}
else{const f0=Math.round(a*25),f1=Math.round(b*25),ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','25','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',o],{stdio:['pipe','inherit','inherit']});
for(let f=f0;f<f1;f++){const j=await shot(f/25);if(!ff.stdin.write(j))await new Promise(r=>ff.stdin.once('drain',r));if((f-f0)%60==0)console.log(L,f-f0,f1-f0)}ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('DONE',o)}
await br.close();s.close()})()
