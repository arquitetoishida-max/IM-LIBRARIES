import json,unicodedata,re,sys
import os
HERE=os.path.dirname(os.path.abspath(__file__))+'/'

from collections import defaultdict
R=os.path.join(HERE,'..','v2')+'/'
L=['pt-BR','en','ja','zh']
def nrm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
D={}
for l in L:
    D[l]={e['english_id']:e for e in json.load(open(R+f'{l}-core-v2.json'))['entries'] if e.get('kind')=='word'}
POS={'n','v','adj','adv'}
ids=[i for i,e in D['en'].items() if e.get('part_of_speech') in POS]
prio={i:D['en'][i].get('study_priority',99999) for i in ids}
han=lambda s:{c for c in s if '一'<=c<='鿿'}
def link(l,a,b):
    ea,eb=D[l].get(a),D[l].get(b)
    if not ea or not eb: return False
    ta,tb=ea['text'],eb['text']
    if ta==tb: return False
    if l in('ja','zh'): return bool(han(ta)&han(tb))
    x,y=nrm(ta),nrm(tb)
    if ' ' in x or ' ' in y: return False
    k=0
    while k<min(len(x),len(y)) and x[k]==y[k]: k+=1
    # prefixed (des-, in-, un-, dis-)
    for p in ('des','in','im','un','dis','ir','i'):
        if y.startswith(p) and x==y[len(p):len(p)+len(x)] and len(x)>=4: return True
        if x.startswith(p) and y==x[len(p):len(p)+len(y)] and len(y)>=4: return True
    return k>=max(4,min(len(x),len(y))-3)
out=[]
N=int(sys.argv[1]) if len(sys.argv)>1 else 4000
sel=[i for i in ids]
for ii,a in enumerate(sel):
    for b in sel[ii+1:]:
        if prio[a]>N and prio[b]>N: continue
        votes=[l for l in L if link(l,a,b)]
        if len(votes)>=2: out.append((a,b,votes))
print(len(out))
json.dump(out,open(HERE+'pairs.json','w'))
