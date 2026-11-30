import os,json,sys
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
R=os.path.join(HERE,'..','v2')+'/'
L=['pt-BR','en','ja','zh']
D={l:{e['english_id']:e for e in json.load(open(R+f'{l}-core-v2.json'))['entries']} for l in L}
P=json.load(open(HERE+'pairs2.json'))
F=json.load(open(HERE+'families.json'))
l=sys.argv[1]
fam_of={i:k for k,f in enumerate(F[l]) for i in f['slots'].values()}
# agrupa por componente
par={}
def f(x):
    par.setdefault(x,x)
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
for a,b in P[l]: par[f(a)]=f(b)
from collections import defaultdict
g=defaultdict(set)
for a,b in P[l]: g[f(a)]|={a,b}
G=sorted(g.values(),key=lambda s:min(D['en'][i].get('study_priority',9e9) for i in s))
G=[sorted(s,key=lambda i:D['en'][i].get('study_priority',9e9)) for s in G]
json.dump(G,open(HERE+f'groups2-{l}.json','w'))
a,b=int(sys.argv[2]),int(sys.argv[3])
for gi in range(a,min(b,len(G))):
    print(f'#{gi} '+' · '.join(f"{k+1}.{D[l][i]['text']}/{D[l][i]['part_of_speech']}"+(f"[F{fam_of[i]}]" if i in fam_of else '') for k,i in enumerate(G[gi])))
