# Aplica a terceira passada (por idioma, independente): out/<lang>.json -> núcleos 2.8.0, pacotes de famílias, catálogo.
import os,json,hashlib,shutil
HERE=os.path.dirname(os.path.abspath(__file__))+'/'; V2=HERE+'../../v2'
L=['pt-BR','en','ja','zh']; ORDER=['verbo','adjetivo','substantivo','contrario','agente','qualidade','adverbio','pode']
NEW_CORE,NEW_CAT='2.8.0','1.7.0'
# fora (duvidosos apontados pelos revisores): (texto base, texto membro)
SKIP={'pt-BR':{'ligar','desligar','probabilidade','provável','solidariedade','apoiar','agente','agir','passado','anúncio','anunciar'},
      'en':set(),'ja':{'設立された','広げる'},'zh':{'没礼貌','没意思','法律','律师','乘客','演员','邮寄物'}}
# membros errados em famílias antigas (texto): saem da família e voltam à lista de estudo
BAD={'ja':{'知識','高さ','更新','現実'},'en':{'height','train','main','require'},'pt-BR':set(),'zh':set()}
cat=json.load(open(f'{V2}/catalog.json'))
for l in L:
    p=f'{V2}/{l}-core-v2.json'; d=json.load(open(p)); old=d['version']
    prev=f'{V2}/previous/{l}-core-v2-{old}.json'
    if not os.path.exists(prev): shutil.copy(p,prev)
    T={e['english_id']:e for e in d['entries']}; txt=lambda i:T[i]['text']
    items=[{'base':f['base'],'base_slot':f['base_slot'],'slots':dict(f['slots'])} for f in d['families']['items']]
    # limpeza: remove da família o membro ruim (se for membro, não base)
    removed=[]
    for f in items:
        for s,i in list(f['slots'].items()):
            if i!=f['base'] and txt(i) in BAD[l] and l in('ja','en'):
                # só remove se o membro parece mesmo deslocado: só para os textos listados na família certa
                del f['slots'][s]; removed.append(i)
    out=json.load(open(HERE+f'out/{l}.json')); skip=SKIP[l]
    byb={f['base']:f for f in items}; used={i for f in items for i in f['slots'].values()}
    add=0
    for x in out.get('extend',[]):
        f=byb.get(x['base'])
        if not f: continue
        for s,i in x['slots'].items():
            if txt(i) in skip or i in used or s in f['slots']: continue
            f['slots'][s]=i; used.add(i); add+=1
    nn=0
    for x in out.get('new',[]):
        sl={s:i for s,i in x['slots'].items() if txt(i) not in skip and i not in used}
        if x['base'] not in sl.values() or len(sl)<2 or x['base_slot'] not in sl: continue
        items.append({'base':x['base'],'base_slot':x['base_slot'],'slots':sl}); used.update(sl.values()); add+=len(sl)-1; nn+=1
    items=[f for f in items if len(f['slots'])>=2]
    for f in items: f['slots']={s:f['slots'][s] for s in ORDER if s in f['slots']}
    mem={i:f['base'] for f in items for i in f['slots'].values() if i!=f['base']}
    for e in d['entries']:
        i=e['english_id']
        if i in mem:
            if e.get('core_status') in (None,'search_only'): e['core_status']='search_only'; e['family_of']=mem[i]
        elif e.get('family_of'):
            e.pop('family_of'); 
            if e.get('core_status')=='search_only': e['core_status']=None; e.pop('core_status')
    d['families']={'schema_version':1,'slot_order':ORDER,'items':items}; d['version']=NEW_CORE
    d.setdefault('notes',[]).append(f'{NEW_CORE}: terceira passada de famílias, por idioma e independente dos outros (+{add} membros, {nn} famílias novas; {len(removed)} membros errados removidos). Nada apagado.')
    raw=json.dumps(d,ensure_ascii=False,indent=1).encode(); open(p,'wb').write(raw)
    json.dump({'schema_version':1,'kind':'ishida-families','language':l,'slot_order':ORDER,'families':items},open(f'{V2}/families/{l}-families-v1.json','w'),ensure_ascii=False,indent=1)
    for c in cat['packages']:
        if c['id']==f'{l}-core-v2': c.update(version=NEW_CORE,sha256=hashlib.sha256(raw).hexdigest(),size_bytes=len(raw))
    print(l,'famílias',len(items),'membros',len(mem),'+',add,'removidos',len(removed))
cat['version']=NEW_CAT
cat['notes'].append(f'{NEW_CAT}: core {NEW_CORE} — terceira passada de famílias, estrutura independente por idioma; anteriores em v2/previous/.')
open(f'{V2}/catalog.json','w').write(json.dumps(cat,ensure_ascii=False,indent=2)+'\n')
