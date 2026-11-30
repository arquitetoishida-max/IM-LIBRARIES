# Neutraliza membros de família (não-base): core_status=search_only + family_of=<base>. Não apaga nada;
# continuam buscáveis e aparecem no popup da família, mas saem das listas de estudo. Reversível (remover os 2 campos).
import os,json,hashlib
HERE=os.path.dirname(os.path.abspath(__file__)); V2=os.path.join(HERE,'..','v2')
cat=json.load(open(f'{V2}/catalog.json'))
for l in ['pt-BR','en','ja','zh']:
    p=f'{V2}/{l}-core-v2.json'; d=json.load(open(p))
    mem={}
    for f in d['families']['items']:
        for s,i in f['slots'].items():
            if i!=f['base']: mem[i]=f['base']
    n=k=0
    for e in d['entries']:
        b=mem.get(e['english_id'])
        if b is None: continue
        if e.get('core_status') in (None,'search_only') and not e.get('family_of'):
            if e.get('core_status') is None: n+=1
            else: k+=1
            e['core_status']='search_only'; e['family_of']=b
    raw=json.dumps(d,ensure_ascii=False,indent=1).encode(); open(p,'wb').write(raw)
    for c in cat['packages']:
        if c['id']==f'{l}-core-v2': c.update(sha256=hashlib.sha256(raw).hexdigest(),size_bytes=len(raw))
    print(l,'neutralizados',n,'já fora das listas',k,'membros',len(mem))
cat['notes']=[x if not x.startswith('1.6.0') else x.rstrip('.')+'; membros (não-base) neutralizados: core_status=search_only, family_of=<base>.' for x in cat['notes']]
open(f'{V2}/catalog.json','w').write(json.dumps(cat,ensure_ascii=False,indent=2)+'\n')
