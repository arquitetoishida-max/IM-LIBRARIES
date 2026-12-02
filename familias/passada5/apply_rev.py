import os,json,hashlib,collections
HERE=os.path.dirname(os.path.abspath(__file__))+'/'; V2=HERE+'../../v2'
PK={'NY':('en-US-NY-slang-v2',200000),'CA':('en-US-CA-slang-v2',300000),'TX':('en-US-TX-slang-v2',400000),'GB':('en-GB-slang-v2',500000)}
cat=json.load(open(f'{V2}/catalog.json')); P={p['id']:p for p in cat['packages']}
for k,(pid,base) in PK.items():
    path=f'{V2}/{pid}.json'; s=json.load(open(path)); rv=json.load(open(HERE+f'rev/{k}.json'))
    V={x['id']:x for x in rv['entries']}; out=[]; c=collections.Counter()
    for e in s['entries']:
        v=V.get(e['id'])
        if not v: c['sem_veredito']+=1; out.append(e); continue
        c[v['verdict']]+=1
        if v['verdict']=='remove': continue
        if v['verdict']=='fix' and v.get('fix'):
            f=v['fix']; e['text']=f.get('text') or e['text']
            if f.get('description_en'): e['description_en']=e['description']=f['description_en']
            if f.get('usage'): e['usage']=f['usage']
            if f.get('level'): e['level']=f['level']
        e['source_status']='verified-web'; e['sources']=v.get('src',[]); out.append(e)
    have={e['text'].lower() for e in out}; n=0; mx=max([int(e['id'].split(':')[-1]) for e in s['entries'] if e['id'].startswith('en:x:')]+[base])
    for a in rv.get('add',[]):
        t=a['text'].strip()
        if t.lower() in have: continue
        have.add(t.lower()); mx+=1; n+=1
        out.append({'id':f'en:x:{mx}','text':t,'kind':'expression','description_en':a['description_en'],'region_tags':a.get('region_tags') or [('GB' if k=='GB' else f'US-{k}')],'level':a.get('level'),'part_of_speech':'exp','source_status':'verified-web-partial','sources':a.get('src',[]),'description':a['description_en'],'usage':a.get('usage','slang')})
    for i,e in enumerate(out,1): e['study_priority']=i
    s['entries']=out; s['version']='1.4.0'; s['status']='verified-web'
    s.setdefault('notes',[]).append(f"1.4.0: verificação por fonte na web (dicionários, guias e imprensa): {dict(c)}, +{n} entradas novas. Só uso atual; datado, caricatura e gíria nacional saíram. Entradas 'verified-web-partial' têm fonte parcial; revisar.")
    raw=json.dumps(s,ensure_ascii=False,indent=1).encode(); open(path,'wb').write(raw)
    p=P[pid]; p.update(version='1.4.0',entry_count=len(out),sha256=hashlib.sha256(raw).hexdigest(),size_bytes=len(raw))
    print(k,dict(c),'+',n,'=',len(out))
cat['version']='1.11.0'; cat['notes'].append('1.11.0: pacotes de gírias NY/CA/TX/GB 1.4.0 verificados por fonte (só uso atual).')
open(f'{V2}/catalog.json','w').write(json.dumps(cat,ensure_ascii=False,indent=2)+'\n')
