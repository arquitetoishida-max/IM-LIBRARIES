# segunda passada: candidatos de um idioma só (pt/en por prefixo, ja/zh por sufixo regular)
import os,json,re,unicodedata
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
R=os.path.join(HERE,'..','v2')+'/'
L=['pt-BR','en','ja','zh']
D={l:{e['english_id']:e for e in json.load(open(R+f'{l}-core-v2.json'))['entries'] if e.get('kind')=='word'} for l in L}
F=json.load(open(HERE+'families.json'))
used={l:{i for f in F[l] for i in f['slots'].values()} for l in L}
POS={'n','v','adj','adv'}
def nrm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
SUF={'ja':['する','な','の','に','さ','的な','的に','性','者','家','化','く','み','い'],'zh':['的','地','性','者','家','化','度']}
PRE={'ja':['不','無','非','未'],'zh':['不','无','非','未']}
SX={'pt-BR':['mente','idade','dade','cao','coes','mento','dor','dora','ista','vel','oso','osa','al','ivo','ancia','encia','eza','ez','ura','ado','ido','agem','eiro','eira','ico','ica','nte'],
    'en':['ly','ness','ity','tion','sion','ation','ment','er','or','ist','able','ible','ful','less','ous','al','ive','ance','ence','y','ing','ed','ic','ical','ship','hood']}
PX={'pt-BR':['des','in','im','i'],'en':['un','in','im','dis','ir','il']}
def stems(l,x):
    r={x}
    if l=='pt-BR':
        for e in ('ar','er','ir','o','a','e','os','as'):
            if x.endswith(e) and len(x)-len(e)>=3: r.add(x[:-len(e)])
    else:
        for e in ('e','y','le'):
            if x.endswith(e) and len(x)-len(e)>=3: r.add(x[:-len(e)]+('i' if e=='y' else ''))
            if x.endswith(e) and len(x)-len(e)>=3: r.add(x[:-len(e)])
    return r
def deriv(l,x,y):
    if any(y==p+x for p in PX[l]) and len(x)>=4: return True
    for st in stems(l,x):
        for sfx in SX[l]:
            if y==st+sfx: return True
            if l=='pt-BR' and sfx in('cao','mento','dor','vel','nte','ado','ido') and y==st+'a'+sfx: return True
    return False
out={l:[] for l in L}
for l in L:
    ws=[(i,e['text'],e.get('part_of_speech')) for i,e in D[l].items() if e.get('part_of_speech') in POS and ' ' not in e['text']]
    by={}
    for i,t,p in ws: by.setdefault(t,[]).append(i)
    for i,t,p in ws:
        for j,u,q in ws:
            if i>=j or t==u: continue
            if l in SUF:
                ok=any(u==t+s or t==u+s for s in SUF[l]) or any(u==x+t or t==x+u for x in PRE[l])
                # verbo/adjetivo japonês: mesma raiz (書く/書き, 美しい/美しさ)
                hira=lambda c:'\u3041'<=c<='\u309f'
                if l=='ja' and len(t)>=2 and len(u)>=2 and hira(t[-1]) and hira(u[-1]) and t[:-1]==u[:-1] and not hira(t[0]): ok=True
            else:
                x,y=nrm(t),nrm(u)
                ok=deriv(l,x,y) or deriv(l,y,x)
            if ok and not (i in used[l] and j in used[l]): out[l].append((i,j))
for l in L: print(l,len(out[l]))
json.dump(out,open(HERE+'pairs2.json','w'))
