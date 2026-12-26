const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
const TT={'.js':'text/javascript','.html':'text/html','.jpg':'image/jpeg','.png':'image/png','.woff2':'font/woff2','.json':'application/json'},R=path.join(__dirname,'w12');
(async()=>{const s=http.createServer((q,r)=>{const f=path.join(R,decodeURI(q.url.split('?')[0]));fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'content-type':TT[path.extname(f)]||'text/plain'});r.end(b)})}).listen(0,'127.0.0.1');await new Promise(r=>s.on('listening',r));
const [m,b,o]=process.argv.slice(2),br=await chromium.launch(),p=await br.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:+(process.env.DS||1)});
p.on('pageerror',e=>console.error('ERR',e.message));p.on('console',m=>m.type()=='error'&&console.error(m.text()));
await p.goto(`http://127.0.0.1:${s.address().port}/index.html`);await p.waitForFunction('window.ready',null,{timeout:60000});
const shot=async t=>{await p.evaluate(t=>renderAt(t),t);return p.screenshot({type:'jpeg',quality:97})};
if(m=='stills'){const t0=Date.now(),ts=b.split(',');for(const t of ts)fs.writeFileSync(`${o}${(+t).toFixed(2).padStart(5,'0')}.jpg`,await shot(+t));console.log('ms/frame',(Date.now()-t0)/ts.length)}
else{const[f0,f1]=b.split('-').map(Number),ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','24','-i','-','-c:v','libx264','-threads','2','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',o],{stdio:['pipe','inherit','inherit']});
for(let f=f0;f<f1;f++){const j=await shot(f/24);if(!ff.stdin.write(j))await new Promise(r=>ff.stdin.once('drain',r))}ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('DONE',o)}
await br.close();s.close()})()
