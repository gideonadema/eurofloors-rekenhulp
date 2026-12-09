import re,json
s=open('/mnt/project-files/vloeren/documenten-per-product.md').read()
L=re.compile(r'\[([^\]]+)\]\((https?://[^)]+)\)')
out={}
sec=None
for line in s.split('\n'):
    if line.startswith('## '):
        h=line[3:]
        sec='MC-Bauchemie' if h.startswith('MC-Bauchemie') else 'Grouttech' if h.startswith('Grouttech') else 'overig' if h.startswith('Overige') else None
        continue
    if not sec or not line.startswith('| ') or line.startswith('|---') or line.startswith('| Product') or line.startswith('| Merk'): continue
    cells=[c.strip() for c in line.strip().strip('|').split('|')]
    if sec=='overig':
        brand,prod=cells[0],re.sub(r'\*','',cells[1]); rest=cells[2:]; page=None; groep=''
    else:
        brand=sec; m=L.search(cells[0]); prod=m.group(1) if m else cells[0]; page=m.group(2) if m else None; groep=cells[1]; rest=cells[2:]
    links=[]
    if page: links.append({'l':'Productpagina','u':page})
    for c in rest:
        for lab,u in L.findall(c):
            lab2=lab
            if lab.startswith('TDS') or lab.startswith('TM') or lab=='blad' or lab=='pagina': lab2='TM-blad'+(' '+lab.split(' ',1)[1] if ' ' in lab and not lab.startswith('blad') else '')
            elif lab in('A','A NL'): lab2='VIB A'+(' NL' if 'NL' in lab else '')
            elif lab in('B','B NL'): lab2='VIB B'+(' NL' if 'NL' in lab else '')
            elif lab=='VIB': lab2='VIB'
            elif lab=='DoP': lab2='Prestatieverklaring'
            links.append({'l':lab2,'u':u})
    note=''
    if 'opvragen' in line and sec=='Grouttech': note='VIB-blad opvragen bij Grouttech (info@grouttech.nl)'
    if '✗ nog zoeken' in line: note='VIB-blad nog zoeken'
    out.setdefault(brand,[]).append({'n':prod,'g':groep,'k':links,'x':note})
json.dump(out,open('/tmp/app/kennis.json','w'),ensure_ascii=False)
print({k:len(v) for k,v in out.items()})
