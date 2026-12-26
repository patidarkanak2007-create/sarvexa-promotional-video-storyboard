// node render.js stills 0,1.5 prefix | node render.js part n   (S=2 gives 2160x3840)
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
const T={'.html':'text/html','.jpg':'image/jpeg','.png':'image/png','.woff2':'font/woff2','.json':'application/json'};
(async()=>{const s=http.createServer((q,r)=>fs.readFile(path.join(__dirname,decodeURI(q.url.split('?')[0])),(e,b)=>{r.writeHead(e?404:200,{'content-type':T[path.extname(q.url)]||'text/plain'});r.end(b)})).listen(0,'127.0.0.1');await new Promise(r=>s.on('listening',r));
const [a,b,c]=process.argv.slice(2),br=await chromium.launch(),p=await br.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:+(process.env.S||2)});
p.on('pageerror',e=>{console.error('ERR',e);process.exit(1)});await p.goto(`http://127.0.0.1:${s.address().port}/ad.html`);await p.waitForFunction('window.ready');
const shot=async t=>{await p.evaluate(t=>at(t),t);return p.screenshot({type:'jpeg',quality:96})};
if(a=='stills'){for(const t of b.split(','))fs.writeFileSync(`${c}${(+t).toFixed(2).padStart(5,'0')}.jpg`,await shot(+t))}
else{const f0=Math.floor(1350*a/b),f1=Math.floor(1350*(+a+1)/b),o=`${__dirname}/work/seg${a}.mp4`;
const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-vf','scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-threads','1','-preset','veryfast','-crf','15','-g','30',o],{stdio:['pipe','inherit','inherit']});
for(let f=f0;f<f1;f++){if(!ff.stdin.write(await shot(f/30)))await new Promise(r=>ff.stdin.once('drain',r));if((f-f0)%50==0)console.log(a,f-f0,f1-f0)}ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('DONE',o)}
await br.close();s.close()})()
