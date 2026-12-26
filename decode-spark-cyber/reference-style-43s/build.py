import json
head=open('v2/index.html').read().split('</style>')[0]
open('v10/index.html','w').write(head+open('v10/page.html').read().replace('@@T@@',open('v10/tl.json').read()))
