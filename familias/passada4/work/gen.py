# -*- coding: utf-8 -*-
import json
# cada conceito: (key, level, pos, hints{pt,en,ja,zh -> (base,slot,must)}, pt, en, ja, zh)
# pt/en: (text, alts, desc, desc_en) ; ja: (text, alts, reading, romaji, desc) ; zh: (text, alts, pinyin, desc)
# desc_en is shared per concept (second field of C)
C=[]
def c(level,pos,den,hints,pt,en,ja,zh): C.append((level,pos,den,hints,pt,en,ja,zh))

c("A2","adj","Not happy; feeling sad or bothered.",
 {"pt":("feliz","contrario",None),"en":("happy","contrario",None),"ja":("幸せ","contrario",None),"zh":None},
 ("infeliz",["triste"],"Que não está feliz; que se sente triste ou incomodado com a vida."),
 ("unhappy",["sad"],"Not happy; feeling sad or bothered by something."),
 ("不幸",["不幸せ"],"ふこう","fukou","幸せではないこと。悲しい気持ちや、運が悪い状態をいう。"),
 ("不开心",["不快乐"],"bù kāixīn","心情不好，不高兴，觉得难过或烦恼。"))
c("A2","adv","In a happy way, with joy.",
 {"pt":("feliz","adverbio",None),"en":("happy","adverbio",None),"ja":("幸せ","adverbio",None),"zh":("高兴","adverbio",None)},
 ("felizmente",["alegremente"],"De modo feliz, com alegria e contentamento."),
 ("happily",["gladly","cheerfully"],"In a happy way, with joy and pleasure."),
 ("幸せに",["楽しく"],"しあわせに","shiawase ni","幸せな気持ちで。うれしそうに、楽しく過ごすようすをいう。"),
 ("高兴地",["开心地","快乐地"],"gāoxìng de","带着高兴的心情，开心地做某事。"))
c("B1","adj","Not good for the body or health.",
 {"pt":None,"en":("health","contrario",None),"ja":("健康","contrario",None),"zh":("健康","contrario",None)},
 ("pouco saudável",["insalubre","nada saudável"],"Que não faz bem à saúde, como uma comida ou um hábito ruins para o corpo."),
 ("unhealthy",["unwell"],"Not good for the body or health, such as food or habits that harm you."),
 ("不健康",["不健康な"],"ふけんこう","fukenkou","体や心によくないこと。健康ではない状態や習慣をいう。"),
 ("不健康",["不健康的"],"bù jiànkāng","对身体不好，或者身体状况不好。"))
c("B1","adv","In a calm way, waiting without getting upset.",
 {"pt":("paciente","adverbio",None),"en":("patient","adverbio",None),"ja":("我慢強い","adverbio",None),"zh":("有耐心","adverbio",None)},
 ("pacientemente",["com paciência"],"De modo paciente, esperando com calma, sem se irritar."),
 ("patiently",["calmly"],"In a calm way, waiting or trying without getting upset."),
 ("我慢強く",["辛抱強く"],"がまんづよく","gamanzuyoku","あせったり怒ったりせず、じっと待ったり続けたりするようす。"),
 ("耐心地",["有耐心地"],"nàixīn de","不着急、不发火，平静地等待或做事。"))
c("B1","adj","Not able to wait calmly; wanting things to happen fast.",
 {"pt":("paciente","contrario",None),"en":("patient","contrario",None),"ja":None,"zh":None},
 ("impaciente",["ansioso"],"Que não consegue esperar com calma e quer que as coisas aconteçam logo."),
 ("impatient",["restless"],"Not able to wait calmly; wanting things to happen right away."),
 ("せっかち",["せっかちな"],"せっかち","sekkachi","待つのが苦手で、何でもすぐにしたがる性格。"),
 ("不耐烦",["不耐烦的","没耐心"],"bù nàifán","没有耐心，等不及，容易觉得烦。"))
