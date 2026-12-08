#!/usr/bin/env python3
"""Tabela de distância entre conceitos (MULTILANG #173) — vale para todos os idiomas (chave = english_id).

Régua: 1 quase sinônimos (centro/meio) · 2 mesmo campo (ver/olhar, cão/gato) · 3 relacionados de uso
(caro/preço/desconto). 0 não é gravado (mesmo conceito). Antônimos e derivados da mesma família ficam fora.

Sinais (conteúdo editorial próprio; nenhuma base CC BY-SA é copiada):
  - colisão de tradução: em quantos dos 13 dicionários dois conceitos diferentes viram a mesma palavra
  - Open English WordNet 2024 (CC BY 4.0, citado): mesmo synset, 'similar'/'also', hiperônimo/irmãos
  - vetores de palavras en_core_web_lg (spaCy, MIT): semelhança/associação de uso
  - classe gramatical, ambientes do VCU, antônimos e famílias dos próprios dicionários
Uso: python3 build_relations.py <oewn.xml> [saida.json]
"""
import collections, glob, gzip, itertools, json, os, re, sys
import numpy as np
import xml.etree.ElementTree as ET

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
BIG = ['pt-BR', 'en', 'ja', 'zh']
POSMAP = {'n': 'n', 'v': 'v', 'adj': 'a', 'adv': 'r'}
GRAMMAR_ENV = {'grammar', 'functional_grammar', 'core_coverage_review'}

def load(lang):
    return json.load(open(f'{ROOT}/v2/{lang}-core-v2.json'))

def norm(t):
    t = (t or '').strip().lower()
    t = re.sub(r'^(to|a|an|the|o|a|os|as|um|uma) ', '', t)
    return t

