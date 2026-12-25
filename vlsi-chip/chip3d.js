// node chip3d.js <first> <last> <step>  -> work/3d/NNN.jpg (+ .json label anchors)
const fs=require('fs');(async()=>{const[a,b,st]=process.argv.slice(2).map(Number);fs.mkdirSync('work/3d',{recursive:true});const{p,close}=await require('./serve')('chip3d.html');
for(let f=a;f<b;f+=st){const o=await p.evaluate(t=>renderAt(t),f/30);const n='work/3d/'+String(f).padStart(3,'0');fs.writeFileSync(n+'.jpg',await p.screenshot({type:'jpeg',quality:95}));fs.writeFileSync(n+'.json',JSON.stringify(o))}await close()})()