c("B1","adj","Not honest; telling lies or cheating.",
 {"pt":("honesto","contrario",None),"en":("honest","contrario",None),"ja":("正直","contrario",None),"zh":("诚实","contrario",None)},
 ("desonesto",["mentiroso"],"Que não é honesto; que mente ou engana os outros."),
 ("dishonest",["lying"],"Not honest; telling lies or cheating other people."),
 ("不正直",["不正直な"],"ふしょうじき","fushoujiki","うそをついたり、人をだましたりして、正直でないこと。"),
 ("不诚实",["不诚实的"],"bù chéngshí","说谎或欺骗别人，不老实。"))
c("B1","adj","Not careful; making mistakes by not paying attention.",
 {"pt":None,"en":("care","contrario",None),"ja":("注意","contrario",None),"zh":None},
 ("descuidado",["desatento","relaxado"],"Que não presta atenção e comete erros por falta de cuidado."),
 ("careless",["sloppy"],"Not careful; making mistakes because you do not pay attention."),
 ("不注意",["不注意な"],"ふちゅうい","fuchuui","よく気をつけないで、うっかりまちがえるようす。"),
 ("粗心",["粗心的","马虎"],"cūxīn","做事不仔细，不注意，容易出错。"))
c("A2","adj","Not useful; of no use.",
 {"pt":("usar","contrario",None),"en":("use","contrario",None),"ja":None,"zh":None},
 ("inútil",["sem utilidade"],"Que não serve para nada; que não tem utilidade."),
 ("useless",["worthless"],"Not useful; of no use for anything."),
 ("無駄",["無駄な","役に立たない"],"むだ","muda","役に立たないこと。使っても意味がないようす。"),
 ("没用",["没用的","无用"],"méiyòng","没有用处，不能帮上忙。"))
c("A2","adj","Having bad luck.",
 {"pt":None,"en":("luck","contrario",None),"ja":("運","contrario",None),"zh":None},
 ("azarado",["sem sorte"],"Que tem azar; a quem as coisas ruins acontecem com frequência."),
 ("unlucky",["unfortunate"],"Having bad luck; often meeting bad things by chance."),
 ("不運",["不運な"],"ふうん","fuun","運が悪いこと。よくないことが偶然起こるようす。"),
 ("倒霉",["倒霉的","不走运"],"dǎoméi","运气不好，总是遇到坏事。"))
c("B1","adv","By good luck; fortunately.",
 {"pt":None,"en":("luck","adverbio",None),"ja":("運","adverbio",None),"zh":None},
 ("por sorte",["com sorte"],"Por boa sorte; por acaso, de um jeito que acabou bem."),
 ("luckily",["fortunately"],"By good luck; something good happened by chance."),
 ("運よく",["幸運にも"],"うんよく","unyoku","運がよくて。偶然、うまくいったときに使う。"),
 ("幸好",["幸亏","幸运的是"],"xìnghǎo","碰巧有好运气，避免了坏结果。"))
c("B1","adj","Not complete; missing some parts.",
 {"pt":("completo","contrario",None),"en":("complete","contrario",None),"ja":("完全","contrario",None),"zh":("完整","contrario",None)},
 ("incompleto",["inacabado"],"Que não está completo; a que faltam algumas partes."),
 ("incomplete",["unfinished"],"Not complete; missing some parts."),
 ("不完全",["不完全な"],"ふかんぜん","fukanzen","全部そろっていないこと。足りない部分があるようす。"),
 ("不完整",["不完整的"],"bù wánzhěng","不齐全，缺少一些部分。"))
c("B1","adj","Not regular; not happening at the same times or in the same way.",
 {"pt":("regular","contrario",None),"en":("regular","contrario",None),"ja":None,"zh":None},
 ("irregular",["desigual"],"Que não é regular; que não acontece sempre no mesmo ritmo ou do mesmo jeito."),
 ("irregular",["uneven"],"Not regular; not happening at the same times or in the same way."),
 ("不規則",["不規則な"],"ふきそく","fukisoku","きまりや順番がなく、ふぞろいなこと。"),
 ("不规则",["不规则的"],"bù guīzé","没有固定规律，时间或形状不整齐。"))
