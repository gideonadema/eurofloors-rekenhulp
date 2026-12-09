import json,re
h=open('/tmp/app/template.html').read()
src=open('/tmp/app/index.html').read()
m=re.search(r'const KENNIS=(.*?);\nconst LOGO',src,re.S)
open('/tmp/app/index.html','w').write(h.replace('/*KENNIS*/',m.group(1)))
