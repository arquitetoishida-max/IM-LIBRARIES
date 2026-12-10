"""VCU14 critério v2 (29/12/2026): amplia o VCU14 de ~1.220 para ~1.700 palavras, igual nos 4 idiomas.
Append-only: ranks existentes e IDs intactos; novos ranks continuam depois do maior rank atual.
Elegível: palavra (kind=word) sem rank, ativa nos 4 idiomas (nem retired/search_only/pending, sem duplicate_of/retired_reason).
Nota 0-12: tier de estudo cotidiano (3; intermediário 1) + CEFR (A1/A2 3, B1 2, B2 1, C 0, sem nível 1)
           + JLPT do ja (N5/N4 3, N3 2, N2 1) + HSK do zh (1-2: 3, 3: 2, 4: 1). Corte: nota >= THRESH. Desempate: study_priority."""
import json, hashlib, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[1]; V = R / 'v2'
LANGS = ['en', 'pt-BR', 'ja', 'zh']; THRESH = 6; NEWVER = '2.13.0'
NOTE = ('VCU14 criterion v2 (2026-12): Vocabulário Cotidiano de Uso aos 14 anos = everyday vocabulary of a 14-year-old native speaker; '
        'set extended to ~1,700 words, identical across en/pt-BR/ja/zh by english_id; ranks append-only, ids unchanged. See docs/VCU14_CRITERIOS.md.')
data = {l: json.loads((V / f'{l}-core-v2.json').read_text(encoding='utf-8')) for l in LANGS}
idx = {l: {e['english_id']: e for e in data[l]['entries'] if e.get('english_id')} for l in LANGS}
def ok(k):
    for l in LANGS:
        e = idx[l][k]
        if e.get('core_status') in ('retired', 'search_only', 'pending') or e.get('retired_reason') or e.get('duplicate_of'): return False
        if e.get('kind') != 'word' or e.get('vcu14_status') in ('excluded-initial-practice', 'regional-variant-en-GB'): return False
    return True
def score(k):
    e = idx['en'][k]; s = 0; t = e.get('study_tier'); lv = e.get('level')
    s += 3 if t in ('cedo', 'inicial', 'expansão cotidiana') else 1 if t == 'intermediário' else 0
    s += 3 if lv in ('A1', 'A2') else 2 if lv == 'B1' else 1 if lv == 'B2' else 0 if lv in ('C1', 'C2') else 1
    for c in idx['ja'][k].get('classifications') or []:
        if c['system'] == 'JLPT': s += {'N5': 3, 'N4': 3, 'N3': 2, 'N2': 1, 'N1': 0}[c['level']]; break
    for c in idx['zh'][k].get('classifications') or []:
        if c['system'] == 'HSK': s += {'HSK1': 3, 'HSK2': 3, 'HSK3': 2, 'HSK4': 1}.get(c['level'], 0); break
    return s
ids = set(idx['en'])
pool = [k for k in ids if ok(k) and not idx['en'][k].get('vcu14_rank')]
sel = sorted([k for k in pool if score(k) >= THRESH], key=lambda k: (-score(k), idx['en'][k].get('study_priority', 10**9), k))
nxt = max(e.get('vcu14_rank', 0) for e in data['en']['entries']) + 1
newrank = {k: nxt + i for i, k in enumerate(sel)}
for l in LANGS:
    for e in data[l]['entries']:
        k = e.get('english_id')
        if k in newrank:
            e['vcu14_rank'] = newrank[k]; e['vcu14_status'] = 'provisional-editorial'; e['vcu14_criterion'] = 'v2-score%d' % score(k)
    data[l]['version'] = NEWVER
    n = data[l].get('notes');
    if isinstance(n, list) and NOTE not in n: n.append(NOTE)
cat = json.loads((V / 'catalog.json').read_text(encoding='utf-8'))
for l in LANGS:
    raw = json.dumps(data[l], indent=1, ensure_ascii=False).encode('utf-8'); (V / f'{l}-core-v2.json').write_bytes(raw)
    p = next(p for p in cat['packages'] if p['id'] == f'{l}-core-v2'); p.update(version=NEWVER, sha256=hashlib.sha256(raw).hexdigest(), size_bytes=len(raw))
a, b, c = cat['version'].split('.'); cat['version'] = f'{a}.{int(b)+1}.0'
(V / 'catalog.json').write_text(json.dumps(cat, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
print('novas', len(sel), 'total VCU14', sum(1 for e in data['en']['entries'] if e.get('vcu14_rank')), 'catálogo', cat['version'])
