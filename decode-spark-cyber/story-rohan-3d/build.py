import json,re
head=open('v2/index.html').read().split('</style>')[0]
T=json.load(open('v5/tl.json'));CP=json.load(open('v5/cap.json'))
open('v5/index.html','w').write(head+open('v5/page.html').read().replace('@@T@@',json.dumps(T)).replace('@@ENV@@',open('v5/env.json').read()).replace('@@CP@@',json.dumps(CP)))
