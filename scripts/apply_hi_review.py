"""Aplica a revisão linha a linha do hindi (curation/hi/review_2026-12.json) a v2/hi-core-v2.json (2026-12).
Revisão por conhecimento do modelo (sem dicionário hindi consultado): marcada como tal. Nunca remove nem renumera IDs."""
import json, hashlib, pathlib
R = pathlib.Path(__file__).resolve().parents[1]; V = R / 'v2'; VER = '2.1.0'
rev = json.loads((R / 'curation/hi/review_2026-12.json').read_text(encoding='utf-8'))
hi = json.loads((V / 'hi-core-v2.json').read_text(encoding='utf-8'))
ch = {'text': 0, 'desc': 0, 'retired': 0}
for e in hi['entries']:
    o = rev.get(e['id'])
    if not o: continue
    if o.get('no_equivalent') or o['verdict'] == 'no_equivalent':
        e['core_status'] = 'retired'; e['retired_reason'] = 'no standalone Hindi equivalent (expressed by verb endings or context)'; ch['retired'] += 1
    else:
        if e['text'] != o['text']: e['text'] = o['text']; e['source_status'] = 'claude-reviewed-2026-12'; ch['text'] += 1
        e['reading'] = o['reading']; e['alternatives'] = [a for a in o['alternatives'] if a and a != e['text']]
    if e['description_en'] != o['description_en']: ch['desc'] += 1
    e['description_en'] = o['description_en']
    e['translation_confidence'] = 'claude-reviewed' if o['confidence'] == 'high' else 'claude-reviewed-uncertain'
    e['review_status'] = 'claude-2026-12'; e['review_confidence'] = o['confidence']
    if o.get('note') and o['confidence'] != 'high': e['review_note'] = o['note']
    e['description_basis'] = 'hindi-concept (written from the Hindi word own meaning; not checked against a Hindi dictionary)'
hi['version'] = VER
hi['notes'].append('2.1.0 (2026-12): every active entry reviewed line by line (word, reading, alternatives, description). Descriptions are now written from the Hindi word\'s own concept, not copied from the English pivot. '
                   'Done from model knowledge without consulting Hindi dictionaries: review_confidence/review_note mark doubts; needs native-speaker audit before being called editorial.')
raw = json.dumps(hi, indent=1, ensure_ascii=False).encode('utf-8'); (V / 'hi-core-v2.json').write_bytes(raw)
cat = json.loads((V / 'catalog.json').read_text(encoding='utf-8'))
p = next(p for p in cat['packages'] if p['id'] == 'hi-core-v2'); p.update(version=VER, sha256=hashlib.sha256(raw).hexdigest(), size_bytes=len(raw))
a, b, c = cat['version'].split('.'); cat['version'] = f'{a}.{int(b)+1}.0'
(V / 'catalog.json').write_text(json.dumps(cat, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
print(ch, 'catálogo', cat['version'])
