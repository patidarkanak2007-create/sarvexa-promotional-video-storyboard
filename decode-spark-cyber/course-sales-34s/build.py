import json
head=open('v2/index.html').read().split('</style>')[0]
open('v9/index.html','w').write(head+open('v9/page.html').read().replace('@@T@@',open('v9/tl.json').read()))
