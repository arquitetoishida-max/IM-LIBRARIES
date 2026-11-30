# Núcleos editoriais: `description` está no idioma do pacote (o inglês fica em description_en). A marca
# english_explanations=true fazia o app descartar a descrição nativa ("ainda não disponível"). Corrige a marca e
# completa description_en que faltava com a descrição do núcleo inglês (mesmo english_id).
import os,json,hashlib,shutil
V2=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','v2'); NEW_CORE,NEW_CAT='2.7.3','1.6.3'
en={e['english_id']:e['description'] for e in json.load(open(f'{V2}/en-core-v2.json'))['entries']}
cat=json.load(open(f'{V2}/catalog.json'))
for l in ['pt-BR','en','ja','zh']:
    p=f'{V2}/{l}-core-v2.json'; d=json.load(open(p))
    prev=f"{V2}/previous/{l}-core-v2-{d['version']}.json"
    if not os.path.exists(prev): shutil.copy(p,prev)
    n=0
    for e in d['entries']:
        if not (e.get('description_en') or '').strip() and en.get(e['english_id']): e['description_en']=en[e['english_id']]; n+=1
    d['english_explanations']=False; d['version']=NEW_CORE
    raw=json.dumps(d,ensure_ascii=False,indent=1).encode(); open(p,'wb').write(raw)
    for c in cat['packages']:
        if c['id']==f'{l}-core-v2': c.update(version=NEW_CORE,sha256=hashlib.sha256(raw).hexdigest(),size_bytes=len(raw))
    print(l,'description_en completadas',n)
cat['version']=NEW_CAT
cat['notes'].append(f'{NEW_CAT}: core {NEW_CORE} — english_explanations=false nos 4 núcleos (description já é do próprio idioma); description_en completada pelo núcleo inglês.')
open(f'{V2}/catalog.json','w').write(json.dumps(cat,ensure_ascii=False,indent=2)+'\n')
