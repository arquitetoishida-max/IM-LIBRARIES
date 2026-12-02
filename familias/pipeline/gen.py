# Etapa A: candidatos por dados (afixos + CC-CEDICT/JMdict + wordfreq). Saída: work/<lang>-cand.json
import json,os,re,sys,warnings
warnings.filterwarnings('ignore')
import wordfreq as wf
from pycccedict.cccedict import CcCedict
from jamdict import Jamdict
HERE=os.path.dirname(os.path.abspath(__file__))+'/'; V2=HERE+'../../v2/'
CE=CcCedict(); JM=Jamdict()
def zf(t,l): return wf.zipf_frequency(t,{'pt-BR':'pt'}.get(l,l))
def in_cedict(t): return bool(CE.get_entry(t))
_jc={}
def in_jmdict(t):
    if t not in _jc: _jc[t]=bool(JM.lookup(t,lookup_chars=False).entries)
    return _jc[t]
ZH={'agente':['者','员','家','师','手'],'qualidade':['性','度'],'verbo':['化'],'adverbio':['地'],'adjetivo':['的'],'pode':['可']}
ZH_NEG=['不','无','非','未','没']
JA={'agente':['者','家','手','員','士'],'qualidade':['さ','み'],'verbo':['化','する'],'adjetivo':['的','的な'],'adverbio':['に','く']}
JA_NEG=['不','無','非','未']
def forms(l,b,pos):
    out=[]  # (slot,derived,evidence)
    if l=='zh':
        if len(b)>=1:
            for s,sx in ZH.items():
                for x in sx:
                    if s=='pode' : out.append((s,x+b,f'rule:zh-{x}-prefix'))
                    else: out.append((s,b+x,f'rule:zh-{x}'))
            for x in ZH_NEG: out.append(('contrario',x+b,f'rule:zh-neg-{x}'))
    elif l=='ja':
        core=b
        if pos=='adj' and b.endswith('い'):
            stem=b[:-1]; out+= [('qualidade',stem+'さ','rule:ja-さ'),('qualidade',stem+'み','rule:ja-み'),('adverbio',stem+'く','rule:ja-く')]
        for s,sx in JA.items():
            for x in sx:
                if s=='adverbio' and x=='く': continue
                if s=='qualidade' and x in('さ','み'): continue
                out.append((s,b+x,f'rule:ja-{x}'))
        for x in JA_NEG: out.append(('contrario',x+b,f'rule:ja-neg-{x}'))
    elif l=='pt-BR':
        if pos=='adj':
            f=b[:-1]+'a' if b.endswith('o') else b
            out.append(('adverbio',f+'mente','rule:pt-mente'))
            for p in('in','im','des','i'): out.append(('contrario',p+b,f'rule:pt-neg-{p}'))
            out+= [('qualidade',b+'idade','rule:pt-idade'),('qualidade',(b[:-1] if b[-1] in 'oae' else b)+'eza','rule:pt-eza'),('qualidade',b+'dade','rule:pt-dade'),('qualidade',b+'ez','rule:pt-ez')]
        if pos=='v':
            st=b[:-2]
            out+= [('agente',st+'dor','rule:pt-dor'),('agente',st+'edor','rule:pt-edor'),('substantivo',st+'ção','rule:pt-ção'),('substantivo',st+'mento','rule:pt-mento'),('adjetivo',st+'ável','rule:pt-ável'),('adjetivo',st+'ível','rule:pt-ível'),('pode',st+'ável','rule:pt-ável')]
            for p in('des','in','re'): out.append(('contrario',p+b,f'rule:pt-neg-{p}'))
    elif l=='en':
        if pos=='adj':
            out+= [('adverbio',b+'ly','rule:en-ly'),('adverbio',(b[:-1]+'ily') if b.endswith('y') else b+'ly','rule:en-ly'),('qualidade',b+'ness','rule:en-ness'),('qualidade',(b[:-1]+'iness') if b.endswith('y') else b+'ness','rule:en-ness'),('qualidade',b+'ity','rule:en-ity')]
            for p in('un','in','im','dis','ir','il'): out.append(('contrario',p+b,f'rule:en-neg-{p}'))
        if pos=='v':
            out+= [('agente',b+'er','rule:en-er'),('agente',b+'r','rule:en-er'),('agente',b+'or','rule:en-or'),('substantivo',b+'ment','rule:en-ment'),('substantivo',b+'ion','rule:en-ion'),('pode',b+'able','rule:en-able'),('adjetivo',b+'ful','rule:en-ful')]
            for p in('un','dis','re'): out.append(('contrario',p+b,f'rule:en-neg-{p}'))
        if pos=='n':
            out+= [('adjetivo',b+'y','rule:en-y'),('adjetivo',b+'ful','rule:en-ful'),('adjetivo',b+'less','rule:en-less')]
    return out
MINZ={'zh':3.2,'ja':3.2,'pt-BR':3.0,'en':3.0}
MAXB={'zh':4,'ja':6,'pt-BR':30,'en':30}
def valid(l,t):
    if l=='zh': return in_cedict(t)
    if l=='ja': return in_jmdict(t)
    return True
for l in ['zh','ja','pt-BR','en']:
    d=json.load(open(V2+f'{l}-core-v2.json')); E=d['entries']
    byt={}
    for e in E:
        if e.get('core_status')!='retired': byt.setdefault(e['text'],[]).append(e)
    fam={}
    for k,f in enumerate(d['families']['items']):
        for s,i in f['slots'].items(): fam[i]=(k,s)
    cand=[]
    for e in E:
        if e.get('core_status') not in(None,'search_only') or e.get('kind')!='word' or ' ' in e['text'].strip(): continue
        b=e['text']; pos=e.get('part_of_speech')
        if len(b)>MAXB[l] or pos not in('n','v','adj','adv'): continue
        for s,t,ev in forms(l,b,pos):
            if t==b or ' ' in t: continue
            z=zf(t,l)
            if z<MINZ[l] or not valid(l,t): continue
            ex=[x for x in byt.get(t,[]) if x['english_id']!=e['english_id']]
            cand.append({'base':e['english_id'],'btext':b,'bpos':pos,'bfam':fam.get(e['english_id'],[None])[0],'slot':s,'text':t,'zipf':round(z,2),'ev':ev,'ids':[x['english_id'] for x in ex],'idfam':[fam.get(x['english_id'],[None])[0] for x in ex]})
    json.dump(cand,open(HERE+f'work/{l}-cand.json','w'),ensure_ascii=False,indent=0)
    ex=sum(1 for c in cand if c['ids']); print(l,'candidatos',len(cand),'com id existente',ex,'novas',len(cand)-ex,flush=True)
