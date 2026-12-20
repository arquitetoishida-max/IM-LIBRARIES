"""Partículas e construções palavra+partícula não são vocabulário (decisão do dono, 20/12/2026).

Aposenta (core_status=retired, ids mantidos), por english_id:
- ja: partículas soltas (へ と の に から も だけ より まで だ 〜な), pronomes com partícula (私を 彼を 彼らを 私たちを 誰を),
  possessivos X+の (私の 彼の ...), direções X+へ (上へ 前へ ...), adjetivos X+の cuja base já é verbete (前の 国の ...).
- zh: 的 e possessivos X+的; pronomes de objeto duplicados (我 他 他们 我们 谁).
- pt-BR: duplicatas dos mesmos ids (ele, eles, nós, quem, meu).
- en: nada (me/him/them/my são palavras distintas).
O mesmo id continua nos outros idiomas em que é palavra própria (ids sem palavra num idioma não aparecem nele).
"""
import hashlib, json, os, shutil
ROOT = os.path.dirname(os.path.abspath(os.path.dirname(__file__)))
REASON = 'partícula/construção palavra+partícula não é verbete (decisão do dono, 20/12/2026)'
CASE = [34, 80, 69, 93, 1478]
POSS = [25, 29, 32, 54, 56, 74, 890, 940]
JA = set([2, 3, 4, 19, 24, 167, 68, 117, 77, 75, 215, 1670, 15, 4701] + CASE + POSS +
         [42, 43, 132, 759, 3183, 2474] +
         [280, 389, 508, 1059, 1458, 692, 1032, 1935, 1197, 1454, 1505, 1529, 1682, 1874, 2494, 2801, 2934])
ZH = set([4] + CASE + POSS)
PT_DUP = set(CASE + [940])
def eid(i): return 'en:%09d' % i

def main():
    cp = os.path.join(ROOT, 'v2/catalog.json'); cat = json.load(open(cp, encoding='utf-8'))
    byid = {x['id']: x for x in cat['packages']}; rep = {}
    for lang, ids in (('ja', JA), ('zh', ZH), ('pt-BR', PT_DUP)):
        path = os.path.join(ROOT, 'v2/%s-core-v2.json' % lang)
        d = json.load(open(path, encoding='utf-8'))
        want = {eid(i) for i in ids}
        act = [e for e in d['entries'] if e.get('core_status') != 'retired']
        cnt = {}
        for e in act: cnt[e['text']] = cnt.get(e['text'], 0) + 1
        n = 0; gone = set()
        for e in d['entries']:
            if e['english_id'] in want and e.get('core_status') != 'retired':
                if lang == 'pt-BR' and cnt[e['text']] < 2:
                    continue  # só aposenta se for duplicata de outro verbete
                if lang == 'zh' and e['english_id'] in {eid(i) for i in CASE} and cnt[e['text']] < 2:
                    continue
                e['core_status'] = 'retired'; e['retired_reason'] = REASON; n += 1; gone.add(e['english_id'])
        fam = d.get('families')
        if isinstance(fam, dict) and fam.get('items'):
            keep = []
            for f in fam['items']:
                for k in list(f['slots']):
                    if f['slots'][k] in gone: del f['slots'][k]
                if f['base'] in gone or len(f['slots']) < 2: continue
                keep.append(f)
            fam['items'] = keep
        old = d['version']
        shutil.copy(path, os.path.join(ROOT, 'v2/previous/%s-core-v2-%s.json' % (lang, old)))
        a, b, c = map(int, old.split('.')); d['version'] = '%d.%d.%d' % (a, b, c + 1)
        d['notes'].append('%s: %d partículas e construções palavra+partícula aposentadas (ids mantidos).' % (d['version'], n))
        out = json.dumps(d, ensure_ascii=False, indent=1); open(path, 'w', encoding='utf-8').write(out); raw = out.encode()
        byid['%s-core-v2' % lang].update(version=d['version'], sha256=hashlib.sha256(raw).hexdigest(), size_bytes=len(raw))
        rep[lang] = n
    a, b, c = map(int, cat['version'].split('.')); cat['version'] = '%d.%d.0' % (a, b + 1)
    cat['notes'].append('%s: partículas e construções palavra+partícula aposentadas (ja, zh, pt-BR).' % cat['version'])
    open(cp, 'w', encoding='utf-8').write(json.dumps(cat, ensure_ascii=False, indent=2) + '\n')
    print(rep)
if __name__ == '__main__': main()
