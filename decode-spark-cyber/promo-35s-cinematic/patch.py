import re,json
s=open('p2/src.html').read();V=json.load(open('v2/vo.json'))
def r(a,b,n=1):
    global s
    assert a in s,a;s=s.replace(a,b)
for k,f in(('a','../p2/font/a.woff2'),('ax','../p2/font/ax.woff2'),('m','../p2/font/m.woff2'),('word','i/l_word.png'),('arc','i/l_arc.png'),('star','i/l_star.png')):s=s.replace(f'@@{k}@@',f.replace('../p2/','p2'))
s=s.replace('p2font/','fnt/')
s=s.replace('@@VO@@',open('p2/vo.json').read()).replace('@@CP@@',open('p2/cap.json').read())
TI=V['TI'];END=25+TI
# --- css + new scenes
r('</style>',''' .gl{position:absolute;border-radius:36px;background:linear-gradient(150deg,rgba(190,225,255,.24),rgba(60,110,170,.14) 45%,rgba(120,180,240,.2));backdrop-filter:blur(20px) saturate(1.3);border:2px solid rgba(215,238,255,.42);box-shadow:0 34px 70px rgba(0,8,26,.55),inset 0 2px 0 rgba(255,255,255,.4)}
.ft{position:absolute;left:50%;top:50%;height:1920px;transform:translate(-50%,-50%)}.gr{position:absolute;inset:0;background:rgba(60,110,205,.72);mix-blend-mode:multiply}.vg{position:absolute;inset:0;background:radial-gradient(ellipse 75% 62% at 50% 46%,rgba(5,9,16,.05),rgba(5,9,16,.9)),linear-gradient(180deg,rgba(5,9,16,.75),rgba(5,9,16,0) 42%)}
.o{color:#FF7A1A}#vo2{position:absolute;inset:0;pointer-events:none}</style>''')
r('<div class=sc id=s0>',open('v2/intro.html').read()+'<div class=sc id=s0><div class=a id=lgA style="left:170px;top:900px;width:740px;height:540px"></div><canvas id=ring width=1080 height=1920></canvas>')
# move old footage layer beneath dots
r('<div class=a id=plate','<div class=a id=orb2 style="inset:0"></div><div class=a id=plate')
r('style="left:0;right:0;top:1010px;text-align:center;font-size:124px"','style="left:0;right:0;top:1130px;text-align:center;font-size:108px"')
r('</div></div></div>\n<div id=ui>','</div><div id=fx style="position:absolute;inset:0;z-index:60;pointer-events:none"></div></div></div>\n<div id=ui>')
r('function renderAt(t){t=C(t,0,24.999);','function oldAt(t){t=C(t,0,24.999);')
r('// ---- player',open('v2/intro.js').read().replace('@@V@@',json.dumps(V))+'\n// ---- player')
r('if(t>=25)t=0','if(t>=%s)t=0'%END);r('max=25','max=%s'%END);r("' / 25.0'","' / %s'"%END)
r("[...document.images].map(i=>i.decode())","[...document.images].filter(i=>i.getAttribute('src')).map(i=>i.decode()),...Object.values(FR).flat().map(i=>i.decode())")
import re
m=re.search(r'<canvas[^>]*id=cv[^>]*>',s);assert m;s=s.replace(m.group(0),'''<img class=ft id=bf style="display:none"><div class=a id=bfg style="inset:0;display:none;background:linear-gradient(rgba(6,12,24,.62),rgba(6,12,24,.74))"></div>'''+m.group(0))
open('v2/index.html','w').write(s)
