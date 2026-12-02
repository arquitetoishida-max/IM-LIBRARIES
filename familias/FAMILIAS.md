# Famílias de palavras (branch familias/v1)

Regra definida pelo proprietário em 30/11/2026.

## Modelo
Cada idioma tem a sua própria tabela de famílias (a família liga formas dentro de um idioma; o `english_id` continua ligando o sentido entre os idiomas).
Uma família = uma palavra base + até 8 posições fixas, sempre nesta ordem:

| # | posição | exemplo pt |
|---|---|---|
| 1 | verbo | colorir |
| 2 | adjetivo | colorido |
| 3 | substantivo | corrida |
| 4 | contrário (só por prefixo: des-, in-, un-, 不, 無…) | infeliz |
| 5 | agente | corredor |
| 6 | substantivo de qualidade | felicidade |
| 7 | advérbio | felizmente |
| 8 | "que se pode" (em observação; só onde for de uso comum) | lavável |

A base ocupa a linha da própria classe e aparece em negrito; nenhuma posição muda de lugar.

## Regras de preenchimento
- Vazio é o normal. Prefere-se vazio a algo esquisito.
- Só entra palavra que já tem id no dicionário do idioma (nada é inventado para preencher).
- Mesma raiz, sentido ligado e uso comum. Forma rara/acadêmica (ex.: "coloridamente") fica vazia; locução ("de forma colorida") nunca entra.
- Sinônimos e antônimos de sentido não entram (antônimo verdadeiro já existe em `antonyms`). Contrário só por prefixo.
- Particípio não é posição; só entra como adjetivo quando é adjetivo lexicalizado com id próprio (fechado, quebrado).
- Compostos (bookstore, 本棚, estrela-do-mar) não entram.
- Mesma grafia na mesma família não entra (open v × open adj).
- Cada id pertence a uma família só; a base é a palavra mais simples e comum.
- ja/zh: a raiz é o caractere; entra só o par usual (健康/健康な, 計画/計画する, 可能/不可能/可能性), nunca compostos que só compartilham um kanji.
- Instrumentos e lugares (impressora, carregador, padaria) não são agente.
- ja: Xの não é adjetivo derivado (é só ligação), não entra. zh: X的/X地 entram quando o dicionário tem o id próprio do adjetivo/advérbio.
- Gentílicos e países (日本/日本的, Brasil/brasileiro) não entram.
- Na dúvida, fica vazio e vai para pendências.

## Fluxo
1. `cand.py` gera pares candidatos (prefixo em pt/en, caractere em ja/zh; pelo menos 2 idiomas e um deles pt ou en).
2. `groups.py` agrupa e ordena por `study_priority`; `show.py A B` mostra os grupos.
3. Curadoria manual em `decisions.txt` (1ª passada) e `decisions2.txt` (2ª passada, `cand2.py` + `show2.py <idioma>`: candidatos de um idioma só por sufixo/prefixo regular) (`#grupo idioma: SLOT*linha SLOT=linha ; outra família`).
4. `resolve.py` valida e gera `v2/families/<idioma>-families-v1.json`.

Os pacotes de famílias ainda não estão no `v2/catalog.json`; entram junto com a versão do APK que mostra a família no card.

## Estado (30/11/2026)
1ª passada (451 grupos) e 2ª passada concluídas: pt-BR 289 famílias, en 276, ja 162, zh 77.

## Posição opcional `paciente` (02/12/2026)
Pessoa que sofre a ação do verbo (liderado/team member, aluno, entrevistado, treinando, paciente de tratar). Posição 9, depois de "pode"; vazia é o normal.

## Método por dados (familias/pipeline/)
`gen.py` gera candidatos (afixos + CC-CEDICT, JMdict e wordfreq), a revisão filtra o ruído e `apply.py` cria os conceitos novos (id numérico + `concept_key` legível) e os vínculos. Plano: issue #574.
