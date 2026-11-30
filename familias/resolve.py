import json,re,sys
import os
HERE=os.path.dirname(os.path.abspath(__file__))+'/'

R=os.path.join(HERE,'..','v2')+'/'
L={'pt':'pt-BR','en':'en','ja':'ja','zh':'zh'}
D={l:{e['english_id']:e for e in json.load(open(R+f'{l}-core-v2.json'))['entries']} for l in L.values()}
G=json.load(open(HERE+'groups.json'))
SL={'V':'verbo','A':'adjetivo','S':'substantivo','C':'contrario','G':'agente','Q':'qualidade','D':'adverbio','P':'pode'}
fams={l:[] for l in L.values()}; used={l:{} for l in L.values()}; err=[]
cur=None
G2={}
import os as _os
def lines():
    for ln in open(HERE+'decisions.txt',encoding='utf8'): yield ln
    if _os.path.exists(HERE+'decisions2.txt'):
        for ln in open(HERE+'decisions2.txt',encoding='utf8'): yield ln
GROUPS=G
for ln in lines():
    ln=ln.strip()
    if not ln or ln.startswith('//'): continue
    m2=re.match(r'@(\w+)#(\d+)\s*(.*)',ln)
    if m2:
        lk=m2.group(1); GROUPS=G2.setdefault(lk,json.load(open(HERE+f'groups2-{L[lk]}.json'))); cur=int(m2.group(2)); ln=lk+':'+m2.group(3)
    m=re.match(r'#(\d+)\s*(.*)',ln)
    if m: cur=int(m.group(1)); ln=m.group(2).strip(); GROUPS=G
    if not ln: continue
    lg,_,body=ln.partition(':')
    langs=list(L.values()) if lg.strip()=='all' else [L[x] for x in lg.strip().split(',')]
    for l in langs:
        for fam in body.split(';'):
            fam=fam.strip()
            if not fam or fam=='-': continue
            toks=re.findall(r'([VASCGQDP])([*=])(\d+)',fam)
            f={'base':None,'base_slot':None,'slots':{}}; texts=set()
            for s,k,n in toks:
                eid=GROUPS[cur][int(n)-1]
                if eid not in D[l]: err.append(f'#{cur} {l} row{n} ausente'); continue
                t=D[l][eid]['text']
                if t in texts: err.append(f'#{cur} {l} texto repetido {t}')
                texts.add(t)
                if SL[s] in f['slots']: err.append(f'#{cur} {l} slot duplo {s}')
                f['slots'][SL[s]]=eid
                if k=='*': f['base'],f['base_slot']=eid,SL[s]
                if eid in used[l]: err.append(f'#{cur} {l} {t} já em #{used[l][eid]}')
                used[l][eid]=cur
            if not f['base'] or len(f['slots'])<2: err.append(f'#{cur} {l} família inválida: {fam}'); continue
            fams[l].append(f)
print('\n'.join(err) or 'ok'); print({l:len(v) for l,v in fams.items()})
if '--show' in sys.argv:
    for l,v in fams.items():
        for f in v[-int(sys.argv[-1]):]: print(l,' '.join((('*' if e==f['base'] else '')+s[:3]+'='+D[l][e]['text']) for s,e in f['slots'].items()))
json.dump(fams,open(HERE+'families.json','w'),ensure_ascii=False)
# pacotes publicáveis por idioma (fora do catálogo até o APK suportar)
ORDER=['verbo','adjetivo','substantivo','contrario','agente','qualidade','adverbio','pode']
for l,v in fams.items():
    out={'schema_version':1,'kind':'ishida-families','language':l,'slot_order':ORDER,
         'rules':'docs: familias/FAMILIAS.md','families':[{'base':f['base'],'base_slot':f['base_slot'],'slots':{s:f['slots'][s] for s in ORDER if s in f['slots']}} for f in v]}
    json.dump(out,open(os.path.join(HERE,'..','v2','families',f'{l}-families-v1.json'),'w'),ensure_ascii=False,indent=1)
