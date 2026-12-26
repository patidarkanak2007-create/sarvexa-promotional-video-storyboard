import base64,json
b=lambda p,m:f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
V=json.load(open('vo.json'));s=open('src.html').read()
cap=json.load(open('cap.json'))
for k,v in {'a':b('font/a.woff2','font/woff2'),'ax':b('font/ax.woff2','font/woff2'),'m':b('font/m.woff2','font/woff2'),'word':b('../web/i/l_word.png','image/png'),'arc':b('../web/i/l_arc.png','image/png'),'star':b('../web/i/l_star.png','image/png'),'VO':json.dumps(V),'CP':json.dumps(cap)}.items():s=s.replace(f'@@{k}@@',v)
open('decode-spark-cyber-25s-preview.html','w').write(s)
