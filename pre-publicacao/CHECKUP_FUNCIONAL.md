# Checkup funcional pré-publicação (estilo checklist de avião)

ML (ISHIDA MULTILANG) + SkeL + dicionários (IM-LIBRARIES / LEXICON). Mesma lista nos quatro repositórios.
Escopo: os **4 grandes** (brasileiro pt-BR, en, ja, zh) e as **românicas** (es, fr, it) como idiomas nativos/interface e,
quando houver dicionário, como alvo. Fora do escopo como alvo por ora: alemão, holandês, norueguês, sueco, tagalo/filipino, hindi.

Como usar: cada linha é um cenário. Marcar ✔ só depois de ver acontecer no aparelho (ou no simulador, indicando qual).
Falhou → abrir issue e anotar o número na linha. Melhoria encontrada (não é erro) → anotar com 💡.
Rodar com redundância: a mesma função é conferida por mais de um caminho (tela, troca de idioma, backup, reabrir o app).

Legenda das matrizes:
- **NAT** = idioma nativo/interface: pt, en, ja, zh (+ es, fr, it quando existirem).
- **ALVO** = idioma estudado: en, ja, zh, pt (+ es, fr, it quando existirem).
- **ESC** = escrita: romaji / kana / kana+kanji (ja); pinyin / hanzi / ambos (zh); latina (en, pt, românicas).
- **REG** = registro: simples / polido (ja); inteiro / contraído (en).
- **POL** = afirmativo / negativo · presente / passado · pergunta.
- **TELA** = 360×640, 390×844, 412×915, tablet; zoom 85 / 100 / 115; texto do sistema pequeno / grande / máximo.
- **MÃO** = destro / canhoto.
- **TEMA** = claro / escuro / personalizado.

---

## 0. Pré-voo (antes de cada rodada)
- [ ] Versão do APK anotada (ML e SkeL) e branch/commit de origem.
- [ ] Aparelho: Android, idioma do sistema, fontes do sistema, TTS instalados (pt, en, ja, zh, es, fr, it), reconhecimento de voz offline.
- [ ] Instalação limpa **e** atualização por cima da versão anterior (os dois caminhos).
- [ ] Sem internet, Wi-Fi, dados móveis (os três estados aparecem em algum ponto da rodada).
- [ ] Backup do aparelho de teste feito antes (para conseguir voltar).

## 1. Idioma do usuário ("Seu idioma") — infra de interface
- [ ] Primeira abertura: idioma do sistema pt/en/ja/zh → app abre na mesma interface; outro idioma → inglês.
- [ ] Seletor "Seu idioma" em Opções e no segundo lugar (ML: janela Idiomas; SkeL: Perfil): mudar em um, o outro mostra o mesmo valor.
- [ ] Mudar o idioma: interface, idioma nativo e enunciados mudam juntos, sem reiniciar o app.
- [ ] Reabrir o app: o idioma escolhido continua.
- [ ] Restaurar backup feito em outro idioma: o que prevalece? (registrar comportamento; não pode misturar).
- [ ] NAT = ALVO (ex.: interface en estudando en): enunciado cai para o português (regra atual); interface não fica vazia.
- [ ] Toda tela visitada em cada NAT: nenhum texto em português sobrando (exceto nomes próprios: "Já sei", VCU14, Ishida).
- [ ] Texto que falta tradução cai para o inglês, nunca para o português misturado (ML); idem SkeL.
- [ ] Textos longos em ja/zh não estouram botões, chips, abas da barra de baixo (6 abas no SkeL), títulos e diálogos.
- [ ] Românicas (quando existirem): acentos, ç, ñ, ¿¡, aspas « » no fr, plural e gênero corretos nos textos com número ("1 card" / "2 cards").
- [ ] Números, datas e horas no formato do NAT (perfil, backups, estatísticas).
- [ ] Nomes dos idiomas na lista mostrados no próprio idioma (Brasileiro (Português), English, 日本語, 中文); sem pt-PT e no NAT nas outras telas.
- [ ] Teste de dicionário de interface: todo literal passado a tr() tem en/ja/zh (teste automático passa) e o texto faz sentido na tela (revisão humana).
- [ ] Futuro RTL (árabe/hebraico): registrar telas com posição fixa que precisarão de revisão (painel do polegar, rosetas, diagramas).

