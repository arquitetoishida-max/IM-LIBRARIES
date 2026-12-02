import os,json,hashlib
HERE=os.path.dirname(os.path.abspath(__file__))+'/'; V2=HERE+'../../v2'
CUT={'NY':{'ayo',"wylin'"},'CA':{'tubular','gag me with a spoon','fer sure','mobbin','the Town','the LBC','the 909','Frisco','bomb ass'},'TX':{'fixing to','coke',"so ugly he'd scare a buzzard off a gut wagon"}}
BASE={'NY':200000,'CA':300000,'TX':400000}
cat=json.load(open(f'{V2}/catalog.json')); P={p['id']:p for p in cat['packages']}
for f in['NY','CA','TX']:
    path=f'{V2}/en-US-{f}-slang-v2.json'; s=json.load(open(path))
    have={e['text'].lower() for e in s['entries']}; new=json.load(open(HERE+f'out/{f}.json')); new=new if isinstance(new,list) else new.get('entries')
    n=0
    for x in new:
        t=x['text'].strip()
        if t in CUT[f] or t.lower() in have: continue
        have.add(t.lower()); n+=1
        s['entries'].append({'id':f'en:x:{BASE[f]+n}','text':t,'kind':'expression','description_en':x['description_en'],'region_tags':x.get('region_tags') or [f'US-{f}'],'level':x.get('level'),'part_of_speech':'exp','source_status':'editorial-draft','study_priority':len(s['entries'])+1,'description':x['description_en'],'usage':x.get('usage','slang')})
    s['version']='1.3.0'
    s.setdefault('notes',[]).append(f'1.3.0: +{n} entradas pesquisadas (rascunho editorial, sem verificação em fonte primária; revisar). Ids próprios en:x:{BASE[f]+1}+.')
    raw=json.dumps(s,ensure_ascii=False,indent=1).encode(); open(path,'wb').write(raw)
    p=P[f'en-US-{f}-slang-v2']; p.update(version='1.3.0',entry_count=len(s['entries']),sha256=hashlib.sha256(raw).hexdigest(),size_bytes=len(raw))
    print(f,len(s['entries']))
cat['version']='1.10.0'; cat['notes'].append('1.10.0: gírias de Nova York, Califórnia e Texas 1.3.0 (+~140 entradas).')
open(f'{V2}/catalog.json','w').write(json.dumps(cat,ensure_ascii=False,indent=2)+'\n')
