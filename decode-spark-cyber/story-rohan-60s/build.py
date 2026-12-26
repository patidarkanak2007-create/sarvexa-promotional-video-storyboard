import json,re
head=open('v2/index.html').read().split('</style>')[0]
T=json.load(open('v3/tl.json'));CP=json.load(open('v3/cap.json'))
open('v3/index.html','w').write(head+open('v3/page.html').read().replace('@@T@@',json.dumps(T)).replace('@@CP@@',json.dumps(CP)))