## 2. Enunciados no idioma nativo (#46) — SkeL
Para cada ALVO × NAT (≠ ALVO) × POL × REG × ESC:
- [ ] O enunciado sai no NAT e diz exatamente o que a resposta diz (sujeito, verbo, objeto, tempo, negação, pergunta).
- [ ] Sujeito: eu, você, ele, ela, nós, eles, vocês, o professor, a mãe, o amigo, o senhor (您) — pessoa e número certos no NAT.
- [ ] Objeto genérico × um × contado (2, 3…) × com adjetivo: artigo, plural e classificador certos (en a/an/plural; zh 个/本/杯…; ja 一つ/冊/杯…).
- [ ] Incontáveis com recipiente (chá → xícara/cup/杯).
- [ ] Palavras de tempo (ontem, hoje, amanhã, antes, agora há pouco) no lugar natural do NAT.
- [ ] Negativo + passado + pergunta juntos (ex.: "Você não comeu?") nos 3 NAT.
- [ ] Trocar uma palavra do banco por outra da mesma classe: o enunciado acompanha (nos 3 NAT).
- [ ] Adjetivos/advérbios do switch "Adjetivos" aparecem no enunciado no NAT.
- [ ] Frase sem sentido permitida (advérbio absurdo) não quebra o enunciado.
- [ ] Aba Formas/Tempos/Flexões: cada forma tem enunciado no NAT (lista completa de formas, todos os verbos).
- [ ] Rosetas: enunciado do exemplo (frase de quadro) no NAT.
- [ ] Menus de verbo/lugar mostram o significado no NAT.
- [ ] Japonês alvo: estruturas com duas orações (te, kara, node, kedo, tara, noni) seguem negativo/passado/verbo trocado no NAT.
- [ ] Japonês alvo: dia trocado para futuro (ontem→amanhã) muda o tempo do NAT.

## 3. SkeL — aba Frases (ja, zh, en)
- [ ] Todos os níveis abrem nos 3 alvos; nível sem passado avisa "Passado não muda esta estrutura".
- [ ] Slots: quantidade certa; palavras fixas de apoio ligadas/desligadas; "Todos os campos".
- [ ] Banco: tocar põe no primeiro slot livre; arrastar para um slot específico; tocar no slot devolve.
- [ ] Ordem alternativa aceita (tempo antes/depois do sujeito; please no início/fim).
- [ ] Palavras extras para confundir: nunca aceitas como certas.
- [ ] Conferir: marca em vermelho só as peças erradas; "Correto." com a frase inteira na ESC.
- [ ] Mostrar a resposta (lâmpada) monta a frase e não conta acerto.
- [ ] Voz: ouvir palavra ao tocar (switch) e frase inteira (alto-falante); voz certa por alvo.
- [ ] Histórico: 50 últimas acertadas; anterior/próxima; arrastar para os lados; restaura ao sair/voltar à aba e ao fechar o app.
- [ ] Aleatoriedade (verbo / palavras) ligada/desligada; mudar Negativo/Passado/Polido não sorteia nada quando desligada.
- [ ] Regra de não repetição (verbo, pessoa, objeto, lugar, adjetivo) com aleatório ligado.
- [ ] Botões de segurar: função sintática e tradução nas 3 abas e 3 alvos.
- [ ] Cores por função + legenda; desligadas não deixam resíduo.
- [ ] Japonês: Simples/Polido; Kana/Kana+kanji/Romaji + romaji de legenda; adjetivos i/na flexionados.
- [ ] Chinês: sem Simples/Polido; 吧 (convite), 吗 (pergunta), 您; classificadores e 两 × 二.
- [ ] Inglês: Inteiro/Contraído (don't, doesn't, didn't, I'm, won't, can't…); pergunta inverte; do-support; 3ª pessoa -s.
- [ ] "Já sei" do ML: vocabulário puxado; mínimo de ~5 por categoria; popup quando o ML tem pouco.

