// node render.js stills t1,t2 prefix [wide]   |   node render.js start end out.mp4 [4k]
// Nothing after the name: 1080 x 1920. wide: 1920 x 1080. 4k: 3840 x 2160. reel4k: 2160 x 3840.
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
const M={'.js':'text/javascript','.html':'text/html','.jpg':'image/jpeg','.png':'image/png','.svg':'image/svg+xml','.woff2':'font/woff2'};
(async()=>{const s=http.createServer((q,r)=>fs.readFile(path.join(__dirname,path.normalize(decodeURI(q.url.split('?')[0]))),(e,b)=>{r.writeHead(e?404:200,{'content-type':M[path.extname(q.url)]||'text/html','cache-control':'max-age=9999'});r.end(b)})).listen(0,'127.0.0.1');await new Promise(r=>s.on('listening',r));
const [a,b,o,wide]=process.argv.slice(2),br=await chromium.launch(),p=await br.newPage({viewport:wide&&wide!='reel4k'?{width:1920,height:1080}:{width:1080,height:1920},deviceScaleFactor:/4k/.test(wide)?2:1});p.on('pageerror',e=>{console.error('ERR',e.message);process.exit(1)});
await p.goto(`http://127.0.0.1:${s.address().port}/${process.env.PAGE||'index.html'}${wide=='reel4k'?'?k4':wide?'?wide':''}`);await p.waitForFunction('window.ready');
const shot=async t=>{await p.evaluate(t=>renderAt(t),t);return p.screenshot({type:'jpeg',quality:/4k/.test(wide)?93:96})};
if(a=='stills'){const t0=Date.now(),l=b.split(',');for(const t of l)fs.writeFileSync(`${o}${(+t).toFixed(2).padStart(5,'0')}.jpg`,await shot(+t));console.log('ms/frame',(Date.now()-t0)/l.length)}
else{const f0=Math.round(a*30),f1=Math.round(b*30),ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-c:v','libx264','-preset','medium','-threads','1','-crf',/4k/.test(wide)?'19':'15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=in_range=pc:out_range=tv:out_color_matrix=bt709','-color_range','tv',o],{stdio:['pipe','inherit','inherit']});
for(let f=f0;f<f1;f++)if(!ff.stdin.write(await shot(f/30)))await new Promise(r=>ff.stdin.once('drain',r));ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('DONE',o)}
await br.close();s.close()})()
