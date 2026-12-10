"""Reconstrói v2/hi-core-v2.json tendo en/pt-BR/ja/zh (2.13.x) como base de IDs e estrutura (29/12/2026).
- Entradas hindi existentes: mantém texto/leitura/alternativas/descrição; metadados vêm do en pelo english_id
  (english_sense_id, kind, level, part_of_speech, study_tier, study_priority, vcu14_*, environments, core_status).
  Remove `frequency` (wordfreq não é distribuído nos pacotes principais). english_id que não existe mais no mestre -> retired (nunca apaga).
- Entradas novas: curation/hi/vcu14_gap_draft.txt (num|texto|leitura|alternativas), só conceitos VCU14 que faltavam. Rascunho não revisado.
Não cria entrada para conceito sem equivalente natural em hindi (nomes de bairros do Japão, contadores etc.)."""
import json, hashlib, pathlib
R = pathlib.Path(__file__).resolve().parents[1]; V = R / 'v2'
VER = '2.0.0'
hi = json.loads((V / 'hi-core-v2.json').read_text(encoding='utf-8'))
en = {e['english_id']: e for e in json.loads((V / 'en-core-v2.json').read_text(encoding='utf-8'))['entries'] if e.get('english_id')}
META = ['english_sense_id', 'kind', 'level', 'part_of_speech', 'study_tier', 'study_priority', 'vcu14_rank', 'vcu14_status', 'vcu14_criterion', 'environments', 'core_status', 'retired_reason']
def sync(e, src):
    for k in META:
        if k in src: e[k] = src[k]
        elif k in e and k in ('vcu14_rank', 'vcu14_status', 'vcu14_criterion', 'core_status', 'retired_reason', 'environments'): del e[k]
out = []; seen = set(); legacy = 0
for e in hi['entries']:
    e = dict(e); e.pop('frequency', None); seen.add(e['english_id'])
    src = en.get(e['english_id'])
    if src: sync(e, src)
    else:
        e['core_status'] = 'retired'; e['retired_reason'] = 'english_id absent from the English master used by the 2.13 core packages (legacy import)'; legacy += 1
    out.append(e)
new = []
for line in (R / 'curation/hi/vcu14_gap_draft.txt').read_text(encoding='utf-8').splitlines():
    if not line.strip(): continue
    num, text, reading, alts = (line.split('|') + ['', '', '', ''])[:4]
    eid = 'en:%09d' % int(num); src = en[eid]
    if eid in seen: continue
    e = {'id': 'hi:' + eid, 'english_id': eid, 'english_sense_id': src.get('english_sense_id'), 'text': text, 'kind': src.get('kind', 'word'),
         'description_en': src.get('description_en', ''), 'level': src.get('level'), 'alternatives': [a for a in alts.split(';') if a],
         'source_status': 'claude-draft-2026-12', 'translation_confidence': 'draft-unreviewed', 'reading': reading}
    sync(e, src); new.append(e)
new.sort(key=lambda e: e['english_id']); out += new
for e in out: e['description_basis'] = e.get('description_basis', 'english-pivot (pending Q19 per-language review)')
hi['entries'] = out; hi['version'] = VER; hi['status'] = 'provisional'
n = hi.setdefault('notes', [])
n.append('2.0.0 (2026-12): rebuilt on the en/pt-BR/ja/zh core structure; same english_ids and VCU14 ranks (append-only). Existing Hindi words kept (Wiktionary: approximate; Argos: machine). '
         'New VCU14-gap entries are unreviewed Claude drafts (source_status claude-draft-2026-12). description_en is still the English-pivot text (description_basis) and needs the Q19 per-language review. '
         'Concepts with no natural Hindi equivalent were not invented.')
raw = json.dumps(hi, indent=1, ensure_ascii=False).encode('utf-8'); (V / 'hi-core-v2.json').write_bytes(raw)
cat = json.loads((V / 'catalog.json').read_text(encoding='utf-8'))
p = next(p for p in cat['packages'] if p['id'] == 'hi-core-v2')
p.update(version=VER, sha256=hashlib.sha256(raw).hexdigest(), size_bytes=len(raw), entry_count=len(out), available=True)
a, b, c = cat['version'].split('.'); cat['version'] = f'{a}.{int(b)+1}.0'
(V / 'catalog.json').write_text(json.dumps(cat, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
vc = sum(1 for e in out if e.get('vcu14_rank')); envc = sum(1 for e in en.values() if e.get('vcu14_rank'))
print('entradas', len(out), 'novas', len(new), 'legadas retired', legacy, 'VCU14 no hindi', vc, 'de', envc, 'catálogo', cat['version'])
