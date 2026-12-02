import os,json,hashlib,shutil,re
HERE=os.path.dirname(os.path.abspath(__file__))+'/'; V2=HERE+'../../v2'
L=['pt-BR','en','ja','zh']; ORDER=['verbo','adjetivo','substantivo','contrario','agente','qualidade','adverbio','pode','paciente']
NEW_CORE,NEW_CAT='2.11.0','1.12.0'
OUT={l:json.load(open(HERE+f'out/{l}.json')) for l in L}
core={l:json.load(open(f'{V2}/{l}-core-v2.json')) for l in L}
T={l:{e['english_id']:e for e in core[l]['entries']} for l in L}
texts={l:{e['text'] for e in core[l]['entries']} for l in L}
# 1) conceitos novos, deduplicados entre revisores
concepts=[]; byen={}; nid=5100; skipped=0; merged=0
for src in L:
    for c in OUT[src].get('new',[]):
        ent=c['entries']; ok=all(l in ent for l in L)
        if not ok: skipped+=1; continue
        k=ent['en']['text'].strip().lower()
        hint={'lang':src,'base':c['base'],'slot':c['slot']}
        if k in byen: byen[k]['hints'].append(hint); merged+=1; continue
        if any(ent[l]['text'] in texts[l] for l in L): skipped+=1; continue
        dup=[x for x in concepts if any(x['entries'][l]['text']==ent[l]['text'] for l in L)]
        if dup: dup[0]['hints'].append(hint); merged+=1; continue
        nid+=1; cc={'english_id':f'en:{nid:09d}','key':c.get('key'),'pos':c['pos'],'level':c.get('level','B1'),'entries':ent,'hints':[hint]}
        concepts.append(cc); byen[k]=cc
print('conceitos',len(concepts),'mesclados',merged,'pulados',skipped)
cat=json.load(open(f'{V2}/catalog.json'))
for l in L:
    p=f'{V2}/{l}-core-v2.json'; d=core[l]; old=d['version']
    prev=f'{V2}/previous/{l}-core-v2-{old}.json'
    if not os.path.exists(prev): shutil.copy(p,prev)
    mx=max(e.get('study_priority') or 0 for e in d['entries'])
    items=d['families']['items']; byb={f['base']:f for f in items}; used={i for f in items for i in f['slots'].values()}
    nl=0; nn=0; nf=0
    # links aceitos
    for x in OUT[l].get('links',[]):
        b,s,i=x['base'],x['slot'],x['id']
        if b not in T[l] or i not in T[l] or b==i or i in used: continue
        if T[l][b].get('core_status') or s not in ORDER: continue
        f=byb.get(b)
        if not f: f={'base':b,'base_slot':{'verbo':'verbo'}.get(s,None) or 'substantivo','slots':{}}; 
        if f['slots'].get(s): continue
        if b not in f['slots'].values():
            bp=T[l][b].get('part_of_speech'); f['base_slot']={'v':'verbo','adj':'adjetivo','n':'substantivo','adv':'adverbio'}.get(bp,'substantivo'); f['slots'][f['base_slot']]=b
            if f['base_slot']==s: continue
            items.append(f); byb[b]=f; used.add(b)
        f['slots'][s]=i; used.add(i); nl+=1
    # entradas novas
    for c in concepts:
        ee=c['entries'][l]; mx+=1
        e={'id':f"{l}:{c['english_id']}",'english_id':c['english_id'],'english_sense_id':None,'kind':'word','description_en':ee.get('description_en') or ee['description'],'level':c['level'],'part_of_speech':c['pos'],'source_status':'editorial-reviewed','translation_confidence':'editorial-draft','text':ee['text'],'alternatives':ee.get('alternatives',[])}
        if ee.get('reading'): e['reading']=ee['reading']; e['romanization']=ee.get('romanization')
        e.update({'study_tier':'expansão estruturante','study_priority':mx,'user_hint':'','description':ee['description'],'novrev_status':'reviewed','antonyms':[],'concept_key':c['key']})
        d['entries'].append(e); T[l][e['english_id']]=e; nn+=1
        for h in c['hints']:
            if h['lang']!=l: continue
            f=byb.get(h['base'])
            if f and h['slot'] not in f['slots'] and c['english_id'] not in used and h['base'] in T[l] and not T[l][h['base']].get('core_status'):
                f['slots'][h['slot']]=c['english_id']; used.add(c['english_id']); nf+=1
    for f in items: f['slots']={s:f['slots'][s] for s in ORDER if s in f['slots']}
    items[:]=[f for f in items if len(f['slots'])>=2]
    mem={i:f['base'] for f in items for i in f['slots'].values() if i!=f['base']}
    for e in d['entries']:
        b=mem.get(e['english_id'])
        if b and e.get('core_status') in (None,'search_only'): e['core_status']='search_only'; e['family_of']=b
    d['families']={'schema_version':1,'slot_order':ORDER,'items':items}; d['version']=NEW_CORE
    d.setdefault('notes',[]).append(f'{NEW_CORE}: método de enriquecimento por dados (CC-CEDICT/JMdict/wordfreq + revisão): {nn} conceitos novos ({nf} direto em famílias), {nl} vínculos novos; novo slot opcional paciente; concept_key legível nos conceitos novos. Nada apagado.')
    raw=json.dumps(d,ensure_ascii=False,indent=1).encode(); open(p,'wb').write(raw)
    json.dump({'schema_version':1,'kind':'ishida-families','language':l,'slot_order':ORDER,'families':items},open(f'{V2}/families/{l}-families-v1.json','w'),ensure_ascii=False,indent=1)
    for c in cat['packages']:
        if c['id']==f'{l}-core-v2': c.update(version=NEW_CORE,sha256=hashlib.sha256(raw).hexdigest(),size_bytes=len(raw),entry_count=len(d['entries']))
    print(l,'novas',nn,'em família',nf,'vínculos',nl,'famílias',len(items),'entradas',len(d['entries']))
cat['version']=NEW_CAT
cat['notes'].append(f'{NEW_CAT}: core {NEW_CORE} — enriquecimento de famílias por dados e evidência; slot paciente; anteriores em v2/previous/.')
open(f'{V2}/catalog.json','w').write(json.dumps(cat,ensure_ascii=False,indent=2)+'\n')
