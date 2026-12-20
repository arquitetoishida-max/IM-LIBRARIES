"""Passada 1 das famílias (#601): preenche a posição verbo com verbos que já têm id no dicionário (#600).
Curadoria manual dos pares (base, verbo) por idioma; só preenche se a posição verbo estiver vazia e o verbo não
estiver em outra família. Verbo vira membro: core_status=search_only + family_of.
usage: python familias/slot1_verbo.py
"""
import hashlib, json, os, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def E(n): return 'en:%09d' % n
PAIRS = {
 'en': [(879, 5236), (975, 5238), (420, 5237), (1102, 5242), (849, 5241), (1641, 5245), (1773, 5246), (1964, 5243), (2236, 5240)],
 'pt-BR': [(879, 5236), (420, 5237), (849, 5241), (1524, 5239), (1964, 5243), (2236, 5240), (2744, 5244), (1294, 4489), (1034, 239), (1780, 2577), (1777, 1974), (4085, 3145)],
 'ja': [(1031, 4299), (2996, 4429), (1777, 1974), (5156, 1660), (5158, 1123)],
 'zh': [(879, 5236), (420, 5237), (975, 5238), (345, 5242)],
}
def main():
    cp = os.path.join(ROOT, 'v2/catalog.json'); cat = json.load(open(cp, encoding='utf-8'))
    byid = {x['id']: x for x in cat['packages']}; rep = {}
    for lang, pairs in PAIRS.items():
        path = os.path.join(ROOT, 'v2/%s-core-v2.json' % lang)
        d = json.load(open(path, encoding='utf-8'))
        ent = {e['english_id']: e for e in d['entries']}
        items = d['families']['items']
        where = {}
        for k, f in enumerate(items):
            for s, i in f['slots'].items(): where[i] = (k, s)
        added = new = skipped = 0
        for b, v in pairs:
            be, ve = E(b), E(v)
            if be not in ent or ve not in ent or ent[ve].get('core_status') == 'retired' or ent[be].get('core_status') == 'retired':
                skipped += 1; continue
            if ve in where or ent[ve].get('part_of_speech') != 'v':
                skipped += 1; continue
            if be in where:
                k, s = where[be]
                if 'verbo' in items[k]['slots']: skipped += 1; continue
                items[k]['slots']['verbo'] = ve; added += 1
            else:
                bs = 'adjetivo' if ent[be].get('part_of_speech') == 'adj' else 'substantivo'
                items.append({'base': be, 'base_slot': bs, 'slots': {'verbo': ve, bs: be}}); new += 1
            ent[ve]['core_status'] = 'search_only'; ent[ve]['family_of'] = be
            where[ve] = (0, 'verbo')
        if not (added or new):
            continue
        old = d['version']
        shutil.copy(path, os.path.join(ROOT, 'v2/previous/%s-core-v2-%s.json' % (lang, old)))
        a, b2, c = map(int, old.split('.')); d['version'] = '%d.%d.%d' % (a, b2, c + 1)
        d['notes'].append('%s: famílias, passada 1 (posição verbo, #601): %d verbos em famílias existentes, %d famílias novas. Nada apagado.' % (d['version'], added, new))
        out = json.dumps(d, ensure_ascii=False, indent=1); open(path, 'w', encoding='utf-8').write(out)
        x = byid['%s-core-v2' % lang]; raw = out.encode()
        x.update(version=d['version'], sha256=hashlib.sha256(raw).hexdigest(), size_bytes=len(raw))
        rep[lang] = (added, new, skipped)
    a, b, c = map(int, cat['version'].split('.')); cat['version'] = '%d.%d.0' % (a, b + 1)
    cat['notes'].append('%s: famílias passada 1 (verbo) #601.' % cat['version'])
    open(cp, 'w', encoding='utf-8').write(json.dumps(cat, ensure_ascii=False, indent=2) + '\n')
    print(rep)
if __name__ == '__main__': main()