## 4. SkeL — formas e rosetas
- [ ] Japonês Flexões (lista) e ◎ (roseta): todos os verbos × todas as formas do nível; registros; tipos godan/ichidan/irregular por aba e integrados.
- [ ] Roseta: centro (forma de dicionário) aceito como presente simples; pétala do presente também aceita.
- [ ] Modos da roseta: palavra inteira / só terminação / dois botões; radical reduzido (inclui kuru/suru).
- [ ] Eixo temporal vertical/horizontal; canhoto espelha painéis mas não o eixo do tempo.
- [ ] Inglês Tempos ◎: centro = presente; metade de cima no eixo do tempo (passado, presente, futuro, going to); negativos espelhados.
- [ ] Inglês want to + verbo: a roseta pega a locução inteira (do not want to work); banco mostra o resto.
- [ ] Chinês Formas: Aspectos (了 过 着 在…), Direção e Posição; Formas ◎ abre os diagramas do Espaço.
- [ ] Trocar verbo/forma com resposta pela metade: nada fica preso no slot.

## 5. SkeL — aba Espaço
Para cada ALVO (zh, en, ja) × modo (Direção, Posição) × NAT × ESC:
- [ ] Banco com as outras palavras + 2 extras; montagem nos slots como nas outras abas.
- [ ] Slot da trajetória abre o boneco; escolher trajetória com 来/去 abre a grade em seguida; só coluna "só" fecha direto.
- [ ] Slot do 来/去 (come/go, くる/いく) abre a grade com a linha destacada; células "não existe" e "raro" não clicáveis.
- [ ] Chinês: trajetórias incompatíveis com o verbo (ex.: 飞 + 起) apagadas no boneco.
- [ ] Mesmo resultado escrito igual é aceito (坐下来 por 下 descer ou abaixar; 转过来 por 过 passar ou virar-se).
- [ ] Inglês: stop sem partícula; sit down / get up / turn around / go away; come/go conjugados pela pessoa.
- [ ] Japonês: て形 + くる/いく; formas simples (座る, 起き上がる, 振り向く, 止まる); 離れていく.
- [ ] Posição: cubo; posições impossíveis para o lugar apagadas (quarto sem 上面); 旁边 nos dois lados; 外面 e 周围 sem seta.
- [ ] Gatos/cães com います, coisas com あります; dog não cabe na caixa.
- [ ] Diagramas cabem em todas as TELAS e zoom (FittedBox); textos dos chips em ja/zh legíveis; escrita segue ESC.
- [ ] Popups com tema escuro: fundo branco do diagrama continua legível.
- [ ] Imagens do boneco e da porta: licença conferida (ver CHECKLIST).

## 6. ML — cards e estudo
Para cada NAT × ALVO (incluindo direção invertida):
- [ ] Card: frente/verso, flip, descrição do dicionário nativo e do alvo traduzida (cada uma na sua extensão semântica).
- [ ] Leitura (kana, pinyin, romanização) por ESC; fontes do sistema sem falha de kanji/hanzi (sem bold aleatório).
- [ ] (i), lupa (busca web direta, sem aspas), "+ significados" com os outros ids nos dois lados do flip; [+] adiciona carta.
- [ ] Família de palavras: linhas fixas por classe, palavra base em negrito, vazio é normal, membros neutralizados fora das listas.
- [ ] Minha dica (user_hint): criar, editar, ditar, gravar áudio, apagar; sobrevive à atualização do dicionário e ao backup.
- [ ] Formas de estudo/inflexões por idioma; informal/formal.
- [ ] Botões de memorização 0–7; sessão continua; terminar sessão; trocar idioma guarda a sessão de cada par.
- [ ] Voz: tocar no card fala no alvo e/ou nativo (switches separados); velocidade; escolha de voz; sem voz instalada → aviso certo.
- [ ] Reconhecimento de voz: microfone negado, sem idioma offline, sem rede, rigor 0–10.
- [ ] Frases durante a aula e notas culturais (teste): no NAT, não interrompem.

## 7. ML — grupos
- [ ] Abas fixas (VCU14, JLPT/HSK, níveis): só subdivisão; nunca apagar/mover; Grupos salvos com todas as operações.
- [ ] "Já sei": padrão, não excluível; palavra movida para lá sai dos outros grupos do usuário; switch "Não incluir" vale em todas as abas exceto Pares→Antônimos.
- [ ] Mover carta para grupo não selecionado durante o exercício: some da seleção na hora.
- [ ] Booleanos (união, interseção, subtração) com qualquer par de grupos/partes, só no mesmo idioma.
- [ ] Blocos: criar, desfazer, juntar, mudar tamanho, ordem fixa; temas; lixeira e recuperar.
- [ ] Palavras ocultas; restaurar todas.
- [ ] Grupo vazio, grupo com 1 palavra, grupo enorme (2.000+): telas não travam.

