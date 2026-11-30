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
                if l=='ja' and len(t)>=2 and len(u)>=2 and t[:-1]==u[:-1] and t[0]>'一': ok=True
            else:
                x,y=nrm(t),nrm(u); k=0
                while k<min(len(x),len(y)) and x[k]==y[k]: k+=1
                ok=(k>=max(4,min(len(x),len(y))-3) and p!=q) or any(y==pre+x or x==pre+y for pre in ('des','in','im','un','dis','ir'))
            if ok and not (i in used[l] and j in used[l]): out[l].append((i,j))
for l in L: print(l,len(out[l]))
json.dump(out,open(HERE+'pairs2.json','w'))