c("B1","adj","Not expected; coming as a surprise.",
 {"pt":("esperar","contrario","adjetivo"),"en":("expect","contrario",None),"ja":None,"zh":None},
 ("inesperado",["imprevisto"],"Que ninguém esperava; que aparece de surpresa."),
 ("unexpected",["surprising"],"Not expected; coming as a surprise."),
 ("思いがけない",["予想外の"],"おもいがけない","omoigakenai","考えてもいなかった。予想しなかったことが起こるようす。"),
 ("意想不到",["意想不到的","没想到"],"yìxiǎng bú dào","没有预料到，让人感到意外。"))
c("A2","v","To stop being seen; to go away from sight.",
 {"pt":("aparecer","contrario",None),"en":("appear","contrario",None),"ja":None,"zh":None},
 ("desaparecer",["sumir"],"Deixar de ser visto; sair de onde estava e não ser mais encontrado."),
 ("disappear",["vanish"],"To stop being seen; to go away so nobody can find it."),
 ("消える",["なくなる"],"きえる","kieru","見えなくなる。そこにあったものが、なくなること。"),
 ("消失",["不见","消失不见"],"xiāoshī","不再出现，看不见了。"))
c("A2","adv","In a quiet way, making little or no noise.",
 {"pt":None,"en":("quiet","adverbio",None),"ja":("静か","adverbio",None),"zh":("安静","adverbio",None)},
 ("silenciosamente",["baixinho"],"De modo silencioso, sem fazer barulho."),
 ("quietly",["silently"],"In a quiet way, making little or no noise."),
 ("静かに",["そっと"],"しずかに","shizuka ni","音を立てないで。おとなしく、落ち着いたようす。"),
 ("安静地",["静静地","悄悄地"],"ānjìng de","不发出声音，平静地做某事。"))
c("B1","adv","In a sad way, with sadness.",
 {"pt":("triste","adverbio",None),"en":("sad","adverbio",None),"ja":("悲しい","adverbio",None),"zh":("难过","adverbio",None)},
 ("tristemente",["com tristeza"],"De modo triste, com tristeza."),
 ("sadly",["sorrowfully"],"In a sad way, with sadness."),
 ("悲しそうに",["悲しげに"],"かなしそうに","kanashisou ni","悲しい気持ちがあらわれているようすで。"),
 ("难过地",["伤心地"],"nánguò de","带着难过的心情，伤心地做某事。"))
c("B1","adv","In a beautiful way; very well and nicely.",
 {"pt":("beleza","adverbio",None),"en":("beauty","adverbio",None),"ja":None,"zh":("美","adverbio",None)},
 ("belamente",["lindamente"],"De modo belo, de um jeito muito bonito e agradável."),
 ("beautifully",["gorgeously"],"In a beautiful way; very nicely and pleasingly."),
 ("美しく",["きれいに"],"うつくしく","utsukushiku","見て美しいと思えるようすで。きれいに。"),
 ("美丽地",["漂亮地"],"měilì de","用很美的方式，做得非常漂亮。"))
c("B1","adv","With great force or power; very much.",
 {"pt":("forte","adverbio",None),"en":("strong","adverbio",None),"ja":("強い","adverbio",None),"zh":None},
 ("fortemente",["com força"],"De modo forte, com muita força ou intensidade."),
 ("strongly",["firmly"],"With great force or power; very much."),
 ("強く",["力強く"],"つよく","tsuyoku","力をこめて。気持ちや力が強いようすで。"),
 ("强烈地",["强力地"],"qiángliè de","非常用力，程度很深。"))
