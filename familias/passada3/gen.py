# Terceira passada: candidatos por idioma (independentes). Saída: familias/passada3/work/<lang>-{clusters,words}.json
import os,sys,json,re,unicodedata
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
sys.argv=[sys.argv[0]]
R=HERE+'../../v2/'
L=['pt-BR','en','ja','zh']
def nrm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
src=open(HERE+'../cand2.py').read()
ns={}
exec(src[src.index("SUF="):src.index("out={l:[]")],ns:=ns if False else {'unicodedata':unicodedata,'nrm':nrm})
ns=ns
deriv=ns['deriv']; SUF=ns['SUF']; PRE=ns['PRE']
os.makedirs(HERE+'work',exist_ok=True)
POS={'n','v','adj','adv'}
for l in L:
    d=json.load(open(R+f'{l}-core-v2.json'))
    fam={}
    for k,f in enumerate(d['families']['items']):
        for s,i in f['slots'].items(): fam[i]=(k,s,f['base'])
    E=[e for e in d['entries'] if e.get('kind')=='word' and e.get('part_of_speech') in POS and e.get('core_status') in (None,'search_only') and ' ' not in e['text'].strip()]
    words=[{'id':e['english_id'],'t':e['text'],'pos':e['part_of_speech'],'st':'membro' if e.get('family_of') else 'ativo','fam':fam.get(e['english_id'],[None])[0],'prio':e.get('study_priority')} for e in E]
    json.dump(words,open(HERE+f'work/{l}-words.json','w'),ensure_ascii=False)
    par={e['english_id']:e['english_id'] for e in E}
    def find(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for a in E:
        for b in E:
            if a['english_id']>=b['english_id'] or a['text']==b['text']: continue
            t,u=a['text'],b['text']
            if l in SUF:
                ok=any(u==t+s or t==u+s for s in SUF[l]) or any(u==x+t or t==x+u for x in PRE[l])
                hira=lambda c:'ぁ'<=c<='ゟ'
                if l=='ja' and len(t)>=2 and len(u)>=2 and hira(t[-1]) and hira(u[-1]) and t[:-1]==u[:-1] and not hira(t[0]): ok=True
            else:
                x,y=nrm(t),nrm(u); ok=deriv(l,x,y) or deriv(l,y,x)
            if ok: par[find(a['english_id'])]=find(b['english_id'])
    cl={}
    for e in E: cl.setdefault(find(e['english_id']),[]).append(e['english_id'])
    W={w['id']:w for w in words}
    out=[]
    for g in cl.values():
        if len(g)<2: continue
        fams={W[i]['fam'] for i in g}
        if len(fams)==1 and None not in fams: continue
        out.append([W[i] for i in sorted(g,key=lambda i:W[i]['prio'] or 9999)])
    out.sort(key=lambda g:g[0]['prio'] or 9999)
    json.dump(out,open(HERE+f'work/{l}-clusters.json','w'),ensure_ascii=False,indent=0)
    print(l,len(words),'clusters',len(out),sum(len(g) for g in out))
