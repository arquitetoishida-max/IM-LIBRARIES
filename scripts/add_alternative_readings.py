"""Leitura e romanização das formas alternativas (ja: kana+romaji; zh: pinyin).

Problema (relato do dono, 20/12): em "Escolher formas" a forma principal mostra romaji (たくさん / takusan) e a alternativa
(多く) aparece sem leitura, porque `alternatives` guarda só strings. Acrescenta o campo `alternatives_readings`:
{"多く": {"reading": "おおく", "romanization": "ōku"}} — sem alterar `alternatives` (leitores antigos seguem iguais).
Fontes: JMdict (ja), CC-CEDICT/pypinyin (zh). Escolha da leitura ja: forma de kanji com mais marcas de prioridade no JMdict (ichi1, news1...).
usage: python scripts/add_alternative_readings.py
"""
import hashlib, json, os, re, shutil, warnings
warnings.filterwarnings('ignore')
ROOT = os.path.dirname(os.path.abspath(os.path.dirname(__file__)))
import pykakasi
from jamdict import Jamdict
from pycccedict.cccedict import CcCedict
from pypinyin import pinyin, Style
KK = pykakasi.kakasi(); JM = Jamdict(); CE = CcCedict()

OVERRIDE = {'二時': 'にじ'}

def macron(r):
    return r.replace('ou', 'ō').replace('oo', 'ō').replace('uu', 'ū')

def ja_read(t):
    core = t.replace('〜', '').replace('~', '').strip()
    if not core: return None, False
    if core in OVERRIDE: return OVERRIDE[core], False
    if re.fullmatch(r'[ぁ-ゖー]+', core): return t.replace('〜', '〜'), False
    if re.fullmatch(r'[ァ-ヺー]+', core): return t, False
    res = JM.lookup(core, lookup_chars=False)
    best = None
    for e in res.entries:
        for k in e.kanji_forms:
            if k.text == core:
                sc = len(k.pri)
                if best is None or sc > best[0]:
                    best = (sc, e)
    if best:
        r = best[1].kana_forms[0].text
        amb = sum(1 for e in res.entries if any(k.text == core for k in e.kanji_forms)) > 1
    else:
        r = ''.join(x['hira'] for x in KK.convert(core)); amb = True
    return ('〜' + r) if t.startswith('〜') else r, amb

def ja_rom(r):
    t = r.replace('〜', '')
    m = re.match(r'^(.+?)(の|に|で|な|する|さん|的)$', t)
    parts = [m.group(1), m.group(2)] if m and len(m.group(1)) >= 2 else [t]
    out = ' '.join(''.join(x['hepburn'] for x in KK.convert(q)) for q in parts)
    if 'ー' in r:
        for a, b in (('aa', 'ā'), ('ii', 'ī'), ('uu', 'ū'), ('ee', 'ē'), ('oo', 'ō')): out = out.replace(a, b)
    return ('~' if r.startswith('〜') else '') + macron(out)

def zh_read(t):
    core = t.replace('…', '').replace('~', '')
    py = [x[0] for x in pinyin(core, style=Style.TONE, heteronym=False)]
    return ''.join(py), False

def main():
    cp = os.path.join(ROOT, 'v2/catalog.json'); cat = json.load(open(cp, encoding='utf-8')); byid = {x['id']: x for x in cat['packages']}
    rep = {}
    for lang in ('ja', 'zh'):
        path = os.path.join(ROOT, 'v2/%s-core-v2.json' % lang)
        d = json.load(open(path, encoding='utf-8'))
        n = amb = 0
        for e in d['entries']:
            alts = [a for a in e.get('alternatives') or [] if a and a != e['text']]
            if not alts or e.get('core_status') == 'retired': continue
            m = {}
            for a in alts:
                r, ab = (ja_read(a) if lang == 'ja' else zh_read(a))
                if not r: continue
                m[a] = {'reading': r, 'romanization': ja_rom(r) if lang == 'ja' else r}
                n += 1; amb += 1 if ab else 0
            if m: e['alternatives_readings'] = m
        old = d['version']
        shutil.copy(path, os.path.join(ROOT, 'v2/previous/%s-core-v2-%s.json' % (lang, old)))
        a, b, c = map(int, old.split('.')); d['version'] = '%d.%d.%d' % (a, b, c + 1)
        d['notes'].append('%s: alternatives_readings — leitura e romanização das formas alternativas (%d; %d por JMdict ambíguo/fallback).' % (d['version'], n, amb))
        out = json.dumps(d, ensure_ascii=False, indent=1); open(path, 'w', encoding='utf-8').write(out); raw = out.encode()
        byid['%s-core-v2' % lang].update(version=d['version'], sha256=hashlib.sha256(raw).hexdigest(), size_bytes=len(raw))
        rep[lang] = (n, amb)
    a, b, c = map(int, cat['version'].split('.')); cat['version'] = '%d.%d.0' % (a, b + 1)
    cat['notes'].append('%s: alternatives_readings (ja, zh).' % cat['version'])
    open(cp, 'w', encoding='utf-8').write(json.dumps(cat, ensure_ascii=False, indent=2) + '\n')
    print(rep)
if __name__ == '__main__': main()
