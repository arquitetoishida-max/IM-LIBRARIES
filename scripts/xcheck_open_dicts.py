"""Conferência externa por dados abertos (2026-12): ja contra JMdict (pacote jamdict-data), zh contra CC-CEDICT (pacote cedict-utils).
Para cada entrada ativa: a forma escrita existe no dicionário aberto e alguma glosa dele casa com o pivô inglês?
  confirmed = existe e casa; unmatched = existe mas nenhuma glosa casa (revisar); absent = não está (construções, expressões, formas compostas).
Só sinaliza; não altera texto. Uso: python scripts/xcheck_open_dicts.py [--write]"""
import json, re, sys, pathlib, collections
R = pathlib.Path(__file__).resolve().parents[1]; V = R / 'v2'
STOP = {'the', 'a', 'an', 'of', 'to', 'be', 'in', 'on', 'for', 'and', 'or', 'one', 'someone', 'something', 'is', 'it', 'at', 'with'}
from nltk.stem.porter import PorterStemmer
_ps = PorterStemmer()
def stem(t): return _ps.stem(t)
def toks(s):
    s = re.sub(r'\(.*?\)|\[.*?\]|[“”"\']', ' ', s.lower()); s = re.sub(r'^to ', '', s.strip())
    return [stem(t) for t in re.findall(r"[a-z0-9]+", s) if t not in STOP]
def match(pivot, glosses, desc=''):
    """confirmed: o pivô (radicalizado) está numa glosa; related: só a descrição do conceito inglês toca uma glosa; senão unmatched."""
    p = toks(pivot); gs = [set(toks(g)) for g in glosses]
    if p:
        need = p if len(p) <= 2 else p[:2]
        if any(all(t in g for t in need) for g in gs) or any(any(t in g for t in p if len(t) > 3) for g in gs): return 'confirmed'
    d = {t for t in toks(desc) if len(t) > 3}
    if d and any(d & g for g in gs): return 'related'
    return 'unmatched' 
def clean(t): return re.sub(r'[〜～…（）()\s]', '', t or '')
en = {e['english_id']: e for e in json.loads((V / 'en-core-v2.json').read_text(encoding='utf-8'))['entries'] if e.get('english_id')}
def run_ja():
    from jamdict import Jamdict
    jd = Jamdict(); res = {}
    ents = json.loads((V / 'ja-core-v2.json').read_text(encoding='utf-8'))['entries']
    for e in ents:
        if e.get('core_status') == 'retired' or e.get('kind') == 'form': continue
        forms = [clean(e['text'])] + [clean(a) for a in e.get('alternatives', [])] + [clean(e.get('reading'))]
        gl = []; found = False
        for f in dict.fromkeys(x for x in forms if x):
            r = jd.lookup(f, strict_lookup=True)
            for x in r.entries:
                found = True
                for s in x.senses: gl += [g.text for g in s.gloss]
            if found: break
        piv = (en.get(e['english_id']) or {}).get('text', '')
        res[e['id']] = 'absent' if not found else match(piv, gl, (en.get(e['english_id']) or {}).get('description_en',''))
    return res
def run_zh():
    from cedict_utils.cedict import CedictParser
    idx = collections.defaultdict(list)
    for x in CedictParser().parse():
        idx[x.simplified].append(x); idx[x.traditional].append(x)
    res = {}
    for e in json.loads((V / 'zh-core-v2.json').read_text(encoding='utf-8'))['entries']:
        if e.get('core_status') == 'retired' or e.get('kind') == 'form': continue
        forms = [clean(e['text'])] + [clean(a) for a in e.get('alternatives', [])]
        gl = []
        for f in dict.fromkeys(x for x in forms if x):
            for x in idx.get(f, []): gl += x.meanings
            if gl: break
        piv = (en.get(e['english_id']) or {}).get('text', '')
        res[e['id']] = 'absent' if not gl else match(piv, gl, (en.get(e['english_id']) or {}).get('description_en',''))
    return res
if __name__ == '__main__':
    out = {'ja': run_ja(), 'zh': run_zh()}
    for l, r in out.items(): print(l, len(r), dict(collections.Counter(r.values())))
    json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/xcheck.json', 'w'), ensure_ascii=False)
