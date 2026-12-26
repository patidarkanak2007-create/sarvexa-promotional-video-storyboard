// node o.js <w/n> <outdir> <scale> all | frame numbers.  picture = rk/up/%04d.jpg (or the still of the scene when a frame is missing)
const{chromium}=require('playwright'),fs=require('fs');(async()=>{const[w,n]=process.argv[2].split('/').map(Number),O=process.argv[3],sc=+process.argv[4],R=__dirname,C=JSON.parse(fs.readFileSync(R+'/cut.json'));fs.mkdirSync(O,{recursive:true});
const b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:sc});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+R+'/o.html');await p.evaluate(c=>{C=c;return document.fonts.load('800 60px Sora')},C);
const L=process.argv[5]=='all'?[...Array(C.N).keys()].filter(i=>i%n==w):process.argv.slice(5).map(Number);
for(const i of L){let f=`${R}/up/${String(i).padStart(4,'0')}.jpg`;if(!fs.existsSync(f)){const s=C.S.find(s=>i/25<s.t0+s.n/25);f=`${R}/${s.k=='s9'?'s1':s.k}_1.png`}
await p.evaluate(([f,i])=>draw('file://'+f,i),[f,i]);await p.screenshot({path:`${O}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:93})}await b.close();console.log('OVER',w)})()
