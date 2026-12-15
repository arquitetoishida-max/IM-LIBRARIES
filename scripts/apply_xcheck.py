"""Grava `xcheck` nas entradas (2026-12): ja=JMdict, zh=CC-CEDICT (confirmed/related/unmatched/absent), hi=retradução cega (confirmed/related/unmatched).
Campo só informativo para a revisão (Ishida Revisor / relatos); não altera texto, nem ranks, nem IDs."""
import json, hashlib, pathlib
R = pathlib.Path(__file__).resolve().parents[1]; V = R / 'v2'
ext = json.loads((R / 'curation/xcheck/ja_zh_open_dicts_2026-12.json').read_text(encoding='utf-8'))
blind = json.loads((R / 'curation/xcheck/hi_blind_backtranslation_2026-12.json').read_text(encoding='utf-8'))
cat = json.loads((V / 'catalog.json').read_text(encoding='utf-8'))
plan = {'ja': ('JMdict', {k: v for k, v in ext['ja'].items()}, '2.13.1'), 'zh': ('CC-CEDICT', ext['zh'], '2.13.1'),
        'hi': ('blind-backtranslation', {k: v['result'] for k, v in blind.items()}, '2.1.1')}
for lang, (src, res, ver) in plan.items():
    p = V / f'{lang}-core-v2.json'; d = json.loads(p.read_text(encoding='utf-8')); n = 0
    for e in d['entries']:
        r = res.get(e['id'])
        if r: e['xcheck'] = f'{src}:{r}'; n += 1
    d['version'] = ver
    note = f'{ver} (2026-12): added `xcheck` (informational) = external consistency check against {src}; confirmed/related/unmatched/absent. Not a native-speaker review.'
    if isinstance(d.get('notes'), list) and note not in d['notes']: d['notes'].append(note)
    raw = json.dumps(d, indent=1, ensure_ascii=False).encode('utf-8'); p.write_bytes(raw)
    pk = next(q for q in cat['packages'] if q['id'] == f'{lang}-core-v2'); pk.update(version=ver, sha256=hashlib.sha256(raw).hexdigest(), size_bytes=len(raw))
    print(lang, n)
a, b, c = cat['version'].split('.'); cat['version'] = f'{a}.{int(b)+1}.0'
(V / 'catalog.json').write_text(json.dumps(cat, indent=2, ensure_ascii=False) + '\n', encoding='utf-8'); print('catálogo', cat['version'])
