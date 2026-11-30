# Famílias únicas por english_id para os 4 idiomas (pt mestre; en, ja, zh só completam). Cada idioma mostra
# a própria palavra de cada id. Membros (não-base) neutralizados igual nos 4: core_status=search_only, family_of=<base>.
# Parte dos núcleos sem neutralização (commit a78145c) para não herdar a rodada anterior.
import os,json,hashlib,subprocess,shutil,collections
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.join(HERE,'..'); V2=os.path.join(ROOT,'v2')
L=['pt-BR','en','ja','zh']; ORDER=['verbo','adjetivo','substantivo','contrario','agente','qualidade','adverbio','pode']
NEW_CORE,NEW_CAT='2.7.1','1.6.1'
src={l:json.loads(subprocess.check_output(['git','-C',ROOT,'show',f'a78145c:v2/{l}-core-v2.json'])) for l in L}
fams=[{'base':f['base'],'base_slot':f['base_slot'],'slots':dict(f['slots'])} for f in src['pt-BR']['families']['items']]
used={i:k for k,f in enumerate(fams) for i in f['slots'].values()}
for l in L[1:]:
    for f in src[l]['families']['items']:
        ids=set(f['slots'].values()); hit={used[i] for i in ids if i in used}
        if not hit:
            k=len(fams); fams.append({'base':f['base'],'base_slot':f['base_slot'],'slots':dict(f['slots'])})
            for i in ids: used[i]=k
        elif len(hit)==1 and f['base'] in used:  # mesma raiz: completa só posições vazias
            k=hit.pop(); g=fams[k]
            for s,i in f['slots'].items():
                if i not in used and s not in g['slots']: g['slots'][s]=i; used[i]=k
for f in fams: f['slots']={s:f['slots'][s] for s in ORDER if s in f['slots']}
mem={i:f['base'] for f in fams for i in f['slots'].values() if i!=f['base']}
cat=json.load(open(f'{V2}/catalog.json'))
for l in L:
    p=f'{V2}/{l}-core-v2.json'; cur=json.load(open(p)); old=cur['version']
    prev=f'{V2}/previous/{l}-core-v2-{old}.json'
    if not os.path.exists(prev): shutil.copy(p,prev)
    d=src[l]; ok={e['english_id'] for e in d['entries'] if e.get('core_status') not in ('retired','pending')}
    items=[]
    for f in fams:
        sl={s:i for s,i in f['slots'].items() if i in ok}
        if f['base'] in ok and len(sl)>=2: items.append({'base':f['base'],'base_slot':f['base_slot'],'slots':sl})
    n=0
    for e in d['entries']:
        b=mem.get(e['english_id'])
        if b and e.get('core_status') is None: e['core_status']='search_only'; e['family_of']=b; n+=1
        elif b and e.get('core_status')=='search_only': e['family_of']=b
    d['families']={'schema_version':1,'slot_order':ORDER,'items':items}; d['version']=NEW_CORE
    raw=json.dumps(d,ensure_ascii=False,indent=1).encode(); open(p,'wb').write(raw)
    json.dump({'schema_version':1,'kind':'ishida-families','language':l,'slot_order':ORDER,'families':items},open(f'{V2}/families/{l}-families-v1.json','w'),ensure_ascii=False,indent=1)
    for c in cat['packages']:
        if c['id']==f'{l}-core-v2': c.update(version=NEW_CORE,sha256=hashlib.sha256(raw).hexdigest(),size_bytes=len(raw))
    print(l,'famílias',len(items),'neutralizadas',n,'verbetes',len(d['entries']))
cat['version']=NEW_CAT
cat['notes'].append(f'{NEW_CAT}: core {NEW_CORE} — famílias unificadas por english_id nos 4 idiomas (pt mestre); membros neutralizados igual em todos; anteriores em v2/previous/.')
open(f'{V2}/catalog.json','w').write(json.dumps(cat,ensure_ascii=False,indent=2)+'\n')
print('total famílias',len(fams),'membros',len(mem))