c("B1","adv","In a kind way, being nice to others.",
 {"pt":("gentil","adverbio",None),"en":("kind","adverbio","qualidade"),"ja":("優しい","adverbio",None),"zh":None},
 ("gentilmente",["amavelmente"],"De modo gentil, tratando os outros com bondade."),
 ("kindly",["gently"],"In a kind way, being nice to other people."),
 ("優しく",["親切に"],"やさしく","yasashiku","思いやりをもって。人にやわらかく接するようす。"),
 ("友好地",["亲切地","和善地"],"yǒuhǎo de","用友好、善意的态度对待别人。"))
c("B1","adv","In a proud way, feeling pleased about oneself or others.",
 {"pt":("orgulho","adverbio",None),"en":("pride","adverbio",None),"ja":("誇り","adverbio",None),"zh":None},
 ("orgulhosamente",["com orgulho"],"De modo orgulhoso, sentindo satisfação por si ou por alguém."),
 ("proudly",["with pride"],"In a proud way, feeling pleased about yourself or others."),
 ("誇らしげに",["堂々と"],"ほこらしげに","hokorashige ni","自慢に思っているようすで。胸をはって。"),
 ("自豪地",["骄傲地"],"zìháo de","带着自豪的心情，满意地做某事。"))
c("B1","adv","In a way that reaches the goal; with success.",
 {"pt":None,"en":("success","adverbio",None),"ja":None,"zh":("成功","adverbio",None)},
 ("com sucesso",["bem-sucedidamente"],"De um jeito que alcança o objetivo; tendo sucesso."),
 ("successfully",["well"],"In a way that reaches the goal; with success."),
 ("うまく",["見事に","無事に"],"うまく","umaku","ねらいどおりに。問題なく成功するようすで。"),
 ("成功地",["顺利地"],"chénggōng de","顺利地达到目的，取得成功。"))
c("A2","n","A person who dances.",
 {"pt":("dançar","agente",None),"en":("dance","agente",None),"ja":None,"zh":None},
 ("dançarino",["bailarino"],"Pessoa que dança, por hobby ou como profissão."),
 ("dancer",["performer"],"A person who dances, for fun or as a job."),
 ("ダンサー",["踊り手"],"だんさー","dansaa","おどる人。趣味や仕事としてダンスをする人。"),
 ("舞者",["舞蹈演员"],"wǔzhě","跳舞的人，爱好者或舞蹈表演者。"))
c("A2","n","A person who reads.",
 {"pt":("ler","agente",None),"en":("read","agente",None),"ja":("読む","agente",None),"zh":("读","agente",None)},
 ("leitor",["leitora"],"Pessoa que lê livros, jornais ou outros textos."),
 ("reader",["bookworm"],"A person who reads books, news or other texts."),
 ("読者",["読み手"],"どくしゃ","dokusha","本や新聞、記事などを読む人。"),
 ("读者",["阅读者"],"dúzhě","阅读书、报纸或文章的人。"))
c("A2","n","A person who paints pictures.",
 {"pt":("pintar","agente",None),"en":("paint","agente",None),"ja":None,"zh":("画","agente",None)},
 ("pintor",["pintora"],"Pessoa que pinta quadros ou paredes como atividade ou profissão."),
 ("painter",["artist"],"A person who paints pictures or paints walls and houses."),
 ("画家",["絵描き"],"がか","gaka","絵をかくことを仕事や生きがいにしている人。"),
 ("画家",["画师"],"huàjiā","以画画为职业或专长的人。"))
c("B1","n","A person who listens.",
 {"pt":("ouvir","agente",None),"en":("listen","agente",None),"ja":("聞く","agente","聞くこと"),"zh":None},
 ("ouvinte",["ouvidor"],"Pessoa que ouve alguém falar ou que escuta rádio ou música."),
 ("listener",["audience member"],"A person who listens, for example to someone speaking or to the radio."),
 ("聞き手",["聞く人"],"ききて","kikite","話や音楽、ラジオなどを聞く人。"),
 ("听众",["听者"],"tīngzhòng","听别人讲话、听广播或听音乐的人。"))
