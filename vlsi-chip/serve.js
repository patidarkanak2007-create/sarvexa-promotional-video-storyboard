const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const T={'.js':'text/javascript','.html':'text/html','.jpg':'image/jpeg','.png':'image/png','.woff2':'font/woff2','.json':'application/json'};
module.exports=async(page)=>{const s=http.createServer((q,r)=>{const f=path.join(__dirname,path.normalize('/'+decodeURI(q.url.split('?')[0])));fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'content-type':T[path.extname(f)]||'text/plain'});r.end(b)})}).listen(0,'127.0.0.1');await new Promise(r=>s.on('listening',r));
const br=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await br.newPage({viewport:process.env.VP?{width:1080,height:1920}:{width:1920,height:1080},deviceScaleFactor:+(process.env.S||2)});
p.on('pageerror',e=>{console.error('ERR',e.message);process.exit(1)});p.on('console',m=>m.type()=='error'&&console.error(m.text()));
await p.goto(`http://127.0.0.1:${s.address().port}/web/${page}`);await p.waitForFunction('window.ready',null,{timeout:60000});return{p,close:async()=>{await br.close();s.close()}}};
