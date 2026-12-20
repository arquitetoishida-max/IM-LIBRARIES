"""Remove register-only (formal/informal) duplicates from the ja core `constructions`.

Rule that generated them (integrate_reg37.py / ja units pipeline, MULTILANG #37): every lemma got every plain/polite
pair as a separate study unit (ja.adj_desu = adjective + です; ja.te_iru PLAIN and POLITE). The polite twin (白い / 白いです,
している / しています) only changes register, not meaning, so it is useless as a separate item. Register belongs to the
learner's style setting (SkeL / Simples-Polido), not to the dictionary.

Removes ALL constructions (ja.adj_desu, ja.te_iru PLAIN and POLITE): a syntactic construction that keeps the word and adds an
auxiliary/copula (白いです, している) is not a dictionary item. Real conjugated forms (行く / 行きます) stay in `forms`.
Entries, ids and `forms` (inflections inside the card) are untouched.
usage: python scripts/prune_ja_register_constructions.py
"""
import hashlib, json, os, shutil
ROOT = os.path.dirname(os.path.abspath(os.path.dirname(__file__)))

def main():
    p = os.path.join(ROOT, 'v2/ja-core-v2.json')
    d = json.load(open(p, encoding='utf-8'))
    old = d['version']
    keep = []  # decisão do dono (20/12): construção sintática (palavra + です/いる...) não é palavra do dicionário; formas conjugadas reais (行く/行きます) ficam em `forms`
    removed = len(d['constructions']) - len(keep)
    if not removed:
        print('nothing to remove'); return
    shutil.copy(p, os.path.join(ROOT, 'v2/previous/ja-core-v2-%s.json' % old))
    d['constructions'] = keep
    a, b, c = map(int, old.split('.'))
    d['version'] = '%d.%d.%d' % (a, b, c + 1)
    d['notes'].append('%s: %d construções só de registro (formal/informal: 白い→白いです, している→しています) removidas; permanecem as formas simples e as flexões dentro do card. Nada apagado dos verbetes.' % (d['version'], removed))
    out = json.dumps(d, ensure_ascii=False, indent=1)
    open(p, 'w', encoding='utf-8').write(out)
    b_ = out.encode()
    cp = os.path.join(ROOT, 'v2/catalog.json')
    cat = json.load(open(cp, encoding='utf-8'))
    for x in cat['packages']:
        if x['id'] == 'ja-core-v2':
            x.update(version=d['version'], sha256=hashlib.sha256(b_).hexdigest(), size_bytes=len(b_))
    x_, y_, z_ = map(int, cat['version'].split('.'))
    cat['version'] = '%d.%d.0' % (x_, y_ + 1)
    cat['notes'].append('%s: ja-core %s — construções de registro (formal/informal) removidas (#612).' % (cat['version'], d['version']))
    open(cp, 'w', encoding='utf-8').write(json.dumps(cat, ensure_ascii=False, indent=2) + '\n')
    print('removed', removed, 'ja', d['version'], 'catalog', cat['version'])

if __name__ == '__main__':
    main()
