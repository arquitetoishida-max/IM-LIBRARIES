import json
import os
HERE=os.path.dirname(os.path.abspath(__file__))+'/'

from collections import defaultdict
R=os.path.join(HERE,'..','v2')+'/'
L=['pt-BR','en','ja','zh']
D={l:{e['english_id']:e for e in json.load(open(R+f'{l}-core-v2.json'))['entries']} for l in L}
P=[p for p in json.load(open(HERE+'pairs.json')) if ('pt-BR' in p[2] or 'en' in p[2])]
par={}
def f(x):
    par.setdefault(x,x)
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
for a,b,v in P: par[f(a)]=f(b)
g=defaultdict(set)
for a,b,v in P: g[f(a)]|={a,b}
G=sorted(g.values(),key=lambda s:min(D['en'][i].get('study_priority',9e9) for i in s))
G=[sorted(s,key=lambda i:D['en'][i].get('study_priority',9e9)) for s in G]
json.dump(G,open(HERE+'groups.json','w'))
