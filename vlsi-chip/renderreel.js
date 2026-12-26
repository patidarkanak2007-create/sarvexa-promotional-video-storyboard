// node renderreel.js stills t1,t2 | node renderreel.js <f0> <f1> <out.mp4>   (9:16, 2160x3840)
process.env.VP='1';const fs=require('fs'),{spawn}=require('child_process');(async()=>{const[a,b,o]=process.argv.slice(2),{p,close}=await require('./serve')('reel.html');
const shot=async f=>{await p.evaluate(n=>renderAt(n),f/30);return p.screenshot({type:'jpeg',quality:95})};
if(a=='stills'){for(const t of b.split(',')){const f=Math.round(t*30);fs.writeFileSync(`work/st/${String(f).padStart(5,'0')}.jpg`,await shot(f))}}
else{const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-vf','scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709','-c:v','libx264','-threads','2','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o],{stdio:['pipe','inherit','inherit']});
for(let f=+a;f<+b;f++)if(!ff.stdin.write(await shot(f)))await new Promise(r=>ff.stdin.once('drain',r));ff.stdin.end();const c=await new Promise(r=>ff.on('close',r));if(c)process.exit(1);console.log('DONE',o)}await close()})()
