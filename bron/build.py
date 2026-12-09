import json
h=open('/tmp/app/template.html').read()
k=open('/tmp/app/kennis_full2.json').read()
open('/tmp/app/index.html','w').write(h.replace('/*KENNIS*/',k))
