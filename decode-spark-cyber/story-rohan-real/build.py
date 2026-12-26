import json,re
head=open('v2/index.html').read().split('</style>')[0]
T=json.load(open('v7/tl.json'));CP=json.load(open('v7/cap.json'))
open('v7/index.html','w').write(head+open('v7/page.html').read().replace('@@T@@',json.dumps(T)).replace('@@CP@@',json.dumps(CP)))
