#!/usr/bin/env python3
"""Grava relations.json nos 4 núcleos (pt-BR, en, ja, zh) como entries[].related = ["<english_id>|<distância>|<idiomas>"]
e atualiza versões, cópias anteriores e catálogo. Uso: python3 apply_relations.py <nova_versão_núcleos> <nova_versão_catálogo>"""
import hashlib, json, os, shutil, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')) + '/'
ver, cver = sys.argv[1], sys.argv[2]
rel = json.load(open(R + 'novrev/relations/relations.json'))['relations']
for l in ('pt-BR', 'en', 'ja', 'zh'):
    pid = f'{l}-core-v2'
    d = json.load(open(R + f'v2/{pid}.json'))
    shutil.copy(R + f'v2/{pid}.json', R + f"v2/previous/{pid}-{d['version']}.json")
    n = 0
    for e in d['entries']:
        r = rel.get(e.get('english_id'))
        if r:
            e['related'] = [f"{b}|{dd}|{','.join(langs)}" for b, dd, langs in r]
            n += 1
        else:
            e.pop('related', None)
    d['version'] = ver
    if l == 'pt-BR':
        d['language_info'].update(name_native='Português (BR)', name_pt='Português (BR)', name_en='Portuguese (BR)')
    open(R + f'v2/{pid}.json', 'w', encoding='utf8').write(json.dumps(d, indent=1, ensure_ascii=False))
    print(pid, 'entradas com related:', n)
c = json.load(open(R + 'v2/catalog.json'))
c['version'] = cver
for p in c['packages']:
    if p['id'] in ('en-core-v2', 'pt-BR-core-v2', 'ja-core-v2', 'zh-core-v2'):
        b = open(R + f"v2/{p['id']}.json", 'rb').read()
        p['sha256'] = hashlib.sha256(b).hexdigest(); p['size_bytes'] = len(b); p['version'] = ver
        if p['id'] == 'pt-BR-core-v2':
            p.update(name_native='Português (BR)', name_pt='Português (BR)', name_en='Portuguese (BR)')
open(R + 'v2/catalog.json', 'w', encoding='utf8').write(json.dumps(c, indent=2, ensure_ascii=False) + '\n')
