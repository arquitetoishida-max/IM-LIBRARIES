# Embute as famílias nos núcleos (campo `families`), sobe a versão e atualiza o catálogo; guarda a versão anterior.
import os,json,hashlib,shutil
HERE=os.path.dirname(os.path.abspath(__file__)); V2=os.path.join(HERE,'..','v2')
NEW_CORE,NEW_CAT='2.7.0','1.6.0'
cat=json.load(open(f'{V2}/catalog.json'))
for l in ['pt-BR','en','ja','zh']:
    p=f'{V2}/{l}-core-v2.json'; d=json.load(open(p))
    old=d['version']
    if old!=NEW_CORE:
        prev=f'{V2}/previous/{l}-core-v2-{old}.json'
        if not os.path.exists(prev): shutil.copy(p,prev)
    fam=json.load(open(f'{V2}/families/{l}-families-v1.json'))
    d['families']={'schema_version':1,'slot_order':fam['slot_order'],'items':fam['families']}
    d['version']=NEW_CORE
    raw=json.dumps(d,ensure_ascii=False,indent=1).encode()
    open(p,'wb').write(raw)
    for c in cat['packages']:
        if c['id']==f'{l}-core-v2':
            c.update(version=NEW_CORE,sha256=hashlib.sha256(raw).hexdigest(),size_bytes=len(raw))
cat['version']=NEW_CAT
if not any(n.startswith(NEW_CAT) for n in cat['notes']):
    cat['notes'].append(f'{NEW_CAT}: core {NEW_CORE} — famílias de palavras (campo families, 7 posições fixas); anteriores em v2/previous/.')
open(f'{V2}/catalog.json','w').write(json.dumps(cat,ensure_ascii=False,indent=2)+'\n')
print('ok')
