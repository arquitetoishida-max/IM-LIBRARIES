# Relatos de 29–30/11 (#531–#565). Núcleos 2.7.4, expressões 1.1.0, catálogo 1.6.4.
import os,sys,json,hashlib,shutil,re
HERE=os.path.dirname(os.path.abspath(__file__)); V2=os.path.join(HERE,'..','v2'); sys.path.insert(0,HERE)
from relatos_1130_cls import M,R
L=['pt-BR','en','ja','zh']; CORE,EXPR,CAT='2.7.4','1.1.0','1.6.4'
P={l:json.load(open(f'{V2}/{l}-core-v2.json')) for l in L}
X={l:json.load(open(f'{V2}/{l}-expressions-v2.json')) for l in L}
E={l:{e['english_id']:e for e in P[l]['entries']} for l in L}
log=[]
def alt(e,t):
    a=e.get('alternatives') or []
    if t not in a: e['alternatives']=[t]+a
# 1) #557/#558/#554/#535/#538: sem partícula/cópula no verbete (の, な, だ no ja; 的 no zh); a forma antiga vira alternativa.
NA_KEEP={'そんな','みんな','こんな','あんな','どんな','大きな','小さな','おかしな','いろんな'}
for e in P['ja']['entries']:
    t,pos=e['text'],e.get('part_of_speech')
    if e.get('core_status') in('retired','pending') or t.startswith('〜') or len(t)<3: continue
    suf=None
    if t.endswith('の') and pos in('adj','n'): suf=('の','no')
    elif t.endswith('な') and pos=='adj' and t not in NA_KEEP and not t.endswith(('大きな','小さな')): suf=('な','na')
    elif t.endswith('だ') and pos=='adj' and re.match(r'[\u4e00-\u9fff\u30a0-\u30ff]',t[-2]): suf=('だ','da')
    if not suf: continue
    k,r=suf; new=t[:-1]
    rd=e.get('reading') or ''; ro=e.get('romanization') or ''
    if rd.endswith(k): e['reading']=rd[:-1]
    if re.search(r'\s?'+r+'$',ro): e['romanization']=re.sub(r'\s?'+r+'$','',ro)
    else: log.append(('romaji?',t,ro))
    alt(e,t); e['text']=new; log.append(('ja',t,new))
for e in P['zh']['entries']:
    t,pos=e['text'],e.get('part_of_speech')
    if e.get('core_status') in('retired','pending') or pos!='adj' or not t.endswith('的') or len(t)<3 or t in('他妈的','亲爱的','这样的','那样的','怎样的','什么样的'): continue
    new=t[:-1]; alt(e,t); e['text']=new
    for f in('reading','romanization'):
        v=e.get(f) or ''
        if v.endswith(' de'): e[f]=v[:-3]
        elif v.endswith('de'): e[f]=v[:-2]
    log.append(('zh',t,new))
# 2) #552: は de saudação se lê "wa".
for i,ro in (('en:000004657','konban wa'),):
    E['ja'][i]['romanization']=ro
for e in P['ja']['entries']:
    if e['text']=='こんにちは': e['romanization']='konnichi wa'
# 3) descrições (#565, #555/#553, #559).
E['ja']['en:000000971']['description']='自然にできた、とても大きくて硬い石のかたまり。手で持てる小さな「石（いし）」とちがい、山や海岸にあるような大きなものを言う。'
E['ja']['en:000000121']['description']='理由やわけをたずねる言葉。「なぜ行かないの」のように質問で使う。会話では「どうして」「なんで」ともよく言う。理由を答えるときは「なぜなら〜からだ」と言う。'
E['ja']['en:000000095']['description']='前に言ったことの理由を、あとから説明するときに文のはじめに置く言葉。「なぜなら、雨が降っているからだ」のように、文の終わりの「から」「ので」といっしょに使う。質問の「なぜ」とちがい、答える側の言葉。'
E['ja']['en:000000095']['alternatives']=['だって']
E['ja']['en:000001066']['description']='遠くへ出かけて、いろいろな場所を見たり、すごしたりする。「海外を旅行する」のように使う。名詞の「旅行」に「する」がついた動詞。'
# 4) Expressões (#545–#549): palavra/composto → volta ao núcleo (VCU14); frase livre → sai. Nada apagado do núcleo.
for l in L:
    for i in M:
        e=E[l].get(i)
        if e and e.get('core_status') in('retired','pending'): e.pop('core_status',None); e.pop('moved_to',None)
    n0=len(X[l]['entries'])
    X[l]['entries']=[x for x in X[l]['entries'] if (x.get('source') or {}).get('english_id') not in set(M)|set(R)]
    log.append(('expr',l,n0,len(X[l]['entries'])))
c=E['en']['en:000003044']; c['text']='sleep overnight'; c['alternatives']=['stay overnight','crash at']; c['description']='To spend the night somewhere away from home: "sleep overnight at a friend\'s house".'
c=E['pt-BR']['en:000003044']; c['text']='pernoitar'; c['alternatives']=['dormir fora','dormir na casa de alguém']; c['description']='Passar a noite fora de casa: “pernoitar na casa de um amigo”, “pernoitar num hotel”.'
c=E['zh']['en:000003044']; c['text']='过夜'; c['reading']=c['romanization']='guòyè'; c['alternatives']=['住一晚']
c=E['pt-BR']['en:000003805']; c['alternatives']=['usina elétrica']; c['description']='Instalação que gera energia elétrica: “usina hidrelétrica”, “usina solar”.'
# grava
cat=json.load(open(f'{V2}/catalog.json'))
def put(pid,d,ver):
    p=f'{V2}/{pid}.json'; prev=f"{V2}/previous/{pid}-{json.load(open(p))['version']}.json"
    if not os.path.exists(prev): shutil.copy(p,prev)
    d['version']=ver; raw=json.dumps(d,ensure_ascii=False,indent=1).encode(); open(p,'wb').write(raw)
    for c in cat['packages']:
        if c['id']==pid: c.update(version=ver,sha256=hashlib.sha256(raw).hexdigest(),size_bytes=len(raw),**({'entry_count':len(d['entries'])} if 'entry_count' in c else {}))
for l in L: put(f'{l}-core-v2',P[l],CORE); put(f'{l}-expressions-v2',X[l],EXPR)
cat['version']=CAT
cat['notes'].append(f'{CAT}: core {CORE}, expressões {EXPR} — relatos 29–30/11: sem の/な/だ (ja) e 的 (zh) no verbete (forma antiga como alternativa); 93 palavras das expressões voltam ao núcleo, 64 frases livres saem; descrições 岩/なぜ/なぜなら/旅行する; konban wa.')
open(f'{V2}/catalog.json','w').write(json.dumps(cat,ensure_ascii=False,indent=2)+'\n')
json.dump(log,open('/tmp/relatos_log.json','w'),ensure_ascii=False,indent=0)
print(sum(1 for x in log if x[0]=='ja'),'ja',sum(1 for x in log if x[0]=='zh'),'zh',[x for x in log if x[0] in('expr',)],[x for x in log if x[0]=='romaji?'][:20])
