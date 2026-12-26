import re,os,json
a=open('w5/app.js').read()
def r(x,y):
  global a
  assert x in a,x;a=a.replace(x,y)
i=a.index("nk=0,lk=-9");i=a.rindex("let ",0,i);j=a.index("sy=Math.cos",i);j=a.index(";",j)+1
a=a[:i]+a[j:]
i=a.index(" if(FULL[n]){");j=a.index(" document.querySelectorAll('.v')")
cnt={n:len(os.listdir('w7/v/'+n)) for n in os.listdir('w7/v')}
a=a[:i]+f" const CN={json.dumps(cnt)},SG={{yes:['yes','yes2'],fam:['fam','fam2']}}[n]||[n],sl=(s.b-s.a)/SG.length,si=Math.min(SG.length-1,Math.floor(k/sl)),cn=SG[si],kk=k-Math.ceil(si*sl),lw=n=='end'||n=='fam';"+r'''
 {const i=await load(`v/${cn}/${String(C(1+Math.round(kk*Math.min(.8,(CN[cn]-1)/sl)),1,CN[cn])).padStart(4,'0')}.jpg`),z=1.015+.05*kk/sl+(f>3?.05*(1-out(C(kk/7))):0),h=H*z,oy=lw?470:n=='man'?-260:0;g.fillStyle='#1c0b62';g.fillRect(0,0,W,H);g.save();g.filter='saturate(1.12) contrast(1.05)';g.drawImage(i,540-W*z/2,oy-(h-H)*.3,W*z,h);g.restore();
 const gr=(y0,y1,o)=>{const m=g.createLinearGradient(0,y0,0,y1);m.addColorStop(0,`rgba(28,11,98,${o})`);m.addColorStop(1,'rgba(28,11,98,0)');g.fillStyle=m;g.fillRect(0,Math.min(y0,y1),W,Math.abs(y1-y0))};if(lw){g.fillStyle='#1c0b62';g.fillRect(0,0,W,480);gr(479,680,1)}else gr(0,300,.35);if(n=='man'){g.fillStyle='#1c0b62';g.fillRect(0,1640,W,280);gr(1641,1000,1)}else gr(1920,850,.92)}
'''+a[j:]
r("fl=Math.sin(t*3)*8","fl=0");r("Math.sin(t*3)*1.5","0");r("${-3+Math.sin(t*2)}deg","-2deg");r("rotate(${Math.sin(t*26)*9*Math.max(0,Math.sin(t*4))}deg)","none");r("rotate(${Math.sin(t*40)*1.6*(l%.9<.45)}deg) scale(${1+.03*bt})","none")
a=re.sub(r"if\(n=='think'\)\{.*?\n","if(n=='think')[0,1,2].forEach(i=>{const q=i?back(P(t,w[0][i]-.05,.2)):1;css($('h'+i),{opacity:C(q*3),transform:`scale(${.5+.5*q})`})});\n",a,count=1)
i=a.index(" const ix=CFG.sh.indexOf(s)");j=a.index("}\ndocument.fonts",i);a=a[:i]+" css($('fl'),{opacity:0})"+a[j:]
a=a.replace("(1+.03*bt)","1").replace("${1+.03*bt}","1").replace("*(1+.04*bt*(z>=1))","")
r("if(n=='yes')confetti(q2,t,T+.05,70);","")
open('w7/app.js','w').write(a)
h=open('w5/index.html').read()
def q(x,y):
  global h
  assert x in h,x;h=h.replace(x,y)
SH='text-shadow:0 8px 40px rgba(10,0,50,.7);'
q('id="g0" style="left:0;right:0;top:225px','id="g0" style="'+SH+'left:0;right:0;top:900px')
q('left:400px;top:250px;width:620px;height:560px;text-align:center;padding-top:44px','left:230px;top:880px;width:620px;height:520px;text-align:center;padding-top:40px')
q('id="g3" style="left:90px;top:300px','id="g3" style="left:90px;top:1080px');q('id="g4" style="left:60px;top:270px','id="g4" style="left:60px;top:860px')
q('id="g6" style="left:60px;top:300px','id="g6" style="left:60px;top:1110px');q('left:545px;top:572px','left:540px;top:1080px')
q('id="g8" style="left:0;right:0;top:270px','id="g8" style="'+SH+'left:0;right:0;top:980px')
q('id="g9" style="left:60px;top:290px','id="g9" style="left:60px;top:840px');q('left:690px;top:610px;width:340px','left:690px;top:1160px;width:340px')
q('id="g10" style="left:60px;top:300px','id="g10" style="left:60px;top:960px');q('id="g11" style="left:60px;top:290px','id="g11" style="left:60px;top:970px');q('id="g12" style="left:60px;right:60px;top:300px','id="g12" style="'+SH+'left:60px;right:60px;top:1000px')
q('id="nu"','id="nu"');h=h.replace('letter-spacing:-.03em;','letter-spacing:-.03em;text-shadow:none;')
open('w7/index.html','w').write(h)