c("A2","n","A person who sells things.",
 {"pt":("vender","agente",None),"en":("sell","agente",None),"ja":("売る","agente",None),"zh":("卖","agente",None)},
 ("vendedor",["vendedora"],"Pessoa que vende produtos, em loja ou na rua."),
 ("seller",["vendor"],"A person who sells things, in a shop or on the street."),
 ("売り手",["売る人","販売者"],"うりて","urite","ものを売る人。"),
 ("卖家",["卖主","卖方"],"màijiā","出售东西的人。"))
c("A2","n","A person who travels.",
 {"pt":("viajar","agente",None),"en":("travel","agente",None),"ja":("旅行する","agente",None),"zh":("旅行","agente",None)},
 ("viajante",["viajor"],"Pessoa que viaja para lugares diferentes."),
 ("traveler",["traveller"],"A person who travels to different places."),
 ("旅行者",["旅人"],"りょこうしゃ","ryokousha","旅行をしている人。いろいろな場所へ行く人。"),
 ("旅行者",["旅客","旅游者"],"lǚxíngzhě","去不同地方旅行的人。"))
c("A2","n","A person who helps others.",
 {"pt":("ajudar","agente",None),"en":("help","agente",None),"ja":None,"zh":("帮助","agente","援助")},
 ("ajudante",["auxiliar"],"Pessoa que ajuda outra a fazer um trabalho."),
 ("helper",["assistant"],"A person who helps others do a job or task."),
 ("助っ人",["手伝い"],"すけっと","sukketto","人の仕事を手伝う人。困っているときに助けにくる人。"),
 ("帮手",["帮忙的人"],"bāngshou","帮别人做事的人。"))
c("A2","n","A person who plays or writes music as a job or hobby.",
 {"pt":("música","agente",None),"en":("music","agente",None),"ja":("音楽","agente",None),"zh":("音乐","agente",None)},
 ("músico",["música"],"Pessoa que toca um instrumento ou compõe música, por hobby ou profissão."),
 ("musician",["player"],"A person who plays an instrument or makes music."),
 ("音楽家",["ミュージシャン"],"おんがくか","ongakuka","楽器をひいたり、曲を作ったりする人。"),
 ("音乐家",["乐手","音乐人"],"yīnyuèjiā","演奏乐器或创作音乐的人。"))
c("B1","n","A person who swims.",
 {"pt":("nadar","agente",None),"en":("swim","agente",None),"ja":("泳ぐ","agente",None),"zh":("游泳","agente",None)},
 ("nadador",["nadadora"],"Pessoa que nada, por esporte ou lazer."),
 ("swimmer",["diver"],"A person who swims, for sport or for fun."),
 ("スイマー",["泳ぐ人","水泳選手"],"すいまー","suimaa","泳ぐ人。水泳をする人。"),
 ("游泳者",["泳者","游泳的人"],"yóuyǒngzhě","在水里游泳的人。"))
c("A2","n","A person who visits a place or a person.",
 {"pt":None,"en":None,"ja":None,"zh":None},
 ("visitante",["visita"],"Pessoa que vai a um lugar ou à casa de alguém para visitar."),
 ("visitor",["guest"],"A person who visits a place or another person."),
 ("訪問者",["訪れる人","来訪者"],"ほうもんしゃ","houmonsha","ある場所や人のところをたずねてくる人。"),
 ("访客",["来访者","客人"],"fǎngkè","到某地方或某人家里来访问的人。"))
c("A2","n","A person who works on a farm growing plants or animals.",
 {"pt":None,"en":None,"ja":None,"zh":None},
 ("agricultor",["fazendeiro","lavrador"],"Pessoa que trabalha no campo, plantando ou criando animais."),
 ("farmer",["grower"],"A person who works on a farm growing plants or keeping animals."),
 ("農家",["農民","農家の人"],"のうか","nouka","畑で作物を育てたり、動物を飼ったりする仕事の人。"),
 ("农民",["农夫","种地的"],"nóngmín","在农村种地、养牲畜的人。"))
