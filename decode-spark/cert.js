// node cert.js <main|end> <first> <last> <step> -> work/ct/<mode>NNN.jpg
const fs=require('fs');(async()=>{const mo=process.argv[2],[a,b,st]=process.argv.slice(3).map(Number);fs.mkdirSync('work/ct',{recursive:true});const{p,close}=await require('./serve')('cert.html');
for(let f=a;f<b;f+=st){await p.evaluate(([t,m])=>renderAt(t,m),[f/30,mo]);fs.writeFileSync(`work/ct/${mo}${String(f).padStart(3,'0')}.jpg`,await p.screenshot({type:'jpeg',quality:95}))}await close()})()
