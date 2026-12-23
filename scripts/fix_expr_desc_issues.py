#!/usr/bin/env python3
"""Relatos #622/#611/#596/#625/#595: descrição nativa nas expressões, duplicata em alternatives,
pt-BR 'alto'->'barulhento', pt-BR 'em'->'dentro de'. Idempotente; so edita campos citados."""
import json,re,sys
def load(p): return json.load(open(p,encoding='utf-8'))
def save(p,d): open(p,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=1))
ch=0
for lang in ('ja','zh','pt-BR'):
    core={e['id']:e for e in load(f'v2/{lang}-core-v2.json')['entries']}
    p=f'v2/{lang}-expressions-v2.json'; d=load(p)
    for e in d['entries']:
        cid=(e.get('source') or {}).get('core_id')
        desc=e.get('description','')
        c=core.get(cid)
        if c and c.get('description') and re.match(r'^[A-Za-z]',desc) and 'description_en' not in e:
            e['description_en']=desc
            e['description']=c['description']; ch+=1
        if e['id']=='ja:x:100050':
            e['alternatives']=[a for a in e['alternatives'] if a!=e['text']]; ch+=1
    save(p,d)
pt=load('v2/pt-BR-core-v2.json')
for e in pt['entries']:
    if e['id']=='pt-BR:en:000002799':
        e['text']='barulhento'; e['alternatives']=['alto','estridente']; ch+=1
    if e['id']=='pt-BR:en:000000005':
        e['text']='dentro de'; e['alternatives']=['em','no','na']; ch+=1
save('v2/pt-BR-core-v2.json',pt)
print('alterados',ch)
