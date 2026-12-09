import json,re,urllib.parse
s=open('/tmp/app/index.html').read()
K=json.loads(re.search(r'const KENNIS=(.*?);\nconst LOGO',s,re.S).group(1))
# remove old Arturo/Quartzline entries from 'overig' brands
for b in list(K):
    if 'arturo' in b.lower() or 'quartzline' in b.lower() or 'soprema' in b.lower(): del K[b]
V='/mnt/project-files/vloeren/'
ar=[]
for line in open(V+'arturo-raw.txt'):
    c=line.rstrip('\n').split('|')
    if len(c)<8: continue
    name,pid,desc,verb,pk,meng,kl=c[:7]
    links=[{'l':'Productpagina','u':f'https://nl.arturoflooring.com/detail/product/{pid}/'}]
    note=[]
    for x in c[7:]:
        x=x.strip()
        if not x: continue
        t,u=x.split(' ',1)
        lab={'TDS':'TM-blad','VIB':'VIB (A+B)','DOP':'Prestatieverklaring','KLEUR':'Kleurenkaart','APPL':'Applicatierichtlijn'}[t]
        links.append({'l':lab,'u':u.strip()})
    if not any(l['l'].startswith('VIB') for l in links): note.append('VIB-blad niet online: opvragen bij Arturo')
    ar.append({'n':'Arturo '+name,'g':desc+(' · verbruik '+verb if verb and verb!='-' else '')+(' · '+pk if pk and pk!='-' else ''),'k':links,'x':'; '.join(note)})
K['Arturo (Uzin Utz)']=ar
B='https://www.quartzline.nl/datasheets/download/'
q=[];V2={}
for line in open(V+'quartzline-raw.txt'):
    line=line.rstrip('\n')
    if line.startswith('#V '):
        c=line[3:].split('|');V2[c[0]]=c;continue
    if line.startswith('#') or not line.strip(): continue
    c=line.split('|')
    name,g,tds,va,vb,dop=(c+['']*6)[:6]
    enc=lambda f:B+urllib.parse.quote(f)
    links=[]
    if tds: links.append({'l':'TM-blad','u':enc(tds)})
    if va: links.append({'l':'VIB A' if vb else 'VIB','u':enc(va)})
    if vb: links.append({'l':'VIB B','u':enc(vb)})
    if dop: links.append({'l':'Prestatieverklaring','u':enc(dop)})
    links.append({'l':'Alle bladen','u':'https://www.quartzline.nl/datasheets'})
    gg=g
    if name in V2: gg+=' · verbruik '+V2[name][1]+' · '+V2[name][2]+' kg'
    note='' if tds else 'TM-blad niet online'
    q.append({'n':'Quartzline '+name,'g':gg,'k':links,'x':note})
K['Quartzline']=q
so=[]
for line in open(V+'soprema-raw.txt'):
    line=line.rstrip('\n')
    if line.startswith('#') or not line.strip() or '(detail)' in line: continue
    c=line.split('|')
    name,desc=c[0],c[1];links=[];extra=[]
    for x in c[2:]:
        x=x.strip()
        if x.startswith(('TDS ','VIB ','DOP ')):
            t,u=x.split(' ',1);u=u.split(' ')[0]
            links.append({'l':{'TDS':'TM-blad','VIB':'VIB','DOP':'Prestatieverklaring'}[t],'u':u})
        elif x: extra.append(x)
    so.append({'n':'SOPREMA '+name,'g':desc+(' · '+' · '.join(extra) if extra else ''),'k':links,'x':'' if any(l['l']=='VIB' for l in links) else 'VIB-blad nog opvragen bij SOPREMA'})
K['SOPREMA (ALSAN PMMA)']=so
json.dump(K,open('/tmp/app/kennis_full.json','w'),ensure_ascii=False)
print({k:len(v) for k,v in K.items()})
