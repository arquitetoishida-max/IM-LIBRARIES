# Famílias únicas por english_id para os 4 idiomas (pt mestre; en, ja, zh só completam). Cada idioma mostra
# a própria palavra de cada id. Membros (não-base) neutralizados igual nos 4: core_status=search_only, family_of=<base>.
# Parte dos núcleos sem neutralização (commit a78145c) para não herdar a rodada anterior.
import os,json,hashlib,subprocess,shutil,collections
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.join(HERE,'..'); V2=os.path.join(ROOT,'v2')
L=['pt-BR','en','ja','zh']; ORDER=['verbo','adjetivo','substantivo','contrario','agente','qualidade','adverbio','pode']
NEW_CORE,NEW_CAT='2.7.2','1.6.2'
# Revisão 30/11: famílias vindas de en/ja/zh com sentidos que não casam nos 4 idiomas (close/closely, rare/rarely,
# miss/missing, text/email…) saem; locução natural fica (regra: basta 1 idioma ter palavra única; o resto usa o texto do id).
DROP_BASE={'en:000004431','en:000004178','en:000004543','en:000000588','en:000001393','en:000002472','en:000004448','en:000001330','en:000002069','en:000000875','en:000001893','en:000003884','en:000000748','en:000001239','en:000000820','en:000000192','en:000002596','en:000000164','en:000000478','en:000004426','en:000000461'}
DROP_SLOT={('en:000001004','adverbio')}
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
fams=[f for f in fams if f['base'] not in DROP_BASE]
for f in fams: f['slots']={s:i for s,i in f['slots'].items() if (f['base'],s) not in DROP_SLOT}
for f in fams: f['slots']={s:f['slots'][s] for s in ORDER if s in f['slots']}
mem={i:f['base'] for f in fams for i in f['slots'].values() if i!=f['base']}
cat=json.load(open(f'{V2}/catalog.json'))
for l in L:
    p=f'{V2}/{l}-core-v2.json'; cur=json.load(open(p)); old=cur['version']
    prev=f'{V2}/previous/{l}-core-v2-{old}.json'
    if not os.path.exists(prev): shutil.copy(p,prev)
    d=src[l]; ok={e['english_id'] for e in d['entries'] if e.get('core_status') not in ('retired','pending') or (e['english_id'] in mem and e['text'].strip())}
    items=[]
    for f in fams:
        sl={s:i for s,i in f['slots'].items() if i in ok}
        if f['base'] in ok and len(sl)>=2: items.append({'base':f['base'],'base_slot':f['base_slot'],'slots':sl})
    n=0
    for e in d['entries']:
        b=mem.get(e['english_id'])
        if b and e.get('core_status') in (None,'retired','pending'):
            if e.get('core_status'): print('  reativado como membro',l,e['english_id'],e['text'])
            e['core_status']='search_only'; e['family_of']=b; n+=1
        elif b and e.get('core_status')=='search_only': e['family_of']=b
    d['families']={'schema_version':1,'slot_order':ORDER,'items':items}; d['version']=NEW_CORE
    raw=json.dumps(d,ensure_ascii=False,indent=1).encode(); open(p,'wb').write(raw)
    json.dump({'schema_version':1,'kind':'ishida-families','language':l,'slot_order':ORDER,'families':items},open(f'{V2}/families/{l}-families-v1.json','w'),ensure_ascii=False,indent=1)
    for c in cat['packages']:
        if c['id']==f'{l}-core-v2': c.update(version=NEW_CORE,sha256=hashlib.sha256(raw).hexdigest(),size_bytes=len(raw))
    print(l,'famílias',len(items),'neutralizadas',n,'verbetes',len(d['entries']))
cat['version']=NEW_CAT
cat['notes'].append(f'{NEW_CAT}: core {NEW_CORE} — revisão de sentido das famílias unificadas (21 removidas), locução natural aceita, membros retirados reativados como search_only; anteriores em v2/previous/.')
open(f'{V2}/catalog.json','w').write(json.dumps(cat,ensure_ascii=False,indent=2)+'\n')
print('total famílias',len(fams),'membros',len(mem))
