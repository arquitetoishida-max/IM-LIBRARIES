"""#610 — retire proper place names and demonyms from every dictionary (nothing deleted: core_status=retired).

Cores: by english_id, in every v2/*-core-v2.json. Language names and religions stay; planets stay.
Other packs: by entry id (lists below). Family slots that point to retired ids are cleaned.
usage: python scripts/retire_place_names.py
"""
import glob, hashlib, json, os, shutil
ROOT = os.path.dirname(os.path.abspath(os.path.dirname(__file__)))
REASON = 'nome de lugar ou gentílico fora do dicionário (decisão do dono, 20/12/2026, #610)'
DEMONYMS = [293, 648, 843, 1013, 1028, 1153, 1208, 1275, 1554, 1603, 1883, 1993, 2021, 2173, 2755, 2958, 2980, 4654, 4655, 4656]
PLACES = [3655, 3705, 3706, 3734, 3738, 3739, 3740, 3741, 3742, 3743, 3751, 4140, 4141] + list(range(4389, 4400)) + [4698]
CORE_IDS = {'en:%09d' % i for i in DEMONYMS + PLACES}
PACK_IDS = {
    'vcu100/vcu100-pt-br-tourism': {115, 116, 119, 120, 121, 122, 123, 128, 129, 143, 144, 145, 151, 156, 159},
    'vcu100/vcu100-es-adventure': set(range(142, 158)),
    'vcu100/vcu100-en-us-blues-culture': {207, 208, 209, 210},
    'vcu100/vcu100-ja-tourism': {161, 162, 163},
}
TEXT_RETIRE = {  # packs where ids are x:N: retire by text (pure toponyms and landmarks)
    'en-US-CA-slang-v2': ['the 101', 'the 405', 'the 5', 'the 10', 'the 110', 'the Valley', 'NorCal', 'SoCal', 'the OC', 'the Bay', 'the IE', 'Cali', 'the Golden State', 'the City', 'the Town', 'NoHo', 'WeHo'],
    'en-US-NY-slang-v2': ['the Village', 'the Big Apple', 'BK', 'BX', 'the BQE', 'the FDR', 'Houston Street', 'SoHo'],
    'en-US-TX-slang-v2': ['the Valley'],
    'en-expressions-v2': ['ancient Rome', 'Mount Fuji', 'Christ the Redeemer', 'Great Wall of China', 'Eiffel Tower'],
    'ja-expressions-v2': ['古代ローマ', 'コルコバードのキリスト像', 'エッフェル塔'],
    'pt-BR-expressions-v2': ['Roma Antiga', 'monte Fuji', 'Cristo Redentor', 'Torre Eiffel'],
    'zh-expressions-v2': ['古罗马', '救世基督像', '埃菲尔铁塔'],
}

def dump(path, d):
    out = json.dumps(d, ensure_ascii=False, indent=1)
    open(path, 'w', encoding='utf-8').write(out)
    return out.encode()

def main():
    cp = os.path.join(ROOT, 'v2/catalog.json')
    cat = json.load(open(cp, encoding='utf-8'))
    byid = {x['id']: x for x in cat['packages']}
    rep = {}
    for path in sorted(glob.glob(os.path.join(ROOT, 'v2/*.json')) + glob.glob(os.path.join(ROOT, 'v2/vcu100/*.json'))):
        rel = os.path.relpath(path, os.path.join(ROOT, 'v2'))[:-5]
        if rel == 'catalog':
            continue
        d = json.load(open(path, encoding='utf-8'))
        if not isinstance(d, dict) or 'entries' not in d:
            continue
        n = 0
        retired_ids = set()
        for e in d['entries']:
            hit = False
            if rel.endswith('-core-v2') and e.get('english_id') in CORE_IDS:
                hit = True
            elif rel in PACK_IDS and int(e['id'].split(':')[-1]) in PACK_IDS[rel]:
                hit = True
            elif rel in TEXT_RETIRE and e['text'] in TEXT_RETIRE[rel]:
                hit = True
            if hit and e.get('core_status') != 'retired':
                e['core_status'] = 'retired'
                e['retired_reason'] = REASON
                n += 1
                retired_ids.add(e.get('english_id'))
        if not n:
            continue
        fam = d.get('families')
        if isinstance(fam, dict) and fam.get('items'):
            keep = []
            for f in fam['items']:
                for k in list(f['slots']):
                    if f['slots'][k] in retired_ids:
                        del f['slots'][k]
                if f['base'] in retired_ids or len(f['slots']) < 2:
                    continue
                keep.append(f)
            fam['items'] = keep
        old = d['version']
        shutil.copy(path, os.path.join(ROOT, 'v2/previous/%s-%s.json' % (os.path.basename(rel), old)))
        a, b, c = map(int, old.split('.'))
        d['version'] = '%d.%d.%d' % (a, b, c + 1)
        if isinstance(d.get('notes'), list):
            d['notes'].append('%s: %d nomes de lugar/gentílicos aposentados (#610); ids mantidos.' % (d['version'], n))
        raw = dump(path, d)
        x = byid.get(d.get('package_id'))
        if x:
            x.update(version=d['version'], sha256=hashlib.sha256(raw).hexdigest(), size_bytes=len(raw))
        rep[rel] = n
    a, b, c = map(int, cat['version'].split('.'))
    cat['version'] = '%d.%d.0' % (a, b + 1)
    cat['notes'].append('%s: nomes de lugar e gentílicos aposentados em todos os pacotes (#610).' % cat['version'])
    open(cp, 'w', encoding='utf-8').write(json.dumps(cat, ensure_ascii=False, indent=2) + '\n')
    print(rep)

if __name__ == '__main__':
    main()
