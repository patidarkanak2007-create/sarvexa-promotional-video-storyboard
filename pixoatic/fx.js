// energy layer: film time -> scene time, beat camera, impacts, bursts, equaliser
let TM,BD;
const interp=(x,a,b)=>{let i=1;while(i<a.length-1&&x>a[i])i++;return b[i-1]+(x-a[i-1])/(a[i]-a[i-1])*(b[i]-b[i-1])};
const warp=o=>interp(o,TM.B,TM.S),unwarp=t=>interp(t,TM.S,TM.B);
// impacts: [scene time, strength, element to burst from]
const HIT=window.HT||[[1.12,.5],[2.0,1,'#n1 .hl'],[4.05,1,'#h2 .hl'],[8.95,.5,'#t31'],[9.85,.6,'#h31 .hl'],[11.9,.6,'#h32 .hl'],[15.85,.8,'#h4 .hl'],[17.7,.4],[19.1,.5,'#d43'],[20.1,.4],[21,.5],[24.65,.8,'#h5 .hl'],[24.95,.5],[25.35,.5],[26.95,.6],[27.7,.6],[29.95,1,'#cl5'],[33.65,.8,'#h6 .hl'],[36.1,.6,'#v6'],[38.98,.7,'#wb0'],[40.55,.8,'#wb1'],[42,.8,'#wb2'],[43.75,.9,'#h7b .hl'],[48.35,.8,'#h8 .hl'],[48.95,.4],[49.5,.7,'#s82'],[55,.8,'#h9 .hl'],[57.8,1.2,'#bk9'],[59.5,.6,'#f9 .hl'],[62.65,.8,'#h10 .hl'],[63.7,.5],[65.95,.8,'#hd0'],[67.15,.8,'#hd1'],[71.15,.8,'#h11b .hl'],[73.2,.5],[77.6,1,'#h12 .hl'],[78.65,1.1,'#lc12']];
const fxc=document.createElement('canvas');const DP=devicePixelRatio||1;fxc.width=1920*DP;fxc.height=1080*DP;fxc.style.cssText='position:absolute;inset:0;width:1920px;height:1080px;z-index:40;pointer-events:none';const fg=fxc.getContext('2d');fg.scale(DP,DP);
const rnd=(i,j)=>{const x=Math.sin(i*127.1+j*311.7)*43758.5453;return x-Math.floor(x)};
const EQ={};
function eqInit(){for(let n=1;n<S.length;n++){const c=document.createElement('canvas');c.width=1920*DP;c.height=300*DP;c.style.cssText='width:1920px;height:300px;position:absolute;left:0;bottom:0;pointer-events:none';const s=$('#s'+n);s.insertBefore(c,s.children[1]);EQ[n]=c.getContext('2d');EQ[n].scale(DP,DP)}}
function eq(n,o,ink){const g=EQ[n],a=BD[Math.min(BD.length-1,Math.floor(o*30))],b=BD[Math.min(BD.length-1,Math.floor(o*30)+1)],f=o*30%1;g.clearRect(0,0,1920,300);g.fillStyle=ink?'rgba(120,145,255,.34)':'rgba(10,18,242,.10)';
 for(let i=0;i<64;i++){const k=i<32?31-i:i-32,h=8+mix(a[k],b[k],f)/99*(150-Math.abs(i-31.5)*-3);g.beginPath();g.roundRect(i*30+4,300-h,22,h+20,8);g.fill()}}
const beatK=o=>{const p=o/TM.beat,b=Math.floor(p),f=p-b;return Math.exp(-5.5*f)*(b%4==0?1:.6)};
function cam(n,o){ // continuous push + beat kick + shake + cut punch
 const a=TM.B[n-1],b=TM.B[n],q=cl((o-a)/(b-a)),dir=n%2?1:-1,paper=n%2==0;let x=dir*mix(-9,9,q),y=mix(5,-5,q),r=dir*mix(-.3,.3,q),s=1.006+.026*q+.009*beatK(o);
 for(const [t,k] of HIT){const d=o-unwarp(t);if(d>=0&&d<.4){const e=k*Math.exp(-d*11);x+=Math.sin(d*95+t)*13*e;y+=Math.cos(d*83+t*2)*11*e;r+=Math.sin(d*70)*.35*e;s+=.022*e}}
 if(paper)s+=.16*Math.exp(-Math.max(0,o-a)*7);
 return `translate(${x.toFixed(2)}px,${y.toFixed(2)}px) rotate(${r.toFixed(3)}deg) scale(${s.toFixed(4)})`}
function overlay(o,n){fg.clearRect(0,0,1920,1080);const st=stage.getBoundingClientRect();
 HIT.forEach(([t,k,sel],i)=>{const d=o-unwarp(t);if(!sel||d<0||d>.75)return;const e=$(sel);if(!e)throw Error('no '+sel);const b=e.getBoundingClientRect();if(!b.width)return;const cx=b.left+b.width/2-st.left,cy=b.top+b.height/2-st.top,ink=n%2,q=d/.75,w=b.width/2+20,h=b.height/2+20;
  const E=eo(q);fg.globalAlpha=(1-q)*.75;fg.lineWidth=10*(1-q)*k+1;fg.strokeStyle=ink?'#ffffff':'#0a12f2';fg.beginPath();fg.roundRect(cx-w-E*70*k,cy-h-E*70*k,2*w+E*140*k,2*h+E*140*k,28+E*40);fg.stroke();
  const C=ink?['#ffc23d','#fff','#a9b8ff']:['#0a12f2','#ffc23d','#070a3c','#b9ccff'];
  for(let j=0;j<26;j++){const an=(j+rnd(i,j))/26*6.283,ex=Math.cos(an),ey=Math.sin(an),m=Math.min(w/Math.abs(ex||.01),h/Math.abs(ey||.01)),R=m+E*(110+rnd(j,i)*250)*k,px=cx+ex*R,py=cy+ey*R+q*q*120,z=(9+rnd(i+3,j)*20)*(1-q*.6);
   fg.globalAlpha=Math.min(1,(1-q)*2.2);fg.fillStyle=C[j%C.length];fg.save();fg.translate(px,py);
   if(ink&&j%2){fg.rotate(an);fg.fillRect(-z*2*(1-q),-2.5,z*4*(1-q)+2,5)}else{fg.rotate(an+q*9*(rnd(j,2)-.5));fg.fillRect(-z/2,-z/3,z,z*.66)}fg.restore()}});
 // speed lines + short light pop on cuts
 for(let c=1;c<TM.B.length-1;c++){const d=o-TM.B[c],ink=c%2==0;if(d<-.05||d>.45)continue;const q=cl((d+.05)/.5);if(ink)for(let j=0;j<70;j++){const an=rnd(c,j)*6.283,r0=430+rnd(j,c)*500+q*900,l=(120+rnd(j,7)*260)*(1-q);fg.globalAlpha=.55*(1-q);fg.strokeStyle=j%5?'#fff':'#ffc23d';fg.lineWidth=2+rnd(j,3)*4;fg.beginPath();fg.moveTo(960+Math.cos(an)*r0,540+Math.sin(an)*r0*.7);fg.lineTo(960+Math.cos(an)*(r0+l),540+Math.sin(an)*(r0+l)*.7);fg.stroke()}
  if(d>=0){fg.globalAlpha=.28*Math.exp(-d*12);fg.fillStyle='#fff';fg.fillRect(0,0,1920,1080)}}
 fg.globalAlpha=1}
