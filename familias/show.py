import json,sys
import os
HERE=os.path.dirname(os.path.abspath(__file__))+'/'

R=os.path.join(HERE,'..','v2')+'/'
L=['pt-BR','en','ja','zh']
D={l:{e['english_id']:e for e in json.load(open(R+f'{l}-core-v2.json'))['entries']} for l in L}
G=json.load(open(HERE+'groups.json'))
a,b=int(sys.argv[1]),int(sys.argv[2])
for gi in range(a,min(b,len(G))):
    print(f'#{gi}')
    for i in G[gi]:
        e=D['en'][i]
        print(' ',e['part_of_speech'],' | '.join(D[l][i]['text'] if i in D[l] else '∅' for l in L))
