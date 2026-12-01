# Passada 4 das famílias: plano (01/12/2026)

Pedido do dono. Tarefa complexa: fazer em etapas, com revisão, sem pressa. Nada deste plano foi aplicado aos núcleos; os rascunhos em `familias/passada4/` são só proposta.

## 1. "Fora do VCU14" (grupo da biblioteca)
- O nome não existe nos dados deste repositório; o grupo é criado pelo app (palavras sem `vcu14_rank`: ~2.000 ativas por idioma, ex. "novo", "mundo", "coisa", "lugar").
- Pedido: renomear e integrar essas palavras ao fluxo normal, já que a biblioteca inteira é o VCU14 (muitas são palavras que um jovem de 14 anos já usa).
- Decisão a tomar (dono): (a) só renomear o rótulo no app para algo neutro (ex. "Vocabulário geral"); (b) dar a essas palavras faixas próprias (ex. "VCU14 + complemento 1–500") derivadas de `study_priority`, sem inventar `vcu14_rank`. Exige mudança no ISHIDA-MULTILANG.

## 2. Palavras novas para completar famílias (~30–50)
- Rascunho: `familias/passada4/out/new-words.json`, 41 conceitos (`en:000005001`–`en:000005041`) com os 4 idiomas, p. ex. unhappy/infeliz/不幸, happily/felizmente/高兴地, unhealthy/不健康, dishonest, incomplete, agentes (dançarino, leitor, vendedor, viajante), clima (nublado, ensolarado, ventoso).
- Etapas: (1) revisão editorial linha a linha (descrição no próprio idioma, nível, prioridade); (2) conferir duplicatas por texto em cada idioma; (3) alguns hints de ja/zh estão frouxos (听众 como agente de 听, 美丽地, 読者) e devem ser revistos; (4) gerar entradas com `study_priority` no fim da lista (nada renumerado) ou integradas por tema; (5) encaixar nas famílias de cada idioma (estrutura independente por idioma).

## 3. Substituição por uso real (palavra de outra raiz ocupa a posição)
Nova exceção à regra "mesma raiz": quando a forma construída existe só em teoria (erudita ou ninguém usa), a palavra de uso real ocupa o slot, marcada com asterisco.
- Modelo de dados proposto (aditivo, compatível com o formato atual): em `families.items[]`, campo opcional `marks: {"<slot>": {"kind":"usage-substitute","note":"Replaced by real usage (regular form not used)"}}`. O app mostra o asterisco e a nota (traduzida online).
- Rascunhos: `familias/passada4/out/{pt-BR,en,ja,zh}-subst.json` (pt-BR 6, en 4, ja 7, zh 9). Poucos: as passadas anteriores já cobriram bom/bem, good/well, die/dead.
- Etapas: (1) busca mais ampla e pesquisada por idioma (a lista acima é conservadora); (2) revisar os fracos (pt: mulher→feminino, homem→masculino; zh: 律师, 演员; ja: pares de antônimos entram como contrário); (3) aplicar com `marks`; (4) app: mostrar o asterisco.

## 4. Ordem de execução sugerida
1. Decidir o item 1 (app). 2. Revisar new-words. 3. Revisar substituições e definir `marks`. 4. PR de dados (núcleos 2.9.0) sem APK. 5. PR/ajuste do app (asterisco, rótulo, role `expressions`).

## Ainda sem aplicar
Nenhum núcleo, catálogo ou pacote de famílias foi alterado nesta etapa.
