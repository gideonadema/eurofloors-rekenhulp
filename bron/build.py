import json
h=open('/tmp/app/template.html').read()
k=open('/tmp/app/kennis_full.json').read()
open('/tmp/app/index.html','w').write(h.replace('/*KENNIS*/',k))