## 8. ML — Pares
- [ ] Padrão, Antônimos, Semelhantes (variação 1–3, fontes: Já sei, grupo, dicionário; nunca tirar do Já sei).
- [ ] Antônimos só da mesma classe e sentido; forçar antônimos; perguntar para adicionar ao grupo.
- [ ] Embaralhar lados; tempo em verde; trocar colunas; um lado no nativo; ler palavra ao acertar.
- [ ] Poucas cartas → repetição; nenhuma traduzida → aviso certo.

## 9. ML — importação
- [ ] Capturas: alfabeto latino, ja, zh (e ko/hi conforme mensagem); idioma errado detectado; mover coleção para outro idioma.
- [ ] Listas com romaji só (rejeitadas), duas colunas, leitura+tradução na linha.
- [ ] Estimativa por lição/seção (Duolingo); limite da versão gratuita (50 importados).
- [ ] Palavras fora do dicionário: entram só com palavra+tradução; sugestão enviada; troca automática quando entram no dicionário.

## 10. ML — escrita (traços)
- [ ] ja e zh: ordem e direção sempre verificadas; tolerância estrita/normal/flexível; guia; animação lenta/rápida.
- [ ] Pacote de escrita: baixar, offline, ausente no catálogo.
- [ ] Caracteres sem dados de traço → aviso.

## 11. Dicionários (IM-LIBRARIES / LEXICON) — consistência dos 4 grandes
Para cada id × (en, pt-BR, ja, zh):
- [ ] Mesmo conceito nos 4; nada regional no núcleo; gírias/expressões só como alvo.
- [ ] Descrição na própria língua (100%).
- [ ] Desambiguação: mesma grafia com classe/sentido diferente = ids diferentes, espelhados nos 4.
- [ ] Flexões/plurais sem id próprio (exceto quando muda o sentido); comparativos/superlativos/diminutivos com id.
- [ ] Antônimos só mesma classe e sentido; famílias completas nos 4 quando existem em pt.
- [ ] Ordem VCU14, frequência, níveis (JLPT/HSK/CEFR) como referência, não certificação.
- [ ] Atualização do dicionário no app: automática, sem perder notas, grupos, dicas; versões antigas guardadas.
- [ ] Românicas (es, fr, it) quando entrarem: masculino como padrão, feminino como forma; seguem o esqueleto do pt.

## 12. Vínculo ML ↔ SkeL
- [ ] ML instalado/não instalado; pasta compartilhada (SAF) concedida/negada; popup explicando.
- [ ] Nome e e-mail do ML aparecem no SkeL; vocabulário "Já sei" chega nos 3 alvos.
- [ ] Desinstalar/reinstalar um dos dois; trocar conta no ML.

## 13. Backup, conta e dados
- [ ] Backup local automático (ao sair, ≤30 min), manual, lista de backups, restaurar substituir × mesclar.
- [ ] Backup completo cifrado (.imbak): senha errada, arquivo danificado, restaurar sem internet.
- [ ] Nuvem (BETA): Google Drive, outra pasta; queda de rede no meio.
- [ ] Mesmo nome de arquivo sobrescrevendo o anterior.
- [ ] Excluir conta e dados; dados locais apagados de verdade.
- [ ] SkeL: perfil, contadores zeráveis, histórico.

## 14. Telas, temas e acessibilidade (os dois apps)
Para cada TELA × TEMA × MÃO × NAT:
- [ ] Nenhuma aba rola escondendo botão; nada muda de lugar durante o exercício.
- [ ] Texto do sistema grande: corta dentro do botão, sem desmontar o layout.
- [ ] Gestos de fechar janela (4 modos) e voltar do Android.
- [ ] Barra de baixo: rótulos cabem nos 4 NAT.

## 15. Rede, armazenamento e falhas
- [ ] Sem internet em: catálogo, atualização, tradução de explicações, reconhecimento de voz, envio de relatos (fila e reenvio).
- [ ] Armazenamento cheio; permissão negada; app morto no meio de um download/backup.
- [ ] Relatos e sugestões: envio, resposta, reenvio automático, sem dados pessoais.

## 16. Loja e jurídico (cruzar com CHECKLIST.md)
- [ ] Assinatura de release, versão e build number crescentes, ícone/splash finais.
- [ ] Permissões e justificativas da Play Store; política de privacidade no NAT.
- [ ] Licenças de terceiros visíveis e completas.
