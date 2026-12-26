import json,re
head=open('v2/index.html').read().split('</style>')[0]
T=json.load(open('v4/tl.json'));CP=json.load(open('v4/cap.json'))
open('v4/index.html','w').write(head+open('v4/page.html').read().replace('@@T@@',json.dumps(T)).replace('@@CP@@',json.dumps(CP)))