c("A2","n","A person who steals things from others.",
 {"pt":None,"en":None,"ja":None,"zh":None},
 ("ladrão",["gatuno"],"Pessoa que rouba coisas dos outros."),
 ("thief",["robber"],"A person who steals things from others."),
 ("泥棒",["どろぼう","盗人"],"どろぼう","dorobou","人のものをぬすむ人。"),
 ("小偷",["窃贼","贼"],"xiǎotōu","偷别人东西的人。"))
c("A2","n","A person who travels to visit places for fun.",
 {"pt":None,"en":None,"ja":None,"zh":None},
 ("turista",["viajante de passeio"],"Pessoa que viaja para conhecer lugares, por diversão."),
 ("tourist",["sightseer"],"A person who travels to visit places for fun."),
 ("観光客",["旅行客","ツーリスト"],"かんこうきゃく","kankoukyaku","楽しみのために、名所などを見にきた旅行者。"),
 ("游客",["观光客","旅客"],"yóukè","为了游览观光而去旅行的人。"))
c("A2","v","To ask someone to come to a party or event.",
 {"pt":None,"en":None,"ja":None,"zh":None},
 ("convidar",["chamar"],"Pedir a alguém que venha a uma festa ou a um evento."),
 ("invite",["ask over"],"To ask someone to come to a party or an event."),
 ("招待する",["誘う","呼ぶ"],"しょうたいする","shoutai suru","パーティーや行事に来てほしいと人にたのむ。"),
 ("邀请",["请","约"],"yāoqǐng","请别人来参加聚会或活动。"))
c("A2","n","A request or card asking someone to come to an event.",
 {"pt":None,"en":None,"ja":None,"zh":None},
 ("convite",["chamado"],"Pedido ou cartão em que se convida alguém para uma festa ou evento."),
 ("invitation",["invite"],"A request or card asking someone to come to an event."),
 ("招待状",["招待","お誘い"],"しょうたいじょう","shoutaijou","パーティーや行事に来てほしいと伝える手紙やカード。"),
 ("邀请函",["请柬","请帖"],"yāoqǐnghán","请人参加聚会或活动的信或卡片。"))
c("A2","v","To do something special for a happy day or event.",
 {"pt":None,"en":None,"ja":None,"zh":None},
 ("comemorar",["celebrar"],"Fazer algo especial por um dia ou fato feliz, como aniversário ou vitória."),
 ("celebrate",["party"],"To do something special for a happy day or event, like a birthday."),
 ("祝う",["お祝いする"],"いわう","iwau","うれしいことや記念日を、みんなでよろこぶ。"),
 ("庆祝",["庆贺"],"qìngzhù","为喜事或纪念日举行活动，表示高兴。"))
c("A2","n","A special event or party for a happy occasion.",
 {"pt":None,"en":None,"ja":None,"zh":None},
 ("comemoração",["celebração"],"Festa ou evento especial por um dia ou fato feliz."),
 ("celebration",["party"],"A special event or party for a happy occasion."),
 ("お祝い",["祝賀"],"おいわい","oiwai","うれしいことや記念日をよろこぶ集まりや行事。"),
 ("庆典",["庆祝活动"],"qìngdiǎn","为喜事或节日举行的庆祝活动。"))
c("A2","adj","With many clouds in the sky.",
 {"pt":None,"en":None,"ja":None,"zh":None},
 ("nublado",["encoberto"],"Com muitas nuvens no céu, sem sol aparecendo."),
 ("cloudy",["overcast"],"With many clouds in the sky and little sun."),
 ("曇り",["くもり","曇った"],"くもり","kumori","空に雲が多く、太陽があまり見えない天気。"),
 ("多云",["阴天","多云的"],"duōyún","天空云很多，太阳不太明显。"))
