import os,json,hashlib,shutil
HERE=os.path.dirname(os.path.abspath(__file__))+'/'; V2=HERE+'../v2'
L=['pt-BR','en','ja','zh']; NEW_CORE,NEW_CAT='2.10.0','1.9.0'
# fracos / não são antônimo verdadeiro (relação, complemento, categoria): fora
CUT={frozenset(x) for x in [('hope','fear'),('chase','escape'),('approach','avoid'),('protect','damage'),('democrat','republican'),('water','fire'),('soul','body'),('since','until'),('fear','hope'),('duty','right'),('mother','father'),('nephew','niece'),('he','she'),('teacher','student'),('predator','prey'),('sun','moon'),('acid','base'),('a.m.','p.m.'),('answer','question'),('answer','ask')]}
pairs=[]
for k in ['adj','v','rest']:
    pairs+=json.load(open(HERE+f'out/{k}.json'))['pairs']
cat=json.load(open(f'{V2}/catalog.json'))
for l in L:
    p=f'{V2}/{l}-core-v2.json'; d=json.load(open(p)); old=d['version']
    prev=f'{V2}/previous/{l}-core-v2-{old}.json'
    if not os.path.exists(prev): shutil.copy(p,prev)
    T={e['english_id']:e for e in d['entries']}; EN={e['english_id']:e['text'] for e in json.load(open(f'{V2}/en-core-v2.json'))['entries']}
    n=0; cut=0
    for a,b,*_ in pairs:
        if frozenset((EN[a].lower(),EN[b].lower())) in CUT: cut+=1; continue
        ea,eb=T.get(a),T.get(b)
        if not ea or not eb or ea.get('core_status')=='retired' or eb.get('core_status')=='retired': continue
        if b not in ea.setdefault('antonyms',[]): ea['antonyms'].append(b); n+=1
        if a not in eb.setdefault('antonyms',[]): eb['antonyms'].append(a)
    d['version']=NEW_CORE
    d.setdefault('notes',[]).append(f'{NEW_CORE}: antônimos por conceito — {n} pares novos (simétricos; só oposto real, na prática). Nada apagado.')
    raw=json.dumps(d,ensure_ascii=False,indent=1).encode(); open(p,'wb').write(raw)
    for c in cat['packages']:
        if c['id']==f'{l}-core-v2': c.update(version=NEW_CORE,sha256=hashlib.sha256(raw).hexdigest(),size_bytes=len(raw))
    print(l,'pares aplicados',n,'cortados',cut)
cat['version']=NEW_CAT
cat['notes'].append(f'{NEW_CAT}: core {NEW_CORE} — antônimos novos por conceito (simétricos); anteriores em v2/previous/.')
open(f'{V2}/catalog.json','w').write(json.dumps(cat,ensure_ascii=False,indent=2)+'\n')
