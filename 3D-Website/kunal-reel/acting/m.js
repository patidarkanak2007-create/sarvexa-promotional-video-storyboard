// node m.js w/n outdir scale all|frames : every frame of the reel that has no speaking person in it
const{chromium}=require('playwright'),fs=require('fs');(async()=>{const[w,n]=process.argv[2].split('/').map(Number),O=process.argv[3],R=__dirname,C=JSON.parse(fs.readFileSync(R+'/cut.json'));fs.mkdirSync(O,{recursive:true});
const b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:+process.argv[4]});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+R+'/m.html');await p.evaluate(c=>{C=c;return Promise.all(['800 60px Sora','italic 60px IS','40px JB'].map(f=>document.fonts.load(f)))},C);
const L=process.argv[5]=='all'?[...Array(C.N).keys()].filter(i=>i%n==w):process.argv.slice(5).map(Number);
for(const i of L)if(await p.evaluate(i=>draw(i),i))await p.screenshot({path:`${O}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:93});await b.close();console.log('MID',w)})()