c("A2","adj","With a lot of sun and a clear sky.",
 {"pt":None,"en":None,"ja":None,"zh":None},
 ("ensolarado",["de sol"],"Com muito sol e céu claro."),
 ("sunny",["bright"],"With a lot of sun and a clear sky."),
 ("晴れ",["晴れた","はれ"],"はれ","hare","空に雲が少なく、太陽が出ている天気。"),
 ("晴朗",["晴天","晴朗的"],"qínglǎng","天空明亮，阳光充足，没有什么云。"))
c("A2","adj","With a lot of wind blowing.",
 {"pt":None,"en":None,"ja":None,"zh":None},
 ("ventoso",["com vento"],"Com muito vento soprando."),
 ("windy",["breezy"],"With a lot of wind blowing."),
 ("風が強い",["風の強い"],"かぜがつよい","kaze ga tsuyoi","風がたくさんふいている天気やようす。"),
 ("风大",["有风","刮风"],"fēng dà","风刮得很强。"))

import re
L=['pt-BR','en','ja','zh']
D={l:json.load(open(f'/tmp/repo/v2/{l}-core-v2.json')) for l in L}
T={l:{e['english_id']:e['text'] for e in D[l]['entries']} for l in L}
alltexts={l:set() for l in L}
for l in L:
    for e in D[l]['entries']:
        alltexts[l].add(e['text'])
        alltexts[l].update(e.get('alternatives',[]))
mx=max(int(e['english_id'][3:]) for l in L for e in D[l]['entries'])
assert mx<5001, mx
def fam(l,basetext,slot,must):
    res=[]
    for it in D[l]['families']['items']:
        if T[l][it['base']]!=basetext: continue
        if must and must not in it['slots'] and not any(T[l][v]==must for v in it['slots'].values()): continue
        res.append(it)
    assert len(res)==1,(l,basetext,slot,must,len(res))
    it=res[0]
    assert slot not in it['slots'],(l,basetext,slot,'ocupado')
    return {"base":it['base'],"slot":slot,"base_text":basetext}
KEY={'pt':'pt-BR','en':'en','ja':'ja','zh':'zh'}
out=[]; used={l:set() for l in L}; errs=[]
for n,(lv,pos,den,hints,pt,en,ja,zh) in enumerate(C):
    eid='en:%09d'%(5001+n)
    ent={}
    ent['pt-BR']=dict(text=pt[0],alternatives=pt[1],description=pt[2],description_en=den)
    ent['en']=dict(text=en[0],alternatives=en[1],description=en[2],description_en=den)
    ent['ja']=dict(text=ja[0],alternatives=ja[1],reading=ja[2],romanization=ja[3],description=ja[4],description_en=den)
    ent['zh']=dict(text=zh[0],alternatives=zh[1],reading=zh[2],romanization=zh[2],description=zh[3],description_en=den)
    for l in L:
        t=ent[l]['text']
        if t in alltexts[l] or t in used[l]: errs.append((eid,l,t,'texto ja existe'))
        used[l].add(t)
    fh={}
    for k,l in KEY.items():
        h=hints[k]
        fh[l]=None if h is None else fam(l,*h)
    out.append(dict(english_id=eid,level=lv,pos=pos,family_hint=fh,entries=ent))
# slot duplicado entre conceitos
seen={}
for c_ in out:
    for l,h in c_['family_hint'].items():
        if h:
            k=(l,h['base'],h['slot'])
            if k in seen: errs.append((c_['english_id'],l,k,'slot repetido'))
            seen[k]=1
print(len(out),'conceitos');print(errs)
json.dump({"concepts":out},open('/tmp/repo/familias/passada4/out/new-words.json','w'),ensure_ascii=False,indent=1)
for l in L:
    print(l,sum(1 for c_ in out if not c_['family_hint'][l]),'sem encaixe')