def main():
    oewn = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else f'{ROOT}/novrev/relations/relations.json'
    en = load('en')
    C = {}
    for e in en['entries']:
        i = e.get('english_id')
        if not i or e.get('core_status') in ('retired', 'pending'): continue
        C[i] = dict(text=e['text'], desc=e.get('description_en') or e.get('description') or '', pos=e.get('part_of_speech'), env=set(e.get('environments') or []), ant=set(e.get('antonyms') or []))
    fam = collections.defaultdict(set)
    for lang in BIG:
        d = load(lang)
        for e in d['entries']:
            i = e.get('english_id')
            if i in C:
                C[i]['env'] |= set(e.get('environments') or [])
                C[i]['ant'] |= set(e.get('antonyms') or [])
        for it in (d.get('families') or {}).get('items', []):
            ids = set()
            for v in (it.values() if isinstance(it, dict) else []):
                if isinstance(v, str) and v.startswith('en:'): ids.add(v)
                if isinstance(v, list): ids |= {x for x in v if isinstance(x, str) and x.startswith('en:')}
                if isinstance(v, dict): ids |= {x for x in v.values() if isinstance(x, str) and x.startswith('en:')}
            for a in ids: fam[a] |= ids
    ids = sorted(C)
    print('conceitos', len(ids), file=sys.stderr)
    # ---- colisões
    votes = collections.Counter(); vlangs = collections.defaultdict(set)
    for f in sorted(glob.glob(f'{ROOT}/v2/*-core-v2.json')):
        lang = os.path.basename(f).replace('-core-v2.json', '')
        if lang == 'pt-PT': continue
        by = collections.defaultdict(set)
        for e in json.load(open(f))['entries']:
            i = e.get('english_id')
            if i not in C or e.get('core_status') in ('retired', 'pending'): continue
            for t in [e.get('text')] + list(e.get('alternatives') or []):
                if t: by[norm(t)].add(i)
        for t, s in by.items():
            if 1 < len(s) <= 4:
                for a, b in itertools.combinations(sorted(s), 2):
                    votes[a, b] += 1; vlangs[a, b].add(lang)
    # ---- WordNet
    lemma_syn = collections.defaultdict(list); rel = collections.defaultdict(set); hyper = collections.defaultdict(set); wn_ant = set()
    sense_syn = {}
    for ev, el in ET.iterparse(oewn, events=('end',)):
        tag = el.tag
        if tag == 'LexicalEntry':
            lem = el.find('Lemma')
            key = (lem.get('writtenForm').lower(), lem.get('partOfSpeech').replace('s', 'a'))
            for s in el.findall('Sense'):
                lemma_syn[key].append(s.get('synset'))
                sense_syn[s.get('id')] = s.get('synset')
                for r in s.findall('SenseRelation'):
                    if r.get('relType') == 'antonym': wn_ant.add((s.get('synset'), r.get('target')))
            el.clear()
        elif tag == 'Synset':
            sid = el.get('id')
            for r in el.findall('SynsetRelation'):
                t = r.get('relType')
                if t in ('similar', 'also'): rel[sid].add(r.get('target'))
                elif t == 'hypernym': hyper[sid].add(r.get('target'))
            el.clear()
    wn_ant = {(a, sense_syn.get(b)) for a, b in wn_ant}
    def syns(i):
        c = C[i]; p = POSMAP.get(c['pos'])
        if not p: return []
        return lemma_syn.get((norm(c['text']), p), [])[:3]
    S = {i: syns(i) for i in ids}
    def wn_dist(a, b):
        A, B = set(S[a]), set(S[b])
        if not A or not B: return None
        if any((x, y) in wn_ant or (y, x) in wn_ant for x in A for y in B): return 'ant'
        if A & B: return 0
        if any(rel[x] & B for x in A) or any(rel[y] & A for y in B): return 1
        HA = set().union(*(hyper[x] for x in A)); HB = set().union(*(hyper[y] for y in B))
        if (HA & B) or (HB & A) or (HA & HB): return 2
        return None
    # ---- vetores
    import spacy
    nlp = spacy.load('en_core_web_lg', disable=['parser', 'ner', 'tagger', 'lemmatizer', 'attribute_ruler', 'tok2vec', 'senter'])
    V = np.zeros((len(ids), 300), dtype=np.float32)
    for k, i in enumerate(ids):
        toks = re.findall(r"[a-z']+", norm(C[i]['text']))
        if len(toks) > 1: toks = [w for w in toks if not nlp.vocab[w].is_stop and w not in ('get', 'go', 'turn', 'put', 'take', 'make', 'do', 'have', 'be')] or toks
        ws = [w for w in toks if nlp.vocab.has_vector(w)]
        if ws: V[k] = np.mean([nlp.vocab.get_vector(w) for w in ws], axis=0)
    nv = np.linalg.norm(V, axis=1); nv[nv == 0] = 1; V /= nv[:, None]
    SIM = V @ V.T
    # vetor da definição em inglês: separa os sentidos de palavras ambíguas (book = reservar ≠ livro)
    D = np.zeros((len(ids), 300), dtype=np.float32)
    for k, i in enumerate(ids):
        ws = [w for w in re.findall(r"[a-z']+", (C[i]['desc'] or '').lower()) if not nlp.vocab[w].is_stop and nlp.vocab.has_vector(w)]
        D[k] = np.mean([nlp.vocab.get_vector(w) for w in ws], axis=0) if ws else V[k]
    nd = np.linalg.norm(D, axis=1); nd[nd == 0] = 1; D /= nd[:, None]
    DSIM = D @ D.T
    idx = {i: k for k, i in enumerate(ids)}
    content = {i for i in ids if C[i]['pos'] in POSMAP}
    # ---- distâncias
    out_rel = collections.defaultdict(list); stats = collections.Counter()
    cand = set(votes)
    for k, i in enumerate(ids):
        if i not in content: continue
        top = np.argsort(-SIM[k])[1:60]
        for j in top:
            if SIM[k, j] >= 0.45 and ids[j] in content: cand.add(tuple(sorted((i, ids[j]))))
    for a, b in cand:
        if a not in content or b not in content: continue
        ca, cb = C[a], C[b]
        if b in ca['ant'] or a in cb['ant'] or b in fam.get(a, ()) or norm(ca['text']) == norm(cb['text']): continue
        v = float(SIM[idx[a], idx[b]]); dv = float(DSIM[idx[a], idx[b]]); n = votes.get((a, b), 0)
        nb = len(vlangs.get((a, b), set()) & set(BIG))
        same_pos = ca['pos'] == cb['pos']
        wd = wn_dist(a, b) if same_pos else None
        if wd == 'ant': continue
        d = None
        if same_pos and ((nb >= 1 and (wd in (0, 1) or v >= 0.45)) or (nb >= 2 and v >= 0.35) or (wd in (0, 1) and v >= 0.55)):
            d = 1
        elif same_pos and ca['pos'] in ('n', 'v', 'adj') and dv >= 0.55 and ((wd == 2 and v >= 0.55) or (n >= 2 and v >= 0.50) or v >= 0.72):
            d = 2
        elif ca['pos'] in ('n', 'v', 'adj') and cb['pos'] in ('n', 'v', 'adj'):
            envs = (ca['env'] & cb['env']) - GRAMMAR_ENV
            if (v >= 0.60 and dv >= 0.60) or (envs and v >= 0.45 and dv >= 0.55): d = 3
        if d is None: continue
        score = 0.6 * v + 0.4 * dv + 0.08 * n + (0.3 if wd in (0, 1) else 0)
        langs = sorted(vlangs.get((a, b), ()))
        out_rel[a].append((score, b, d, langs)); out_rel[b].append((score, a, d, langs))
    # relacionados: só pares mútuos (cada um entre os 12 melhores do outro) — corta palavras genéricas que
    # puxam tudo (get, say, want)
    top3 = {a: {b for _, b, d, _ in sorted([x for x in lst if x[2] == 3], reverse=True)[:12]} for a, lst in out_rel.items()}
    for a in list(out_rel):
        out_rel[a] = [x for x in out_rel[a] if x[2] != 3 or (x[1] in top3.get(a, ()) and a in top3.get(x[1], ()))]
    caps = {1: 5, 2: 5, 3: 8}
    final = {}
    for a, lst in out_rel.items():
        keep = []
        for d in (1, 2, 3):
            ds = sorted([x for x in lst if x[2] == d], reverse=True)[:caps[d]]
            keep += [[b, d, langs] for s, b, d, langs in ds]
        if keep: final[a] = keep
        for x in keep: stats[x[1]] += 1
    json.dump({'version': 1, 'scale': {'1': 'quase sinônimos', '2': 'mesmo campo', '3': 'relacionados de uso'},
               'sources': ['colisões entre os dicionários ISHIDA MULTILANG', 'Open English WordNet 2024 (CC BY 4.0)', 'spaCy en_core_web_lg (MIT)'],
               'relations': final}, open(out, 'w'), ensure_ascii=False, indent=0)
    print('conceitos com relação', len(final), 'ligações por distância', dict(stats), file=sys.stderr)

if __name__ == '__main__':
    main()
