"""Reconstrói es/fr/it-core-v2 sobre a estrutura dos 4 grandes (issues #629/LEXICON#93, 25/12/2026).
Entrada: curation/romance/{lang}_review_2026-12.json (revisão linha a linha por conceito ativo do en).
- Metadados vêm do en pelo english_id (como no hi). Entradas legadas cujo english_id não existe mais -> core_status retired (nunca apaga).
- Conceitos ativos sem entrada -> entrada nova (claude-draft). Sem equivalente autônomo -> retired.
Revisão feita por conhecimento do modelo, sem dicionário externo: marcada como tal."""
import json, hashlib, pathlib
R = pathlib.Path(__file__).resolve().parents[1]; V = R / 'v2'; VER = '2.0.0'
en = {e['english_id']: e for e in json.loads((V/'en-core-v2.json').read_text(encoding='utf-8'))['entries'] if e.get('english_id')}
META = ['english_sense_id','kind','level','part_of_speech','study_tier','study_priority','vcu14_rank','vcu14_status','vcu14_criterion','environments','core_status','retired_reason']
OPT = ('vcu14_rank','vcu14_status','vcu14_criterion','core_status','retired_reason','environments')
def sync(e, s):
    for k in META:
        if k in s: e[k] = s[k]
        elif k in e and k in OPT: del e[k]
cat = json.loads((V/'catalog.json').read_text(encoding='utf-8'))
for lang in ('es','fr','it'):
    rev = json.loads((R/f'curation/romance/{lang}_review_2026-12.json').read_text(encoding='utf-8'))
    pk = json.loads((V/f'{lang}-core-v2.json').read_text(encoding='utf-8')); out = []; seen = set(); st = dict(legacy=0, new=0, noeq=0, upd=0)
    def apply(e, o):
        if o.get('no_equivalent') or o.get('verdict') == 'no_equivalent':
            e['core_status'] = 'retired'; e['retired_reason'] = f'no standalone {lang} equivalent for this sense'; st['noeq'] += 1
        e['text'] = o['text']; e['alternatives'] = [a for a in o.get('alternatives', []) if a and a != o['text']]
        e['description_en'] = o['description_en']
        e['translation_confidence'] = 'claude-reviewed' if o['confidence'] == 'high' else 'claude-reviewed-uncertain'
        e['review_status'] = 'claude-2026-12'; e['review_confidence'] = o['confidence']
        if o.get('note') and o['confidence'] != 'high': e['review_note'] = o['note']
        e['description_basis'] = f'{lang}-concept (written from the {lang} word own meaning; not checked against a {lang} dictionary)'
    for e in pk['entries']:
        e = dict(e); e.pop('frequency', None); seen.add(e['english_id']); s = en.get(e['english_id'])
        if s:
            sync(e, s); o = rev.get(e['english_id'])
            if o: apply(e, o); e['source_status'] = 'claude-reviewed-2026-12'; st['upd'] += 1
        else:
            e['core_status'] = 'retired'; e['retired_reason'] = 'english_id absent from the English master used by the 2.13 core packages (legacy import)'; st['legacy'] += 1
        out.append(e)
    new = []
    for eid, o in rev.items():
        if eid in seen: continue
        s = en[eid]
        e = {'id': f'{lang}:{eid}', 'english_id': eid, 'english_sense_id': s.get('english_sense_id'), 'text': o['text'], 'kind': s.get('kind', 'word'), 'description_en': '', 'level': s.get('level'),
             'alternatives': [], 'source_status': 'claude-draft-2026-12'}
        sync(e, s); apply(e, o); new.append(e); st['new'] += 1
    new.sort(key=lambda e: e['english_id']); out += new
    pk['entries'] = out; pk['version'] = VER; pk['status'] = 'provisional'
    pk.setdefault('notes', []).append('2.0.0 (2026-12): rebuilt on the en/pt-BR/ja/zh core structure (same english_ids and VCU14 ranks). Every active concept reviewed line by line from model knowledge, without consulting dictionaries: '
        'text, alternatives and description_en (written from the target-language concept). review_confidence/review_note mark doubts; needs native audit. Legacy entries absent from the English master are retired, never deleted. Machine-translated ui text unchanged.')
    raw = json.dumps(pk, indent=1, ensure_ascii=False).encode('utf-8'); (V/f'{lang}-core-v2.json').write_bytes(raw)
    p = next(p for p in cat['packages'] if p['id'] == f'{lang}-core-v2')
    p.update(version=VER, sha256=hashlib.sha256(raw).hexdigest(), size_bytes=len(raw), entry_count=len(out), available=True)
    print(lang, st, 'total', len(out), 'vcu14', sum(1 for e in out if e.get('vcu14_rank') and not e.get('core_status')))
a, b, c = cat['version'].split('.'); cat['version'] = f'{a}.{int(b)+1}.0'
(V/'catalog.json').write_text(json.dumps(cat, indent=2, ensure_ascii=False) + '\n', encoding='utf-8'); print('catálogo', cat['version'])
