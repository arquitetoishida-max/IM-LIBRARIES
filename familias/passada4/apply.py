import os,json,hashlib,shutil
HERE=os.path.dirname(os.path.abspath(__file__))+'/'; V2=HERE+'../../v2'
L=['pt-BR','en','ja','zh']; ORDER=['verbo','adjetivo','substantivo','contrario','agente','qualidade','adverbio','pode']
NEW_CORE,NEW_CAT='2.9.0','1.8.0'
NOTE='Replaced by real usage (regular form not used)'
DROP_HINT={'zh':{'听众','美丽地'},'ja':{'読者'}}                      # hints frouxos: palavra entra, mas sem família
DROP_SUBST={'pt-BR':{'feminino','masculino'},'zh':{'律师'}}          # uso real pouco nítido / raiz de 1 caractere
concepts=json.load(open(HERE+'out/new-words.json'))['concepts']
cat=json.load(open(f'{V2}/catalog.json'))
for l in L:
    p=f'{V2}/{l}-core-v2.json'; d=json.load(open(p)); old=d['version']
    prev=f'{V2}/previous/{l}-core-v2-{old}.json'
    if not os.path.exists(prev): shutil.copy(p,prev)
    T={e['english_id']:e for e in d['entries']}; txt=lambda i:T[i]['text']
    texts={e['text'] for e in d['entries']}
    mx=max(e.get('study_priority') or 0 for e in d['entries'])
    items=d['families']['items']; byb={f['base']:f for f in items}; used={i for f in items for i in f['slots'].values()}
    added=0; fam_add=0
    for c in concepts:
        ee=c['entries'][l]
        if ee['text'] in texts or c['english_id'] in T: continue
        mx+=1
        e={'id':f"{l}:{c['english_id']}",'english_id':c['english_id'],'english_sense_id':None,'kind':'word','description_en':ee['description_en'],'level':c['level'],'part_of_speech':c['pos'],'source_status':'editorial-reviewed','translation_confidence':'editorial-reviewed','text':ee['text'],'alternatives':ee.get('alternatives',[])}
        if ee.get('reading'): e['reading']=ee['reading']; e['romanization']=ee.get('romanization')
        e.update({'study_tier':'expansão estruturante','study_priority':mx,'user_hint':'','description':ee['description'],'novrev_status':'reviewed','antonyms':[]})
        d['entries'].append(e); T[e['english_id']]=e; texts.add(e['text']); added+=1
        h=(c.get('family_hint') or {}).get(l)
        if h and ee['text'] not in DROP_HINT.get(l,set()):
            f=byb.get(h['base'])
            if f and h['slot'] not in f['slots'] and c['english_id'] not in used:
                f['slots'][h['slot']]=c['english_id']; used.add(c['english_id']); fam_add+=1
    sub=0
    sp=HERE+f'out/{l}-subst.json'
    for x in (json.load(open(sp))['subst'] if os.path.exists(sp) else []):
        i=x['id']
        if i not in T or txt(i) in DROP_SUBST.get(l,set()) or i in used or x['base'] not in T: continue
        f=byb.get(x['base'])
        if not f:
            f={'base':x['base'],'base_slot':x['base_slot'],'slots':{x['base_slot']:x['base']}}; items.append(f); byb[x['base']]=f; used.add(x['base'])
        if x['slot'] in f['slots']: continue
        f['slots'][x['slot']]=i; f.setdefault('marks',{})[x['slot']]={'kind':'usage-substitute','note':x.get('note') or NOTE}; used.add(i); sub+=1
    for f in items: f['slots']={s:f['slots'][s] for s in ORDER if s in f['slots']}
    items[:]=[f for f in items if len(f['slots'])>=2]
    mem={i:f['base'] for f in items for i in f['slots'].values() if i!=f['base']}
    for e in d['entries']:
        b=mem.get(e['english_id'])
        if b and e.get('core_status') in (None,'search_only'): e['core_status']='search_only'; e['family_of']=b
    d['families']['items']=items; d['version']=NEW_CORE
    d.setdefault('notes',[]).append(f'{NEW_CORE}: passada 4 das famílias — {added} palavras novas ({fam_add} entram direto em famílias), {sub} substituições por uso real (campo marks por posição, com nota). Nada apagado.')
    raw=json.dumps(d,ensure_ascii=False,indent=1).encode(); open(p,'wb').write(raw)
    json.dump({'schema_version':1,'kind':'ishida-families','language':l,'slot_order':ORDER,'families':items},open(f'{V2}/families/{l}-families-v1.json','w'),ensure_ascii=False,indent=1)
    for c in cat['packages']:
        if c['id']==f'{l}-core-v2': c.update(version=NEW_CORE,sha256=hashlib.sha256(raw).hexdigest(),size_bytes=len(raw),entry_count=len(d['entries']))
    print(l,'novas',added,'em família',fam_add,'subst',sub,'famílias',len(items),'entradas',len(d['entries']))
cat['version']=NEW_CAT
cat['notes'].append(f'{NEW_CAT}: core {NEW_CORE} — 41 palavras novas para completar famílias e substituições por uso real marcadas (`marks`); anteriores em v2/previous/.')
open(f'{V2}/catalog.json','w').write(json.dumps(cat,ensure_ascii=False,indent=2)+'\n')
